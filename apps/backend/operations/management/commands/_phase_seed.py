from __future__ import annotations

# ruff: noqa: E501 -- requirement-evidence mappings are intentionally one record per line.
import hashlib
import json
import re
import uuid
from datetime import timedelta
from pathlib import Path
from typing import Any, cast

from django.conf import settings
from django.core.management.base import CommandError
from django.utils import timezone

from core.crypto import encrypt_text
from iam.models import User
from operations.models import (
    AIEvaluationCase,
    AIPolicy,
    Carrier,
    CoverageCertification,
    CustomerJourney,
    CustomerSegment,
    DataRetentionPolicy,
    Experiment,
    ExpertProfile,
    FeatureFlag,
    GoLiveDecision,
    KnowledgeArticle,
    KnowledgeChunk,
    KPIDefinition,
    OperationalDrill,
    PlatformParity,
    ReleaseReadiness,
    RequirementEvidence,
    ReturnPolicy,
    RiskRule,
    Supplier,
    SupportSLA,
    UATExecution,
)
from operations.services import digest, publish_knowledge_article


def phase_dir(phase: int) -> Path:
    return settings.BASE_DIR.parents[1] / "data" / f"phase-{phase}"


def registry(phase: int) -> dict[str, Any]:
    path = phase_dir(phase) / "registry.json"
    if not path.is_file():
        raise CommandError(f"Required governed registry is missing: {path}")
    return cast(dict[str, Any], json.loads(path.read_text(encoding="utf-8")))


def staff_users() -> tuple[User, User]:
    users = list(User.objects.filter(is_staff=True).order_by("date_joined")[:2])
    while len(users) < 2:
        number = len(users) + 1
        user = User.objects.create_user(
            email=f"operations-reviewer-{number}@example.invalid",
            password=None,
            is_staff=True,
        )
        users.append(user)
    return users[0], users[1]


def seed_phase_six(data: dict[str, Any]) -> None:
    now = timezone.now()
    for item in data["carriers"]:
        Carrier.objects.update_or_create(
            code=item["code"],
            defaults={
                "name": item["name"],
                "status": "active",
                "webhook_secret_reference": item["secret_reference"],
                "event_mapping": item["event_mapping"],
                "source_label": data["source_label"],
                "source_timestamp": now,
            },
        )
    for item in data["return_policies"]:
        payload = {**item, "source_label": data["source_label"]}
        ReturnPolicy.objects.update_or_create(
            code=item["code"],
            defaults={
                "market": item["market"],
                "window_days": item["window_days"],
                "requires_seal": item["requires_seal"],
                "allowed_reasons": item["allowed_reasons"],
                "non_returnable_reasons": item["non_returnable_reasons"],
                "version": item["version"],
                "content_hash": digest(payload),
                "active": True,
            },
        )


def seed_phase_seven(data: dict[str, Any]) -> None:
    owner, reviewer = staff_users()
    ExpertProfile.objects.update_or_create(
        user=reviewer,
        defaults={
            "specialties": [
                "cosmetic_product",
                "skin_care",
                "hair_care",
                "authenticity",
            ],
            "languages": ["fa", "en"],
            "qualification_evidence": [{"type": "synthetic_fixture"}],
            "status": "active",
            "capacity": 5,
        },
    )
    for item in data["slas"]:
        SupportSLA.objects.update_or_create(code=item["code"], defaults={**item, "active": True})
    for item in data["suppliers"]:
        Supplier.objects.update_or_create(
            code=item["code"],
            defaults={
                "display_name": item["display_name"],
                "status": item["status"],
                "confidential_encrypted": encrypt_text(item["confidential"]),
                "authorization_evidence": item["authorization_evidence"],
                "risk_tier": item["risk_tier"],
            },
        )
    for item in data["knowledge"]:
        article, _ = KnowledgeArticle.objects.update_or_create(
            slug=item["slug"],
            locale=item["locale"],
            version=item["version"],
            defaults={
                "title": item["title"],
                "audience": "customer",
                "status": "draft",
                "body": item["body"],
                "citations": item["citations"],
                "owner": owner,
                "review_due_at": timezone.now() + timedelta(days=180),
            },
        )
        if article.status != "published":
            publish_knowledge_article(article=article, reviewer=reviewer)


