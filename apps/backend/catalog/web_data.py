from __future__ import annotations

import hashlib
import json
import re
import time
from datetime import UTC, datetime
from decimal import Decimal, InvalidOperation
from typing import Any
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from django.utils.text import slugify

OPEN_BEAUTY_FACTS_BASE_URL = "https://world.openbeautyfacts.org"
OPEN_BEAUTY_FACTS_FIELDS = (
    "code",
    "product_name",
    "product_name_en",
    "product_name_fa",
    "generic_name",
    "brands",
    "brands_tags",
    "categories",
    "categories_tags",
    "quantity",
    "product_quantity",
    "product_quantity_unit",
    "ingredients_text",
    "ingredients_text_en",
    "ingredients_text_fa",
    "labels_tags",
    "countries_tags",
    "lang",
    "image_front_url",
    "last_modified_t",
    "completeness",
    "packaging",
)

CATEGORY_RULES: tuple[tuple[tuple[str, ...], str], ...] = (
    (("liquid-lipstick",), "liquid_lipstick"),
    (("lip-gloss",), "lip_gloss"),
    (("lip-liner",), "lip_liner"),
    (("lipstick", "lipsticks"), "lipstick"),
    (("mascara",), "mascara"),
    (("eyeliner",), "eyeliner"),
    (("eye-shadow", "eyeshadow"), "eyeshadow"),
    (("foundation",), "foundation"),
    (("concealer",), "concealer"),
    (("blush",), "blush"),
    (("bronzer",), "bronzer"),
    (("highlighter",), "highlighter"),
    (("primer",), "primer"),
    (("micellar",), "micellar_water"),
    (("face-wash", "facial-cleanser", "cleansers"), "face_wash"),
    (("serum",), "serum"),
    (("eye-cream",), "eye_cream"),
    (("face-cream", "facial-cream"), "face_cream"),
    (("moistur",), "moisturizer"),
    (("sunscreen", "sun-protection", "sun-care"), "sunscreen"),
    (("face-mask", "facial-mask"), "face_mask"),
    (("toner",), "toner"),
    (("shampoo",), "shampoo"),
    (("conditioner",), "conditioner"),
    (("hair-mask",), "hair_mask"),
    (("hair-oil",), "hair_oil"),
    (("hair-color", "hair-dye"), "hair_color"),
    (("perfume", "fragrance", "eau-de"), "fragrance"),
    (("body-mist",), "body_mist"),
    (("body-wash", "shower-gel"), "body_wash"),
    (("body-lotion",), "body_lotion"),
    (("hand-cream", "hand-care"), "hand_care"),
    (("deodorant", "antiperspirant"), "deodorant"),
    (("nail-polish", "nail-varnish"), "nail_polish"),
    (("toothpaste",), "toothpaste"),
    (("mouthwash",), "mouthwash"),
    (("shaving",), "shaving"),
)

COUNTRY_CODES = {
    "belgium": "BE",
    "brazil": "BR",
    "canada": "CA",
    "china": "CN",
    "france": "FR",
    "germany": "DE",
    "india": "IN",
    "iran": "IR",
    "italy": "IT",
    "japan": "JP",
    "netherlands": "NL",
    "poland": "PL",
    "south-korea": "KR",
    "spain": "ES",
    "sweden": "SE",
    "switzerland": "CH",
    "turkey": "TR",
    "united-arab-emirates": "AE",
    "united-kingdom": "GB",
    "united-states": "US",
}


def clean_text(value: Any, *, limit: int) -> str:
    return re.sub(r"\s+", " ", str(value or "")).strip()[:limit]


def first_brand(record: dict[str, Any]) -> str:
    named = clean_text(str(record.get("brands") or "").split(",")[0], limit=220)
    if named:
        return named
    tags = record.get("brands_tags") or []
    if isinstance(tags, list):
        for item in tags:
            value = clean_text(item, limit=220)
            if value:
                return value
    return ""


def product_name(record: dict[str, Any]) -> str:
    for key in ("product_name_fa", "product_name_en", "product_name", "generic_name"):
        value = clean_text(record.get(key), limit=280)
        if value:
            return value
    return ""


def category_code(record: dict[str, Any]) -> str:
    values = record.get("categories_tags") or []
    haystack = " ".join(str(value).casefold() for value in values)
    haystack += " " + str(record.get("categories") or "").casefold()
    for needles, code in CATEGORY_RULES:
        if any(needle in haystack for needle in needles):
            return code
    return "beauty"


