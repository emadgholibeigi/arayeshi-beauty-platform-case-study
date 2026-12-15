"""Collect source-governed D0 beauty brand candidates from documented open APIs."""

from __future__ import annotations

import argparse
import gzip
import hashlib
import json
import urllib.parse
import urllib.request
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

USER_AGENT = (
    "ArayeshiCatalog/0.2 (Phase 2 governed discovery; engineering@example.invalid)"
)
WIKIDATA_ENDPOINT = "https://query.wikidata.org/sparql"
WIKIDATA_ENTITY_API = "https://www.wikidata.org/w/api.php"
OBF_BRANDS_ENDPOINT = "https://world.openbeautyfacts.org/brands.json"
WIKIDATA_QUERY = """
SELECT DISTINCT ?item ?countryCode ?website WHERE {
  { ?item wdt:P31/wdt:P279* wd:Q55315112. }
  UNION { ?item wdt:P452 wd:Q12752882. }
  OPTIONAL { ?item wdt:P17 ?country. OPTIONAL { ?country wdt:P297 ?countryCode. } }
  OPTIONAL { ?item wdt:P856 ?website. }
}
ORDER BY ?item
LIMIT 5000
""".strip()


def fetch_json(url: str, *, timeout: int = 60) -> Any:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
            "Accept-Encoding": "gzip, deflate",
        },
    )
    with urllib.request.urlopen(request, timeout=timeout) as response:
        raw = response.read()
        if response.headers.get("Content-Encoding") == "gzip":
            raw = gzip.decompress(raw)
        return json.loads(raw)


def wikidata_labels(qids: list[str]) -> dict[str, dict[str, str]]:
    result: dict[str, dict[str, str]] = {}
    for offset in range(0, len(qids), 50):
        params = urllib.parse.urlencode(
            {
                "action": "wbgetentities",
                "ids": "|".join(qids[offset : offset + 50]),
                "props": "labels|aliases",
                "languages": "fa|en",
                "format": "json",
                "maxlag": "5",
            }
        )
        payload = fetch_json(f"{WIKIDATA_ENTITY_API}?{params}")
        for qid, entity in payload.get("entities", {}).items():
            labels = entity.get("labels", {})
            aliases = entity.get("aliases", {})
            result[qid] = {
                "name": labels.get("en", {}).get("value", qid),
                "name_fa": labels.get("fa", {}).get("value", ""),
                "aliases": sorted(
                    {
                        alias["value"]
                        for values in aliases.values()
                        for alias in values
                        if alias.get("value")
                    }
                ),
            }
    return result


def collect_wikidata() -> dict[str, Any]:
    url = f"{WIKIDATA_ENDPOINT}?{urllib.parse.urlencode({'query': WIKIDATA_QUERY, 'format': 'json'})}"
    payload = fetch_json(url)
    bindings = payload["results"]["bindings"]
    qids = sorted({item["item"]["value"].rsplit("/", 1)[-1] for item in bindings})
    labels = wikidata_labels(qids)
    grouped: dict[str, dict[str, Any]] = {}
    for item in bindings:
        qid = item["item"]["value"].rsplit("/", 1)[-1]
        identity = labels.get(qid, {"name": qid, "name_fa": "", "aliases": []})
        candidate = grouped.setdefault(
            qid,
            {
                "external_id": qid,
                "entity_type": "brand",
                "name": identity["name"],
                "name_fa": identity["name_fa"],
                "aliases": identity["aliases"],
                "country_code_candidates": [],
                "official_website_candidates": [],
                "source_url": f"https://www.wikidata.org/wiki/{qid}",
                "coverage_level": "D0",
                "conflict_status": "unreviewed",
            },
        )
        if country := item.get("countryCode", {}).get("value", ""):
            candidate["country_code_candidates"].append(country)
        if website := item.get("website", {}).get("value", ""):
            candidate["official_website_candidates"].append(website)
    candidates = list(grouped.values())
    for candidate in candidates:
        candidate["country_code_candidates"] = sorted(
            set(candidate["country_code_candidates"])
        )
        candidate["official_website_candidates"] = sorted(
            set(candidate["official_website_candidates"])
        )
    return {
        "source_code": "wikidata-cc0",
        "request_url": url,
        "query": WIKIDATA_QUERY,
        "parser": {"name": "wikidata_brand_sparql", "version": "1.0.0"},
        "license": "CC0-1.0",
        "fetched_at": datetime.now(UTC).isoformat(),
        "count": len(candidates),
        "candidates": candidates,
    }


def collect_open_beauty_facts() -> dict[str, Any]:
    first_url = f"{OBF_BRANDS_ENDPOINT}?page_size=1000&page=1"
    payload = fetch_json(first_url)
    tags = list(payload.get("tags", []))
    reported_count = int(payload.get("count", 0))
    request_urls = [first_url]
    for page in range(2, (reported_count + 999) // 1000 + 1):
        page_url = f"{OBF_BRANDS_ENDPOINT}?page_size=1000&page={page}"
        page_payload = fetch_json(page_url)
        request_urls.append(page_url)
        page_tags = page_payload.get("tags", [])
        if not page_tags:
            break
        tags.extend(page_tags)
    unique_tags = {item["id"]: item for item in tags if item.get("id")}
    candidates = [
        {
            "external_id": item["id"],
            "entity_type": "brand",
            "name": item["name"],
            "observed_product_count": item.get("products", 0),
            "source_url": item.get("url", ""),
            "coverage_level": "D0",
            "conflict_status": "community_source_unverified",
        }
        for item in unique_tags.values()
        if item.get("id") and item.get("name")
    ]
    return {
        "source_code": "open-beauty-facts-odbl",
        "request_url": first_url,
        "request_urls": request_urls,
        "parser": {"name": "obf_brand_facet", "version": "1.0.0"},
        "license": "ODbL-1.0",
        "isolation_policy": "candidate-only; no public projection; image reuse excluded",
        "reported_facet_count": reported_count,
        "fetched_at": datetime.now(UTC).isoformat(),
        "count": len(candidates),
        "candidates": candidates,
    }


def write_capture(directory: Path, name: str, payload: dict[str, Any]) -> None:
    serialized = (
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    )
    path = directory / name
    path.write_text(serialized, encoding="utf-8")
    digest = hashlib.sha256(serialized.encode()).hexdigest()
    print(f"{path}: {payload['count']} candidates, sha256={digest}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, default=Path("data/phase-2"))
    parser.add_argument(
        "--source", choices=("all", "wikidata", "open-beauty-facts"), default="all"
    )
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if args.source in ("all", "wikidata"):
        write_capture(
            args.output, "discovery.wikidata.generated.json", collect_wikidata()
        )
    if args.source in ("all", "open-beauty-facts"):
        write_capture(
            args.output,
            "discovery.open-beauty-facts.generated.json",
            collect_open_beauty_facts(),
        )


if __name__ == "__main__":
    main()