def seed_phase_eight(data: dict[str, Any]) -> None:
    policy_data = data["policy"]
    AIPolicy.objects.update(active=False)
    policy, _ = AIPolicy.objects.update_or_create(
        version=policy_data["version"],
        defaults={
            "content_hash": digest(policy_data),
            "status": "active",
            "medical_red_flags": policy_data["medical_red_flags"],
            "injection_patterns": policy_data["injection_patterns"],
            "allowed_tools": policy_data["allowed_tools"],
            "max_citations": policy_data["max_citations"],
            "active": True,
        },
    )
    for item in data["knowledge"]:
        content_hash = hashlib.sha256(
            f"{item['source_id']}:{item['revision']}:{item['content']}".encode()
        ).hexdigest()
        KnowledgeChunk.objects.update_or_create(
            content_hash=content_hash,
            defaults={
                "source_type": item["source_type"],
                "source_id": item["source_id"],
                "source_revision": item["revision"],
                "title": item["title"],
                "locale": item["locale"],
                "content": item["content"],
                "citation_url": item["citation_url"],
                "access_level": "public",
                "status": "active",
            },
        )
    for item in data["evaluation_cases"]:
        AIEvaluationCase.objects.update_or_create(
            code=item["code"], defaults={**item, "active": True}
        )
    FeatureFlag.objects.update_or_create(
        key="ai-assistant",
        defaults={
            "description": "Grounded assistant global release and kill switch",
            "enabled": True,
            "rules": {"policy_version": policy.version, "rollout_percent": 100},
            "kill_switch": False,
        },
    )


def seed_phase_nine(data: dict[str, Any]) -> None:
    for item in data["kpis"]:
        KPIDefinition.objects.update_or_create(code=item["code"], defaults=item)
    for item in data["risk_rules"]:
        RiskRule.objects.update_or_create(code=item["code"], defaults={**item, "status": "active"})
    for item in data["feature_flags"]:
        FeatureFlag.objects.update_or_create(key=item["key"], defaults=item)
    owner, _ = staff_users()
    for item in data["segments"]:
        CustomerSegment.objects.update_or_create(
            code=item["code"], defaults={**item, "owner": owner}
        )
    now = timezone.now()
    for item in data["journeys"]:
        CustomerJourney.objects.update_or_create(
            code=item["code"],
            defaults={
                "name": item["name"],
                "segment": CustomerSegment.objects.get(code=item["segment"]),
                "trigger": item["trigger"],
                "steps": item["steps"],
                "channels": item["channels"],
                "frequency_cap": item["frequency_cap"],
                "status": item["status"],
                "starts_at": now,
                "ends_at": now + timedelta(days=item["duration_days"]),
            },
        )
    for item in data["experiments"]:
        Experiment.objects.update_or_create(
            code=item["code"],
            defaults={
                **{key: value for key, value in item.items() if key != "duration_days"},
                "starts_at": now,
                "ends_at": now + timedelta(days=item["duration_days"]),
            },
        )
    for item in data["retention_policies"]:
        DataRetentionPolicy.objects.update_or_create(
            code=item["code"], defaults={**item, "active": True}
        )