def country_code(record: dict[str, Any]) -> str:
    for raw in record.get("countries_tags") or []:
        value = str(raw).casefold().split(":", 1)[-1]
        if value in COUNTRY_CODES:
            return COUNTRY_CODES[value]
    return ""


def quantity(record: dict[str, Any]) -> tuple[Decimal | None, str, str]:
    raw = clean_text(record.get("quantity"), limit=120)
    value = record.get("product_quantity")
    unit = clean_text(record.get("product_quantity_unit"), limit=20).casefold()
    if value not in (None, ""):
        try:
            amount = Decimal(str(value)).quantize(Decimal("0.001"))
            return amount, unit or "count", raw or f"{amount} {unit}".strip()
        except (InvalidOperation, ValueError):
            pass
    match = re.search(r"(\d+(?:[.,]\d+)?)\s*(ml|cl|l|mg|g|kg|oz|fl\.?\s*oz|count|pcs?)", raw, re.I)
    if not match:
        return None, "", raw
    try:
        amount = Decimal(match.group(1).replace(",", ".")).quantize(Decimal("0.001"))
    except InvalidOperation:
        return None, "", raw
    return amount, match.group(2).casefold().replace(".", "").replace(" ", ""), raw


def ingredient_text(record: dict[str, Any]) -> str:
    for key in ("ingredients_text_fa", "ingredients_text_en", "ingredients_text"):
        value = clean_text(record.get(key), limit=20_000)
        if value:
            return value
    return ""


def stable_slug(prefix: str, name: str, external_id: str, *, max_length: int = 300) -> str:
    suffix = hashlib.sha256(external_id.encode()).hexdigest()[:10]
    stem = slugify(name, allow_unicode=False) or prefix
    stem = stem[: max_length - len(prefix) - len(suffix) - 2].strip("-")
    return f"{prefix}-{stem}-{suffix}"


def source_url(code: str) -> str:
    return f"{OPEN_BEAUTY_FACTS_BASE_URL}/product/{code}"


def observed_at(record: dict[str, Any]) -> datetime:
    try:
        return datetime.fromtimestamp(int(record.get("last_modified_t") or 0), tz=UTC)
    except (OSError, TypeError, ValueError):
        return datetime.now(tz=UTC)


def inferred_form(category: str, unit: str) -> str:
    if category in {"fragrance", "body_mist", "deodorant"}:
        return "spray"
    if category in {"face_cream", "eye_cream", "moisturizer", "conditioner", "hair_mask"}:
        return "cream"
    if category in {"serum", "hair_oil"}:
        return "oil"
    if category in {"face_mask", "sunscreen"}:
        return "cream"
    if category in {"powder", "blush", "bronzer", "highlighter", "eyeshadow"}:
        return "powder"
    if category in {"lipstick", "lip_liner"}:
        return "solid"
    if unit in {"g", "mg", "kg", "oz"}:
        return "solid"
    return "liquid"


