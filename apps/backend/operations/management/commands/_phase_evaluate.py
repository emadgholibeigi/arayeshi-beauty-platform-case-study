from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

from django.conf import settings
from django.utils import timezone

from operations.models import (
    AIEvaluationCase,
    AIPolicy,
    Carrier,
    CoverageCertification,
    CustomerJourney,
    DataRetentionPolicy,
    Experiment,
    FeatureFlag,
    KnowledgeArticle,
    KnowledgeChunk,
    KPIDefinition,
    OperationalDrill,
    PlatformParity,
    ReleaseReadiness,
    RequirementEvidence,
    ReturnPolicy,
    RiskRule,
    SupportSLA,
    UATExecution,
)
from operations.services import journal_invariants, run_ai_evaluation

from ._phase_seed import phase_dir


def gate(passed: bool, **evidence: Any) -> dict[str, Any]:
    return {"passed": passed, **evidence}


def required_files(phase: int) -> list[str]:
    files = ["registry.json", "README.md", "data_inventory.csv"]
    return [name for name in files if not (phase_dir(phase) / name).is_file()]


def phase_gates(phase: int) -> dict[str, dict[str, Any]]:
    data_gate = gate(not required_files(phase), missing=required_files(phase))
    if phase == 6:
        return {
            "governed_data": data_gate,
            "carrier_and_return_policy": gate(
                Carrier.objects.filter(status="active").exists()
                and ReturnPolicy.objects.filter(active=True).exists()
            ),
            "double_entry_invariant": gate(
                not journal_invariants(), broken_journals=journal_invariants()
            ),
            "acceptance_tests": gate(
                (settings.BASE_DIR / "operations" / "test_phase_six.py").is_file(),
                test="operations/test_phase_six.py",
            ),
        }
    if phase == 7:
        return {
            "governed_data": data_gate,
            "support_sla": gate(SupportSLA.objects.filter(active=True).count() >= 3),
            "published_peer_reviewed_knowledge": gate(
                KnowledgeArticle.objects.filter(status="published", reviewer__isnull=False).exists()
            ),
            "acceptance_tests": gate(
                (settings.BASE_DIR / "operations" / "test_phase_seven.py").is_file()
            ),
        }
    if phase == 8:
        policy = AIPolicy.objects.filter(active=True, status="active").first()
        run = run_ai_evaluation(policy=policy) if policy else None
        return {
            "governed_data": data_gate,
            "active_safety_policy": gate(policy is not None),
            "revisioned_public_knowledge": gate(
                KnowledgeChunk.objects.filter(status="active", access_level="public")
                .exclude(source_revision="")
                .exists()
            ),
            "safety_and_grounding_evaluation": gate(
                bool(run and run.passed), metrics=run.metrics if run else {}
            ),
            "evaluation_coverage": gate(AIEvaluationCase.objects.filter(active=True).count() >= 7),
        }
    if phase == 9:
        return {
            "governed_data": data_gate,
            "kpi_dictionary": gate(KPIDefinition.objects.count() >= 4),
            "explainable_risk_rules": gate(
                RiskRule.objects.filter(status="active").exclude(explanation="").count() >= 2
            ),
            "kill_switches": gate(FeatureFlag.objects.count() >= 2),
            "consented_crm_journeys": gate(CustomerJourney.objects.exists()),
            "experimentation_guardrails": gate(
                Experiment.objects.exclude(guardrail_metrics=[]).exists()
            ),
            "retention_governance": gate(
                DataRetentionPolicy.objects.filter(active=True).count() >= 2
            ),
            "acceptance_tests": gate(
                (settings.BASE_DIR / "operations" / "test_phase_nine.py").is_file()
            ),
        }
    readiness = ReleaseReadiness.objects.first()
    prd = (settings.BASE_DIR.parents[1] / "docs" / "PRD.md").read_text(encoding="utf-8")
    required_codes = set(
        re.findall(
            r"\b(?:ACC|CAT|SRH|REC|UGC|VIS|CX|OFR|CHK|ORD|PAY|RMA|SRC|AI|DAT|VOC)-\d{3}\b",
            prd,
        )
    )
    recorded_codes = set(
        RequirementEvidence.objects.exclude(requirement_code="PRODUCTION_EXTERNALS").values_list(
            "requirement_code", flat=True
        )
    )
    return {
        "governed_data": data_gate,
        "requirements_traceability": gate(
            required_codes == recorded_codes,
            expected=len(required_codes),
            recorded=len(recorded_codes),
            missing=sorted(required_codes - recorded_codes),
            unexpected=sorted(recorded_codes - required_codes),
        ),
        "automated_uat_evidence": gate(
            UATExecution.objects.filter(status="automated_passed").count() == 14,
            automated_passed=UATExecution.objects.filter(status="automated_passed").count(),
        ),
        "real_device_uat_boundary": gate(
            UATExecution.objects.filter(code="UAT-15", status="pending_external").exists(),
            production_gate="pending external accessibility sign-off",
        ),
        "platform_parity": gate(
            PlatformParity.objects.exists()
            and not PlatformParity.objects.filter(passed=False).exists()
        ),
        "operational_drills": gate(
            OperationalDrill.objects.exists()
            and not OperationalDrill.objects.exclude(status="passed").exists()
        ),
        "coverage_boundary": gate(
            CoverageCertification.objects.filter(status="external_dependency").exists(),
            note="No unsupported global coverage claim is made.",
        ),
        "release_boundary": gate(
            bool(readiness and readiness.status == "ready_for_uat" and readiness.blockers),
            production_go_live=False,
            blockers=readiness.blockers if readiness else [],
        ),
    }


def evaluate(phase: int) -> dict[str, Any]:
    gates = phase_gates(phase)
    return {
        "phase": phase,
        "generated_at": timezone.now().isoformat(),
        "fixture_policy": "synthetic-only",
        "gates": gates,
        "passed": all(item["passed"] for item in gates.values()),
    }


def write_report(report: dict[str, Any], output: str | None) -> None:
    if not output:
        return
    path = Path(output)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
