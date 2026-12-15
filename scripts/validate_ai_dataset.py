#!/usr/bin/env python3
"""Validate licensed, consented and leakage-safe AI JSONL before training/evaluation."""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Any

PII_PATTERNS = (
    re.compile(r"\b09\d{9}\b"),
    re.compile(r"\b\d{10}\b"),
    re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"),
)
REQUIRED = {"id", "messages", "license", "source_id", "product_id", "split"}


def validate_record(record: dict[str, Any], line_number: int) -> list[str]:
    errors: list[str] = []
    missing = REQUIRED - set(record)
    if missing:
        errors.append(f"line {line_number}: missing {', '.join(sorted(missing))}")
    if record.get("license") not in {"internal", "user_consented", "licensed", "synthetic_reviewed"}:
        errors.append(f"line {line_number}: unsupported license")
    if record.get("license") == "user_consented" and not record.get("consent_reference"):
        errors.append(f"line {line_number}: consent reference required")
    messages = record.get("messages")
    if not isinstance(messages, list) or len(messages) < 2:
        errors.append(f"line {line_number}: at least two messages required")
        return errors
    for message in messages:
        if message.get("role") not in {"system", "user", "assistant", "tool"}:
            errors.append(f"line {line_number}: invalid role")
        content = str(message.get("content", ""))
        if any(pattern.search(content) for pattern in PII_PATTERNS):
            errors.append(f"line {line_number}: possible unredacted PII")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("paths", nargs="+", type=Path)
    args = parser.parse_args()
    errors: list[str] = []
    groups: dict[tuple[str, str], set[str]] = {}
    counts: Counter[str] = Counter()
    identifiers: set[str] = set()
    for path in args.paths:
        with path.open(encoding="utf-8") as handle:
            for line_number, raw in enumerate(handle, start=1):
                if not raw.strip():
                    continue
                try:
                    record = json.loads(raw)
                except json.JSONDecodeError:
                    errors.append(f"{path}:{line_number}: invalid JSON")
                    continue
                errors.extend(f"{path}:{item}" for item in validate_record(record, line_number))
                identifier = str(record.get("id", ""))
                if identifier in identifiers:
                    errors.append(f"{path}:{line_number}: duplicate id {identifier}")
                identifiers.add(identifier)
                split = str(record.get("split", ""))
                if split not in {"train", "validation", "eval"}:
                    errors.append(f"{path}:{line_number}: invalid split")
                counts[split] += 1
                key = (str(record.get("product_id", "")), str(record.get("source_id", "")))
                groups.setdefault(key, set()).add(split)
    for key, splits in groups.items():
        if "train" in splits and "eval" in splits:
            errors.append(f"leakage: product/source group {key!r} appears in train and eval")
    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1
    print(json.dumps({"status": "valid", "counts": counts}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
