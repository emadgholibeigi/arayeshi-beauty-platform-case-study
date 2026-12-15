from __future__ import annotations

import hashlib
import re
import unicodedata

ARABIC_TO_PERSIAN = str.maketrans(
    {
        "ي": "ی",
        "ى": "ی",
        "ئ": "ی",
        "ك": "ک",
        "ة": "ه",
        "ۀ": "ه",
        "ؤ": "و",
        "إ": "ا",
        "أ": "ا",
        "ٱ": "ا",
    }
)
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٠١٢٣٤٥٦٧٨٩", "01234567890123456789")
DIACRITICS = re.compile(r"[\u0610-\u061a\u064b-\u065f\u0670\u06d6-\u06ed]")
WHITESPACE = re.compile(r"\s+")
EMAIL = re.compile(r"(?i)\b[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}\b")
PHONE = re.compile(r"(?<!\d)(?:\+?98|0)?9\d{9}(?!\d)")
LONG_NUMBER = re.compile(r"(?<!\d)\d{8,19}(?!\d)")
URL = re.compile(r"(?i)\b(?:https?://|www\.)\S+")


def normalize_query(value: str) -> str:
    text = unicodedata.normalize("NFKC", value).translate(ARABIC_TO_PERSIAN).translate(DIGITS)
    text = DIACRITICS.sub("", text).replace("\u200c", " ").replace("ـ", "")
    text = re.sub(r"[^\w\s+#.-]", " ", text.lower(), flags=re.UNICODE)
    return WHITESPACE.sub(" ", text).strip()


def redact_query(value: str) -> tuple[str, bool]:
    prepared = unicodedata.normalize("NFKC", value).translate(DIGITS)
    prepared = EMAIL.sub(" REDACTEDEMAIL ", prepared)
    prepared = PHONE.sub(" REDACTEDPHONE ", prepared)
    prepared = LONG_NUMBER.sub(" REDACTEDNUMBER ", prepared)
    prepared = URL.sub(" REDACTEDURL ", prepared)
    redacted = normalize_query(prepared)
    redacted = redacted.replace("redactedemail", "[email]")
    redacted = redacted.replace("redactedphone", "[phone]")
    redacted = redacted.replace("redactednumber", "[number]")
    redacted = redacted.replace("redactedurl", "[url]")
    redacted = WHITESPACE.sub(" ", redacted).strip()[:300]
    return redacted, "[" in redacted


def fingerprint(value: str, secret: str) -> str:
    return hashlib.sha256(f"{secret}:{normalize_query(value)}".encode()).hexdigest()


def safe_filters(value: object) -> dict[str, object]:
    if not isinstance(value, dict):
        return {}
    allowed = {
        "brand",
        "category",
        "lifecycle",
        "country",
        "ingredient_include",
        "ingredient_exclude",
        "in_stock",
        "min_price",
        "max_price",
        "attributes",
        "sort",
    }
    clean: dict[str, object] = {}
    for key, item in value.items():
        if key not in allowed:
            continue
        if isinstance(item, (str, int, float, bool)):
            clean[key] = item
        elif isinstance(item, list):
            clean[key] = [str(part)[:80] for part in item[:20]]
        elif key == "attributes" and isinstance(item, dict):
            clean[key] = {str(k)[:80]: str(v)[:80] for k, v in list(item.items())[:20]}
    return clean