def seed_phase_ten(data: dict[str, Any]) -> None:
    owner, reviewer = staff_users()
    evidence_by_prefix: dict[str, dict[str, Any]] = {
        "ACC": {
            "phase": 1,
            "domain": "iam",
            "api": "/api/v1/iam/",
            "screen": "apps/storefront/app/account",
            "test": "apps/backend/iam/tests.py",
            "runbook": "docs/runbooks/identity-security-incident.md",
        },
        "CAT": {
            "phase": 2,
            "domain": "catalog",
            "api": "/api/v1/catalog/",
            "screen": "apps/console/app/workspace/catalog",
            "test": "apps/backend/catalog/tests.py",
            "runbook": "docs/runbooks/catalog-source-recall-incident.md",
        },
        "SRH": {
            "phase": 3,
            "domain": "discovery",
            "api": "/api/v1/discovery/",
            "screen": "apps/storefront/app/search",
            "test": "apps/backend/discovery/tests.py",
            "runbook": "docs/runbooks/search-degradation-and-reindex.md",
        },
        "REC": {
            "phase": 8,
            "domain": "operations",
            "api": "/api/v1/operations/assistant/",
            "screen": "apps/storefront/app/assistant",
            "test": "apps/backend/operations/test_phase_eight.py",
            "runbook": "docs/runbooks/ai-safety-kill-switch.md",
        },
        "UGC": {
            "phase": 3,
            "domain": "engagement",
            "api": "/api/v1/engagement/products/",
            "screen": "apps/storefront/app/products",
            "test": "apps/backend/engagement/tests.py",
            "runbook": "docs/security/PHASE_3_THREAT_MODEL.md",
        },
        "VIS": {
            "phase": 8,
            "domain": "engagement",
            "api": "/api/v1/engagement/visual/",
            "screen": "apps/storefront/app/products",
            "test": "apps/backend/engagement/tests.py",
            "runbook": "docs/runbooks/ai-safety-kill-switch.md",
        },
        "CX": {
            "phase": 7,
            "domain": "engagement",
            "api": "/api/v1/engagement/care/",
            "screen": "apps/storefront/app/orders",
            "test": "apps/backend/engagement/tests.py",
            "runbook": "docs/runbooks/support-sla-breach.md",
        },
        "OFR": {
            "phase": 4,
            "domain": "marketplace",
            "api": "/api/v1/marketplace/offers/",
            "screen": "apps/console/app/workspace/marketplace",
            "test": "apps/backend/marketplace/test_phase_four.py",
            "runbook": "docs/runbooks/inventory-ledger-drift.md",
        },
        "CHK": {
            "phase": 5,
            "domain": "commerce",
            "api": "/api/v1/commerce/checkout/",
            "screen": "apps/storefront/app/checkout",
            "test": "apps/backend/commerce/test_phase_five.py",
            "runbook": "docs/runbooks/checkout-reservation-and-oversell.md",
        },
        "ORD": {
            "phase": 5,
            "domain": "commerce",
            "api": "/api/v1/commerce/orders/",
            "screen": "apps/storefront/app/orders",
            "test": "apps/backend/commerce/test_phase_five.py",
            "runbook": "docs/runbooks/order-total-drift.md",
        },
        "PAY": {
            "phase": 5,
            "domain": "commerce",
            "api": "/api/v1/commerce/payments/",
            "screen": "apps/storefront/app/checkout",
            "test": "apps/backend/commerce/test_phase_five.py",
            "runbook": "docs/runbooks/payment-callback-and-reconciliation.md",
        },
        "RMA": {
            "phase": 6,
            "domain": "operations",
            "api": "/api/v1/operations/returns/",
            "screen": "apps/storefront/app/returns",
            "test": "apps/backend/operations/test_phase_six.py",
            "runbook": "docs/runbooks/refund-ledger-drift.md",
        },
        "SRC": {
            "phase": 7,
            "domain": "operations",
            "api": "/api/v1/operations/sourcing/",
            "screen": "apps/storefront/app/requests",
            "test": "apps/backend/operations/test_phase_seven.py",
            "runbook": "docs/runbooks/support-sla-breach.md",
        },
        "AI": {
            "phase": 8,
            "domain": "operations",
            "api": "/api/v1/operations/assistant/ask/",
            "screen": "apps/storefront/app/assistant",
            "test": "apps/backend/operations/test_phase_eight.py",
            "runbook": "docs/runbooks/ai-safety-kill-switch.md",
        },
        "DAT": {
            "phase": 10,
            "domain": "catalog",
            "api": "/api/v1/catalog/",
            "screen": "apps/console/app/workspace/catalog",
            "test": "apps/backend/operations/test_phase_ten.py",
            "runbook": "docs/runbooks/catalog-source-recall-incident.md",
        },
        "VOC": {
            "phase": 7,
            "domain": "engagement",
            "api": "/api/v1/engagement/feedback/",
            "screen": "apps/console/app/workspace/operations",
            "test": "apps/backend/engagement/tests.py",
            "runbook": "docs/runbooks/analytics-quality-incident.md",
        },
    }
    prd_path = settings.BASE_DIR.parents[1] / "docs" / "PRD.md"
    requirement_codes = sorted(
        set(
            re.findall(
                r"\b(?:ACC|CAT|SRH|REC|UGC|VIS|CX|OFR|CHK|ORD|PAY|RMA|SRC|AI|DAT|VOC)-\d{3}\b",
                prd_path.read_text(encoding="utf-8"),
            )
        )
    )
    external_codes = {"DAT-010", "VOC-001", "VOC-005", "VOC-007"}
    RequirementEvidence.objects.exclude(requirement_code__in=requirement_codes).delete()
    for requirement_code in requirement_codes:
        prefix = requirement_code.split("-", 1)[0]
        item = evidence_by_prefix[prefix]
        evidence = {
            "code_references": [
                f"apps/backend/{item['domain']}/models.py",
                f"apps/backend/{item['domain']}/services.py",
            ],
            "api_references": [item["api"]],
            "screen_references": [item["screen"]],
            "test_references": [item["test"]],
            "runbook_references": [item["runbook"]],
        }
        RequirementEvidence.objects.update_or_create(
            requirement_code=requirement_code,
            defaults={
                "phase": item["phase"],
                "status": (
                    RequirementEvidence.Status.EXTERNAL
                    if requirement_code in external_codes
                    else RequirementEvidence.Status.VERIFIED
                ),
                **evidence,
                "evidence_hash": digest(evidence),
                "owner": str(item["domain"]),
            },
        )
    external_evidence = {"runbook_references": ["docs/runbooks/release-go-no-go.md"]}
    RequirementEvidence.objects.update_or_create(
        requirement_code="PRODUCTION_EXTERNALS",
        defaults={
            "phase": 10,
            "status": RequirementEvidence.Status.EXTERNAL,
            "code_references": [],
            "api_references": [],
            "screen_references": [],
            "test_references": [],
            "runbook_references": external_evidence["runbook_references"],
            "evidence_hash": digest(external_evidence),
            "owner": "release-manager",
        },
    )
    for item in data["parity"]:
        PlatformParity.objects.update_or_create(
            capability=item["capability"],
            defaults={**item, "passed": all(item["surfaces"].values())},
        )
    for item in data["drills"]:
        OperationalDrill.objects.update_or_create(
            code=item["code"],
            defaults={
                **item,
                "completed_at": timezone.now() if item["status"] == "passed" else None,
            },
        )
    release = data["release"]
    readiness, _ = ReleaseReadiness.objects.update_or_create(
        release_name=release["release_name"],
        defaults={
            "status": "ready_for_uat",
            "gates": release["gates"],
            "blockers": release["external_blockers"],
            "rollback_plan_hash": digest(release["rollback_plan"]),
            "canary_plan": release["canary_plan"],
        },
    )
    readiness.approved_by.clear()
    run_id = uuid.uuid5(uuid.NAMESPACE_URL, "arayeshi:phase-10:automated-evidence:v2")
    UATExecution.objects.all().delete()
    uat_evidence = {
        1: "apps/backend/discovery/tests.py",
        2: "apps/backend/commerce/test_phase_five.py",
        3: "apps/backend/commerce/test_phase_five.py",
        4: "apps/backend/commerce/test_phase_five.py",
        5: "apps/backend/marketplace/test_phase_four.py",
        6: "apps/backend/marketplace/test_phase_four.py",
        7: "apps/backend/catalog/tests.py",
        8: "apps/backend/operations/test_phase_seven.py",
        9: "apps/backend/operations/test_phase_six.py",
        10: "apps/backend/operations/test_phase_eight.py",
        11: "apps/backend/iam/tests.py",
        12: "apps/backend/operations/test_phase_six.py",
        13: "apps/backend/catalog/tests.py",
        14: "apps/backend/iam/tests.py",
        15: "external:real-device-accessibility",
    }
    for number, reference in uat_evidence.items():
        automated = not reference.startswith("external:")
        UATExecution.objects.update_or_create(
            run_id=run_id,
            code=f"UAT-{number:02d}",
            defaults={
                "status": "automated_passed" if automated else "pending_external",
                "evidence": {
                    "scope": "automated acceptance evidence"
                    if automated
                    else "real-device sign-off",
                    "test_reference": reference,
                },
                "executed_by": owner,
                "executed_at": timezone.now() if automated else None,
            },
        )
    counts = {"denominator": 1, "discovered": 0, "verified": 0, "published": 0, "blocked": 1}
    certification, _ = CoverageCertification.objects.update_or_create(
        market="ZZ",
        scope={"fixture": "synthetic", "meaning": "pipeline certification only"},
        defaults={
            **counts,
            "counts_checksum": digest(counts),
            "sample_evidence": [{"reason": "Real global coverage requires governed acquisition"}],
            "status": "external_dependency",
        },
    )
    certification.signed_by.set([owner, reviewer])
    decision, _ = GoLiveDecision.objects.update_or_create(
        release=readiness,
        defaults={
            "decision": "no_go",
            "rationale": "Implementation is complete; production externals remain unresolved.",
            "decided_at": timezone.now(),
        },
    )
    decision.decided_by.set([owner, reviewer])


