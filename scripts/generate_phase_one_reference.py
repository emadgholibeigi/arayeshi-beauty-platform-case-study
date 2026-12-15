"""Generate deterministic Phase 1 ISO/CLDR/IANA reference data."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path
from zoneinfo import available_timezones

import babel
import pycountry
from babel import Locale
from babel.core import get_global

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "data" / "phase-1" / "global_reference.generated.json"


def localized(mapping: object, code: str) -> str | None:
    try:
        return str(mapping[code])  # type: ignore[index]
    except (KeyError, TypeError):
        return None


def main() -> None:
    fa = Locale.parse("fa_IR")
    en = Locale.parse("en_US")
    fractions = get_global("currency_fractions")
    default_fraction = fractions["DEFAULT"]
    payload = {
        "metadata": {
            "generated_at": datetime.now(UTC).date().isoformat(),
            "pycountry_version": pycountry.__version__,
            "babel_version": babel.__version__,
            "standards": [
                "ISO 3166-1",
                "ISO 639",
                "ISO 4217",
                "IANA tzdb",
                "Unicode CLDR",
            ],
        },
        "countries": sorted(
            [
                {
                    "alpha_2": item.alpha_2,
                    "alpha_3": item.alpha_3,
                    "numeric": item.numeric,
                    "name_en": localized(en.territories, item.alpha_2) or item.name,
                    "name_fa": localized(fa.territories, item.alpha_2),
                }
                for item in pycountry.countries
            ],
            key=lambda item: item["alpha_2"],
        ),
        "languages": sorted(
            [
                {
                    "alpha_2": getattr(item, "alpha_2", None),
                    "alpha_3": getattr(item, "alpha_3", None),
                    "bibliographic": getattr(item, "bibliographic", None),
                    "name": item.name,
                }
                for item in pycountry.languages
                if getattr(item, "alpha_3", None)
            ],
            key=lambda item: item["alpha_3"],
        ),
        "currencies": sorted(
            [
                {
                    "alpha_3": item.alpha_3,
                    "numeric": item.numeric,
                    "name_en": localized(en.currencies, item.alpha_3) or item.name,
                    "name_fa": localized(fa.currencies, item.alpha_3),
                    "minor_units": fractions.get(item.alpha_3, default_fraction)[0],
                }
                for item in pycountry.currencies
            ],
            key=lambda item: item["alpha_3"],
        ),
        "timezones": sorted(available_timezones()),
    }
    OUTPUT.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2, sort_keys=False) + "\n",
        encoding="utf-8",
    )
    print(
        f"Generated {OUTPUT}: {len(payload['countries'])} countries, "
        f"{len(payload['languages'])} languages, {len(payload['currencies'])} currencies, "
        f"{len(payload['timezones'])} timezones."
    )


if __name__ == "__main__":
    main()