def source_attributes(record: dict[str, Any], *, category: str) -> dict[str, Any]:
    amount, unit, raw_quantity = quantity(record)
    market = country_code(record)
    attributes: dict[str, Any] = {
        "target_audience": ["all"],
        "country_of_origin": "not_stated",
        "form": inferred_form(category, unit),
        "net_quantity": {
            "value": float(amount) if amount is not None else None,
            "unit": unit or "not_stated",
            "label": raw_quantity or "not_stated",
        },
        "barcode": clean_text(record.get("code"), limit=14),
        "source_database": "Open Beauty Facts",
        "source_record_url": source_url(clean_text(record.get("code"), limit=32)),
        "data_license": "ODbL-1.0",
        "image_license": "CC-BY-SA-3.0",
        "original_language": clean_text(record.get("lang"), limit=15) or "unknown",
        "source_categories": [
            clean_text(value, limit=160) for value in record.get("categories_tags") or []
        ],
        "labels": [clean_text(value, limit=160) for value in record.get("labels_tags") or []],
        "countries": [clean_text(value, limit=160) for value in record.get("countries_tags") or []],
        "packaging": clean_text(record.get("packaging"), limit=1000) or "not_stated",
        "source_completeness": float(record.get("completeness") or 0),
        "source_last_modified_at": observed_at(record).isoformat(),
        "data_quality": "community_open_data_unverified_against_current_packaging",
    }
    if market:
        attributes["observed_market"] = market
    if category.startswith("skin") or category in {
        "face_wash",
        "micellar_water",
        "toner",
        "serum",
        "moisturizer",
        "face_cream",
        "eye_cream",
        "sunscreen",
        "exfoliator",
        "face_mask",
        "acne_care",
    }:
        attributes["skin_type"] = ["not_stated"]
        attributes["routine_step"] = {
            "face_wash": "cleanse",
            "micellar_water": "cleanse",
            "toner": "tone",
            "serum": "treat",
            "moisturizer": "moisturize",
            "face_cream": "moisturize",
            "eye_cream": "treat",
            "sunscreen": "protect",
        }.get(category, "not_stated")
    if category in {"shampoo", "conditioner", "hair_mask", "hair_oil", "hair_color"}:
        attributes["hair_type"] = ["not_stated"]
    if category in {"body_lotion", "body_mist", "body_wash", "hand_care", "deodorant"}:
        attributes["body_area"] = ["not_stated"]
    if category in {"toothpaste", "mouthwash"}:
        attributes["age_range"] = "not_stated"
    if category == "sunscreen":
        attributes["spf"] = 0
        attributes["uva_claim"] = "not_stated"
    if category == "fragrance":
        attributes["concentration"] = "not_stated"
        attributes["olfactive_family"] = ["not_stated"]
    if category == "nail_polish":
        attributes["finish"] = "not_stated"
    if category in {
        "lipstick",
        "liquid_lipstick",
        "lip_gloss",
        "lip_liner",
        "foundation",
        "concealer",
        "blush",
        "bronzer",
        "highlighter",
        "primer",
        "mascara",
        "eyeliner",
        "eyeshadow",
    }:
        attributes.setdefault("finish", "not_stated")
        attributes["coverage"] = "not_stated"
    if category in {"lipstick", "liquid_lipstick", "lip_gloss", "lip_liner"}:
        attributes["color_family"] = "other"
    if category == "foundation":
        attributes["undertone"] = ["not_stated"]
    return attributes


def normalized_record(
    record: dict[str, Any], *, minimum_completeness: Decimal
) -> dict[str, Any] | None:
    code = clean_text(record.get("code"), limit=32)
    name = product_name(record)
    brand = first_brand(record)
    try:
        completeness = Decimal(str(record.get("completeness") or 0))
    except InvalidOperation:
        completeness = Decimal("0")
    if not code or not name or not brand or completeness < minimum_completeness:
        return None
    category = category_code(record)
    amount, unit, raw_quantity = quantity(record)
    ingredients = ingredient_text(record)
    return {
        "external_id": code,
        "name": name,
        "brand": brand,
        "category_code": category,
        "market": country_code(record),
        "quantity_value": amount,
        "quantity_unit": unit,
        "quantity_label": raw_quantity,
        "ingredient_text": ingredients,
        "image_url": clean_text(record.get("image_front_url"), limit=1000),
        "observed_at": observed_at(record),
        "source_url": source_url(code),
        "attributes": source_attributes(record, category=category),
        "raw": record,
    }


def open_beauty_facts_url(*, page: int, page_size: int) -> str:
    query = urlencode(
        {
            "page": page,
            "page_size": page_size,
            "sort_by": "last_modified_t",
            "fields": ",".join(OPEN_BEAUTY_FACTS_FIELDS),
        }
    )
    return f"{OPEN_BEAUTY_FACTS_BASE_URL}/api/v2/search?{query}"


def fetch_open_json(url: str, *, user_agent: str, retries: int = 4) -> tuple[dict[str, Any], bytes]:
    last_error: Exception | None = None
    for attempt in range(retries):
        request = Request(url, headers={"Accept": "application/json", "User-Agent": user_agent})
        try:
            with urlopen(request, timeout=45) as response:  # noqa: S310 - allowlisted URL only
                raw = response.read()
            payload = json.loads(raw)
            if not isinstance(payload, dict):
                raise ValueError("Expected a JSON object")
            return payload, raw
        except (OSError, ValueError, json.JSONDecodeError) as error:
            last_error = error
            if attempt + 1 < retries:
                time.sleep(min(2**attempt, 8))
    raise RuntimeError(f"Open Beauty Facts request failed: {last_error}")
