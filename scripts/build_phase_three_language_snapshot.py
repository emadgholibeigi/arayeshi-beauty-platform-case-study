from __future__ import annotations

import json
import re
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "phase-2"
OUTPUT = ROOT / "data" / "phase-3" / "long_tail_language_snapshot.generated.json"


def normalize_name(value: str) -> str:
    """Mirror the catalog candidate key without importing Django into this data build."""
    value = unicodedata.normalize("NFKC", value).casefold().strip()
    for source, target in (("ي", "ی"), ("ك", "ک"), ("ۀ", "ه"), ("ة", "ه")):
        value = value.replace(source, target)
    value = "".join(char for char in value if not unicodedata.combining(char))
    return re.sub(r"[^\w]+", " ", value, flags=re.UNICODE).strip()


def script_of(value: str) -> str:
    scripts = Counter()
    for char in value:
        if not char.isalpha():
            continue
        name = unicodedata.name(char, "UNKNOWN")
        scripts[name.split()[0]] += 1
    return scripts.most_common(1)[0][0].lower() if scripts else "unknown"


def main() -> None:
    rows = []
    for filename, source in (
        ("discovery.wikidata.generated.json", "wikidata-cc0"),
        ("discovery.open-beauty-facts.generated.json", "open-beauty-facts-odbl"),
    ):
        payload = json.loads((DATA / filename).read_text(encoding="utf-8"))
        rows.extend({**item, "source": source} for item in payload["candidates"])
    normalized: dict[str, dict[str, object]] = {}
    for row in rows:
        name = str(row["name"]).strip()
        key = normalize_name(name)
        normalized.setdefault(
            key,
            {"name": name, "script": script_of(name), "sources": set()},
        )["sources"].add(row["source"])
    by_script = Counter(str(item["script"]) for item in normalized.values())
    samples = []
    for script in sorted(by_script):
        selected = [item for item in normalized.values() if item["script"] == script][
            :20
        ]
        samples.extend(
            {
                "name": item["name"],
                "script": script,
                "source_count": len(item["sources"]),
            }
            for item in selected
        )
    output = {
        "definition": "Observed candidate names from Phase 2; not published catalog records.",
        "rows": len(rows),
        "unique_normalized": len(normalized),
        "by_primary_unicode_script": dict(sorted(by_script.items())),
        "stratified_samples": samples,
    }
    OUTPUT.write_text(
        json.dumps(output, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