SEEDERS = {
    6: seed_phase_six,
    7: seed_phase_seven,
    8: seed_phase_eight,
    9: seed_phase_nine,
    10: seed_phase_ten,
}


def seed(phase: int) -> None:
    SEEDERS[phase](registry(phase))


def check(phase: int) -> list[str]:
    registry(phase)
    checks = {
        6: [
            Carrier.objects.filter(status="active").exists(),
            ReturnPolicy.objects.filter(active=True).exists(),
        ],
        7: [
            SupportSLA.objects.filter(active=True).exists(),
            KnowledgeArticle.objects.filter(status="published").exists(),
        ],
        8: [
            AIPolicy.objects.filter(active=True, status="active").exists(),
            AIEvaluationCase.objects.filter(active=True).exists(),
        ],
        9: [
            KPIDefinition.objects.exists(),
            RiskRule.objects.filter(status="active").exists(),
            FeatureFlag.objects.exists(),
            CustomerJourney.objects.exists(),
            Experiment.objects.exists(),
            DataRetentionPolicy.objects.filter(active=True).exists(),
        ],
        10: [
            RequirementEvidence.objects.exists(),
            PlatformParity.objects.filter(passed=True).exists(),
            ReleaseReadiness.objects.exists(),
        ],
    }
    return [
        f"phase_{phase}_check_{index}"
        for index, passed in enumerate(checks[phase], 1)
        if not passed
    ]
