from __future__ import annotations

import re
from typing import Any

SKIN_TYPE_LABELS = {
    "oily": "چرب",
    "dry": "خشک",
    "combination": "مختلط",
    "normal": "نرمال",
    "uncertain": "هنوز نامشخص",
}

CONCERN_LABELS = {
    "acne": "جوش و منافذ",
    "dehydration": "کم‌آبی و کشیدگی",
    "pigmentation": "لک و تیرگی",
    "redness": "قرمزی و تحریک",
    "texture": "بافت ناهموار",
    "aging": "خطوط و مراقبت پیشگیرانه",
    "maintenance": "حفظ سلامت و سادگی روتین",
}


def new_skin_profile() -> dict[str, Any]:
    return {
        "mode": "skin_consultation",
        "user_name": "",
        "skin_type": "",
        "skin_type_uncertain": False,
        "concerns": [],
        "sensitive": None,
        "sensitivity_uncertain": False,
        "budget": "",
        "routine_level": "",
        "stage": "skin_type",
    }


def extract_user_name(text: str) -> str:
    cleaned = " ".join(text.strip().replace("‌", " ").split())
    patterns = (
        r"(?:اسم|نام)\s+من\s+([آ-یA-Za-z-]{2,24}?)(?:هست|است|ه)"
        r"(?=\s*(?:[،,؛;.!؟?]|و\s+اسم|$))",
        r"(?:اسم|نام)\s+من\s+(.+?)(?:هست|است|[،,؛;.!؟?]|$)",
        r"(?:اسمم|نامم)\s+(.+?)(?:هست|است|[،,؛;.!؟?]|$)",
        r"من\s+(.+?)\s+(?:هستم|ام)(?:[.!؟?]|$)",
        r"منو\s+(.+?)\s+صدا\s+(?:کن|بزن)",
    )
    for pattern in patterns:
        match = re.search(pattern, cleaned, flags=re.IGNORECASE)
        if not match:
            continue
        candidate = match.group(1).strip(" .،؛!؟?")
        if 1 < len(candidate) <= 32 and len(candidate.split()) <= 3:
            return candidate
    return ""


def extract_name_reply(text: str) -> str:
    candidate = " ".join(text.strip().replace("‌", " ").split()).strip(" .،؛!؟?")
    blocked = (
        "نمیدون",
        "نمی دون",
        "اسم",
        "پوست",
        "محصول",
        "روتین",
        "سلام",
        "مرسی",
    )
    if (
        1 < len(candidate) <= 32
        and len(candidate.split()) <= 3
        and not any(part in candidate for part in blocked)
    ):
        return candidate
    return ""


def asks_user_name(normalized: str) -> bool:
    return any(
        phrase in normalized
        for phrase in (
            "اسم منو میدونی",
            "اسم من رو میدونی",
            "نام منو میدونی",
            "اسم منو یادت هست",
            "اسم من رو یادت هست",
            "نام منو یادت هست",
            "اسمم یادت هست",
            "منو میشناسی",
            "من کیم",
        )
    )


def asks_assistant_name(normalized: str) -> bool:
    return any(
        phrase in normalized
        for phrase in ("اسمت چیه", "اسم تو چیه", "نامت چیه", "تو کی هستی")
    )


def is_uncertain_answer(normalized: str) -> bool:
    return any(
        phrase in normalized
        for phrase in (
            "نمیدونم",
            "نمی دونم",
            "مطمئن نیستم",
            "مطمین نیستم",
            "نمیتونم تشخیص بدم",
            "نمی تونم تشخیص بدم",
            "اطلاع ندارم",
        )
    )


def is_skin_consultation_request(normalized: str, state: dict[str, Any]) -> bool:
    if state.get("mode") == "skin_consultation":
        explicit_hair_topic = any(
            phrase in normalized
            for phrase in (
                "موهام",
                "مو ",
                "موهای من",
                "پوست سر",
                "شامپو",
                "نرم کننده",
                "ریزش مو",
            )
        )
        explicit_shopping_topic = any(
            phrase in normalized
            for phrase in (
                "قیمت",
                "موجوده",
                "موجودی",
                "سفارشم",
                "کد رهگیری",
                "محصولات ",
                "برند ",
                "مقایسه کن",
                "رژ لب",
            )
        )
        if explicit_hair_topic or explicit_shopping_topic:
            return False
        return True
    skin_context = any(
        phrase in normalized
        for phrase in (
            "پوستم",
            "پوست من",
            "برای پوست",
            "به پوست",
            "صورتم",
            "روتین پوستی",
            "روتین پوست",
            "مراقبت پوست",
            "مشاوره پوست",
            "ادامه پوست",
        )
    )
    advice_context = any(
        phrase in normalized
        for phrase in (
            "چی بزنم",
            "چی استفاده کنم",
            "چه استفاده کنم",
            "چی خوبه",
            "چی کار کنم",
            "چیکار کنم",
            "چه کار کنم",
            "باید چیکار",
            "پیشنهاد بده",
            "از کجا شروع",
            "روتین",
            "راهنمایی",
            "مشاوره",
            "کدام کرم",
            "کدوم کرم",
            "چه کرمی",
            "مناسب تر",
            "مناسب‌تر",
            "کدومه",
        )
    )
    concern_context = any(
        phrase in normalized
        for phrase in (
            "جوش",
            "لک",
            "کدر",
            "خشک",
            "چرب",
            "حساس",
            "قرمز",
            "منافذ",
        )
    )
    return skin_context and (advice_context or concern_context)


def _contains(normalized: str, phrases: tuple[str, ...]) -> bool:
    tokens = set(normalized.split())
    return any(
        phrase in tokens if " " not in phrase and len(phrase) <= 2 else phrase in normalized
        for phrase in phrases
    )


def update_skin_profile(profile: dict[str, Any], normalized: str) -> dict[str, Any]:
    updated = {**new_skin_profile(), **profile}
    current_stage = updated.get("stage") or "skin_type"
    uncertain = is_uncertain_answer(normalized)
    wants_immediate_baseline = _contains(
        normalized,
        (
            "سوال نپرس",
            "سؤال نپرس",
            "بدون سوال",
            "بدون سؤال",
            "فقط یه روتین ساده",
            "فقط یک روتین ساده",
        ),
    )

    combination = _contains(
        normalized,
        (
            "مختلط",
            "تی زون",
            "t zone",
            "پیشونی چرب",
            "پیشانی چرب",
            "پیشانی و بینی",
            "گونه خشک",
            "بعضی جاها چرب",
        ),
    )
    oily = _contains(
        normalized,
        ("چرب", "زود چرب", "برق میفته", "براق میشه", "چربی زیاد", "منافذ باز"),
    )
    dry = _contains(
        normalized,
        ("خشک", "کشیده میشه", "کشیدگی", "پوسته پوسته", "زبر", "خارش خشکی"),
    )
    normal = _contains(
        normalized,
        ("نرمال", "معمولی", "نه چرب نه خشک", "نه چربه نه خشک", "نه چرب نه خشکه"),
    )
    if uncertain and current_stage == "skin_type":
        updated["skin_type"] = "uncertain"
        updated["skin_type_uncertain"] = True
    elif normal:
        updated["skin_type"] = "normal"
        updated["skin_type_uncertain"] = False
    elif combination or (oily and dry):
        updated["skin_type"] = "combination"
        updated["skin_type_uncertain"] = False
    elif oily:
        updated["skin_type"] = "oily"
        updated["skin_type_uncertain"] = False
    elif dry:
        updated["skin_type"] = "dry"
        updated["skin_type_uncertain"] = False

    concerns = set(updated.get("concerns") or [])
    concern_phrases = {
        "acne": ("جوش", "آکنه", "سرسیاه", "جای جوش", "منافذ"),
        "dehydration": ("کم آب", "دهیدراته", "کشیدگی", "پوسته", "خشکی"),
        "pigmentation": ("لک", "تیرگی", "کدر", "کدری", "جای جوش"),
        "redness": ("قرمز", "التهاب", "سوزش", "تحریک"),
        "texture": ("بافت", "ناهموار", "دانه ریز"),
        "aging": ("چروک", "خط ریز", "افتادگی", "ضد پیری", "پیری"),
        "maintenance": (
            "سالم",
            "سلامت",
            "مراقبت معمول",
            "فقط مراقبت",
            "مشکل خاصی ندارم",
        ),
    }
    for concern, phrases in concern_phrases.items():
        if _contains(normalized, phrases):
            concerns.add(concern)
    negative_concerns = {
        "acne": ("جوش ندار", "آکنه ندار", "منافذ مشکلم نیست"),
        "pigmentation": ("لک ندار", "تیرگی ندار"),
        "redness": ("قرمزی ندار", "التهاب ندار"),
        "aging": ("چروک ندار", "خط ریز ندار"),
    }
    for concern, phrases in negative_concerns.items():
        if _contains(normalized, phrases):
            concerns.discard(concern)
    if uncertain and current_stage == "concerns" and not concerns:
        concerns.add("maintenance")
    if wants_immediate_baseline and not concerns:
        concerns.add("maintenance")
    updated["concerns"] = sorted(concerns)

    if _contains(
        normalized,
        (
            "حساس نیست",
            "حساس هم نیست",
            "حساسیت ندار",
            "هیچ حساسیتی ندار",
            "نه حساس",
            "واکنش نمیده",
            "مشکلی ندارم",
        ),
    ):
        updated["sensitive"] = False
        updated["sensitivity_uncertain"] = False
    elif uncertain and current_stage == "sensitive":
        updated["sensitive"] = None
        updated["sensitivity_uncertain"] = True
    elif _contains(
        normalized,
        ("حساس", "زود قرمز", "زود میسوزه", "سوزش", "واکنش میده", "تحریک میشه"),
    ):
        updated["sensitive"] = True
        updated["sensitivity_uncertain"] = False

    if wants_immediate_baseline:
        if not updated["skin_type"]:
            updated["skin_type"] = "uncertain"
            updated["skin_type_uncertain"] = True
        if updated["sensitive"] is None:
            updated["sensitivity_uncertain"] = True

    if _contains(normalized, ("هیچی نمیزنم", "چیزی نمیزنم", "روتین ندار", "تازه شروع")):
        updated["routine_level"] = "none"
    elif _contains(normalized, ("شوینده", "مرطوب", "ضد آفتاب", "سرم", "تونر")):
        updated["routine_level"] = "existing"

    if _contains(normalized, ("اقتصادی", "ارزون", "کم هزینه", "بودجه کم")):
        updated["budget"] = "economy"
    elif _contains(normalized, ("متوسط", "معمولی")):
        updated["budget"] = "standard"
    elif _contains(normalized, ("محدودیت بودجه ندار", "قیمت مهم نیست", "پریمیوم")):
        updated["budget"] = "premium"

    missing = missing_profile_fields(updated)
    updated["stage"] = missing[0] if missing else "routine_ready"
    return updated


def missing_profile_fields(profile: dict[str, Any]) -> list[str]:
    missing: list[str] = []
    if not profile.get("skin_type"):
        missing.append("skin_type")
    if not profile.get("concerns"):
        missing.append("concerns")
    if profile.get("sensitive") is None and not profile.get("sensitivity_uncertain"):
        missing.append("sensitive")
    return missing


def profile_summary(profile: dict[str, Any]) -> str:
    parts: list[str] = []
    if profile.get("skin_type"):
        parts.append(f"پوست {SKIN_TYPE_LABELS.get(profile['skin_type'], profile['skin_type'])}")
    if profile.get("concerns"):
        labels = [CONCERN_LABELS.get(item, item) for item in profile["concerns"]]
        parts.append("دغدغه: " + "، ".join(labels))
    if profile.get("sensitive") is True:
        parts.append("حساس/واکنش‌پذیر")
    elif profile.get("sensitive") is False:
        parts.append("بدون حساسیت شناخته‌شده")
    elif profile.get("sensitivity_uncertain"):
        parts.append("حساسیت نامشخص؛ شروع محافظه‌کارانه")
    return " · ".join(parts) or "هنوز در حال شناخت پوست"


def consultation_progress(profile: dict[str, Any]) -> int:
    known = 3 - len(missing_profile_fields(profile))
    return round(known * 100 / 3)


def clarification_turn(profile: dict[str, Any]) -> tuple[str, list[str]]:
    stage = profile.get("stage")
    name = str(profile.get("user_name") or "").strip()
    address = f"{name}، " if name else ""
    if stage == "skin_type":
        known_concerns = [
            CONCERN_LABELS.get(item, item) for item in profile.get("concerns") or []
        ]
        if known_concerns:
            opening = (
                f"{address}حتماً؛ هدفت را گرفتم: {'، '.join(known_concerns)}. برای اینکه "
                "از یک قدم ساده و مناسب شروع کنیم، "
            )
        else:
            opening = (
                f"{address}حتماً؛ بیا یک روتین ساده و قابل‌اجرا برای خودت بچینیم. برای شروع، "
            )
        return (
            f"{opening}دو سه ساعت بعد از شستن صورتت چه اتفاقی می‌افتد؟ کل صورت براق می‌شود، "
            "پوستت کشیده و خشک می‌شود، یا بیشتر پیشانی و بینی چرب‌اند؟",
            [
                "کل صورتم زود چرب می‌شود",
                "پوستم کشیده و خشک می‌شود",
                "بیشتر پیشانی و بینی چرب‌اند",
            ],
        )
    if stage == "concerns":
        skin = SKIN_TYPE_LABELS.get(profile.get("skin_type"), "نامشخص")
        observation = (
            "اشکالی ندارد که هنوز نوع پوستت را دقیق نمی‌دانی"
            if profile.get("skin_type_uncertain")
            else f"از توضیحت، پوستت بیشتر به نوع {skin} می‌خورد"
        )
        return (
            f"{address}{observation}. حالا مهم‌ترین چیزی که می‌خواهی بهتر شود چیست؟ "
            "اگر چند مورد داری، مهم‌ترین‌ها را با هم بگو.",
            [
                "جوش و منافذ اذیتم می‌کند",
                "لک و تیرگی دغدغه اصلی من است",
                "فقط یک روتین ساده برای سلامت پوست می‌خواهم",
            ],
        )
    return (
        f"{address}فقط یک نکته دیگر: با محصولات جدید معمولاً سوزش، قرمزی یا خارش داری؟ "
        "اگر مطمئن نیستی هم کاملاً طبیعی است؛ در آن صورت از مسیر محافظه‌کارانه شروع می‌کنیم.",
        [
            "بله، زود می‌سوزد یا قرمز می‌شود",
            "نه، حساسیت شناخته‌شده ندارم",
            "گاهی واکنش می‌دهد ولی مطمئن نیستم",
        ],
    )


def consultation_payload(profile: dict[str, Any]) -> dict[str, Any]:
    return {
        "kind": "skin",
        "stage": profile.get("stage", "skin_type"),
        "progress": consultation_progress(profile),
        "summary": profile_summary(profile),
        "known": {
            "skin_type": profile.get("skin_type") or None,
            "concerns": profile.get("concerns") or [],
            "sensitive": profile.get("sensitive"),
            "budget": profile.get("budget") or None,
        },
        "missing": missing_profile_fields(profile),
    }


def skin_routine_followup(
    profile: dict[str, Any], normalized: str
) -> tuple[str, list[str], str] | None:
    if profile.get("stage") != "routine_ready":
        return None
    name = str(profile.get("user_name") or "").strip()
    address = f"{name}، " if name else ""
    if _contains(normalized, ("خلاصه", "کوتاه", "ساده تر", "ساده‌تر")):
        return (
            f"{address}خلاصه‌اش این است: صبح شوینده ملایم، مرطوب‌کننده و ضدآفتاب "
            "SPF 30 یا بیشتر؛ شب شوینده ملایم و مرطوب‌کننده. فعلاً همین پنج قدم کافی است.",
            ["چطور محصولات مناسب هر مرحله را انتخاب کنم؟", "چرا ضدآفتاب مهم است؟"],
            "skin_routine_summary",
        )
    if "ضد آفتاب" in normalized and _contains(
        normalized, ("چرا", "لازمه", "لازم", "هر روز", "چند بار")
    ):
        return (
            f"{address}چون نور فرابنفش می‌تواند لک را پررنگ‌تر کند و به پوست آسیب بزند. "
            "صبح ضدآفتاب وسیع‌الطیف SPF 30 یا بیشتر بزن؛ وقتی بیرون هستی، عرق می‌کنی یا "
            "صورتت را می‌شویی، تمدید را طبق برچسب همان محصول انجام بده.",
            ["برای پوست من چه بافتی بهتر است؟", "روتین را دوباره کوتاه بگو"],
            "sunscreen_explanation",
        )
    if _contains(normalized, ("از کجا شروع", "اول کدوم", "اول کدام", "همه رو باهم")):
        return (
            f"{address}همه را یک‌جا عوض نکن. اول شوینده، مرطوب‌کننده و ضدآفتاب پایه را "
            "ثابت کن؛ محصول تازه را یکی‌یکی اضافه کن تا اگر پوستت واکنش داد، علتش معلوم باشد.",
            ["روتین پایه را کوتاه بگو", "از کاتالوگ گزینه نشان بده"],
            "skin_routine_start_order",
        )
    return None


HAIR_ISSUE_LABELS = {
    "dry_frizz": "خشکی و وز ساقه",
    "damage": "آسیب و شکنندگی",
    "dandruff": "شوره و ناراحتی پوست سر",
    "shedding": "ریزش مو",
    "maintenance": "مراقبت پایه",
}


def is_hair_consultation_request(normalized: str, state: dict[str, Any]) -> bool:
    if state.get("mode") == "hair_consultation":
        explicit_skin_topic = any(
            phrase in normalized
            for phrase in (
                "پوستم",
                "پوست من",
                "برای پوست",
                "روتین پوست",
                "مراقبت پوست",
                "مشاوره پوست",
                "ادامه پوست",
            )
        )
        if explicit_skin_topic:
            return False
        return True
    hair_context = any(
        phrase in normalized
        for phrase in ("موهام", "مو ", "موهای", "پوست سر", "شامپو", "نرم کننده")
    )
    advice_context = any(
        phrase in normalized
        for phrase in (
            "چی بزنم",
            "چی استفاده",
            "چی کار کنم",
            "چیکار کنم",
            "چه کنم",
            "چه کار کنم",
            "روتین",
            "راهنمایی",
            "مشاوره",
            "پیشنهاد",
            "از کجا شروع",
        )
    )
    issue_context = any(
        phrase in normalized
        for phrase in (
            "خشک",
            "وز",
            "آسیب",
            "موخوره",
            "شوره",
            "خارش",
            "ریزش",
            "میریزه",
            "می ریزه",
        )
    )
    return hair_context and (advice_context or issue_context)


def update_hair_profile(state: dict[str, Any], normalized: str) -> dict[str, Any]:
    paused_skin_profile = (
        state if state.get("mode") == "skin_consultation" else state.get("paused_skin_profile")
    )
    profile = {
        "mode": "hair_consultation",
        "user_name": state.get("user_name", ""),
        "life_stage": state.get("life_stage", ""),
        "hair_issue": state.get("hair_issue", ""),
        "scalp_type": state.get("scalp_type", ""),
        "stage": state.get("stage", "issue"),
        "paused_skin_profile": paused_skin_profile,
    }
    if _contains(normalized, ("ریزش", "میریزه", "می ریزه", "کم پشت", "دسته دسته")):
        profile["hair_issue"] = "shedding"
    elif _contains(normalized, ("دکلره", "رنگ شده", "شکننده", "موخوره", "آسیب")):
        profile["hair_issue"] = "damage"
    elif _contains(normalized, ("شوره", "پوسته", "خارش پوست سر")):
        profile["hair_issue"] = "dandruff"
    elif _contains(normalized, ("خشک", "وز", "گره", "بد حالت")):
        profile["hair_issue"] = "dry_frizz"
    elif _contains(normalized, ("مراقبت ساده", "مشکل خاصی ندار", "سالم بمونه")):
        profile["hair_issue"] = "maintenance"

    uncertain = is_uncertain_answer(normalized)
    if uncertain and profile.get("stage") == "scalp":
        profile["scalp_type"] = "uncertain"
    elif _contains(
        normalized,
        (
            "پوست سرم چرب",
            "ریشه چرب",
            "کف سرم چرب",
            "زود چرب",
            "یک روزه چرب",
            "سریع چرب",
        ),
    ) or (
        "چرب" in normalized.split()
        and _contains(normalized, ("ریشه", "پوست سر", "کف سر"))
    ):
        profile["scalp_type"] = "oily"
    elif _contains(
        normalized,
        ("پوست سرم خشک", "کف سرم خشک", "پوست سر خشک", "کف سر خشک", "خارش دار"),
    ):
        profile["scalp_type"] = "dry"
    elif _contains(normalized, ("پوست سرم معمول", "کف سرم معمول", "نه چرب نه خشک")):
        profile["scalp_type"] = "normal"

    if not profile["hair_issue"]:
        profile["stage"] = "issue"
    elif not profile["scalp_type"]:
        profile["stage"] = "scalp"
    else:
        profile["stage"] = "routine_ready"
    return profile


def hair_consultation_turn(profile: dict[str, Any]) -> tuple[str, list[str]]:
    name = str(profile.get("user_name") or "").strip()
    address = f"{name}، " if name else ""
    if profile.get("stage") == "issue":
        return (
            f"{address}حتماً. بیشتر درگیر خشکی و وز ساقه‌ای، آسیب و موخوره، شوره و خارش "
            "پوست سر یا ریزش مو هستی؟",
            ["ساقه موهام خشک و وزه", "موهام آسیب‌دیده و شکننده است", "شوره و خارش دارم"],
        )
    if profile.get("stage") == "scalp":
        issue = HAIR_ISSUE_LABELS.get(profile.get("hair_issue"), "مراقبت مو")
        return (
            f"{address}متوجه شدم؛ تمرکزمان روی {issue} است. پوست سرت معمولاً زود چرب می‌شود "
            "یا بیشتر خشک و خارش‌دار است؟ این فرق می‌کند شامپو را چطور انتخاب کنیم.",
            ["پوست سرم زود چرب می‌شود", "پوست سرم خشک یا خارش‌دار است", "مطمئن نیستم"],
        )

    scalp = profile.get("scalp_type")
    issue = profile.get("hair_issue")
    scalp_text = {
        "oily": "پوست سرت زود چرب می‌شود",
        "dry": "پوست سرت خشک یا خارش‌پذیر است",
        "normal": "پوست سرت متعادل است",
        "uncertain": "هنوز از نوع پوست سرت مطمئن نیستی",
    }.get(scalp, "وضعیت پوست سرت مشخص نیست")
    lines = [f"{address}خوب، پس {scalp_text}."]
    if scalp == "oily":
        lines.append(
            "شامپو را متناسب با چربی پوست سر و فقط روی ریشه‌ها استفاده کن؛ نرم‌کننده را "
            "از میانه ساقه تا نوک مو بزن، نه روی کف سر."
        )
    elif scalp == "dry":
        lines.append(
            "شامپوی ملایم انتخاب کن و شست‌وشوی خشن یا آب خیلی داغ را کنار بگذار؛ "
            "نرم‌کننده را روی ساقه و نوک مو استفاده کن."
        )
    else:
        lines.append(
            "شامپو را روی پوست سر و نرم‌کننده را فقط روی ساقه و نوک مو استفاده کن؛ "
            "دفعات شست‌وشو را با میزان چربی و فعالیتت تنظیم کن."
        )
    if issue in {"dry_frizz", "damage"}:
        lines.append(
            "برای خشکی و آسیب ساقه، حرارت زیاد و کشش مداوم را کمتر کن و هر بار بعد از "
            "شامپو از نرم‌کننده روی ساقه استفاده کن."
        )
    if issue == "dandruff":
        lines.append(
            "اگر شوره همراه زخم، خارش شدید یا التهاب ماندگار است، فقط با محصول آرایشی "
            "ادامه نده و ارزیابی متخصص بگیر."
        )
    if issue == "shedding":
        lines.append(
            "اگر ریزش ناگهانی، تکه‌ای یا همراه زخم و خارش شدید است، بهتر است علت آن توسط "
            "متخصص بررسی شود."
        )
    return "\n\n".join(lines), [
        "برای شامپو چه ویژگی‌هایی را بررسی کنم؟",
        "محصولات مناسب را نشان بده",
    ]


def hair_consultation_payload(profile: dict[str, Any]) -> dict[str, Any]:
    known = int(bool(profile.get("hair_issue"))) + int(bool(profile.get("scalp_type")))
    parts = []
    if profile.get("hair_issue"):
        parts.append(HAIR_ISSUE_LABELS.get(profile["hair_issue"], profile["hair_issue"]))
    if profile.get("scalp_type"):
        parts.append(
            {
                "oily": "پوست سر چرب",
                "dry": "پوست سر خشک/خارش‌پذیر",
                "normal": "پوست سر متعادل",
                "uncertain": "نوع پوست سر نامشخص",
            }.get(profile["scalp_type"], profile["scalp_type"])
        )
    return {
        "kind": "hair",
        "stage": profile.get("stage", "issue"),
        "progress": known * 50,
        "summary": " · ".join(parts) or "هنوز در حال شناخت مو",
        "known": {
            "hair_issue": profile.get("hair_issue") or None,
            "scalp_type": profile.get("scalp_type") or None,
        },
        "missing": [
            field for field in ("hair_issue", "scalp_type") if not profile.get(field)
        ],
    }


def hair_routine_followup(
    profile: dict[str, Any], normalized: str
) -> tuple[str, list[str], str] | None:
    if profile.get("stage") != "routine_ready":
        return None
    name = str(profile.get("user_name") or "").strip()
    address = f"{name}، " if name else ""
    if _contains(normalized, ("خلاصه", "کوتاه", "ساده تر", "ساده‌تر")):
        return (
            f"{address}خلاصه: شامپو فقط روی پوست سر، نرم‌کننده از میانه ساقه تا نوک مو، "
            "و حرارت و کشش کمتر. همین سه تغییر را اول ثابت نگه دار.",
            ["چند بار موهایم را بشویم؟", "برای شامپو چه چیزی را بررسی کنم؟"],
            "hair_routine_summary",
        )
    if _contains(normalized, ("چند بار", "چند دفعه", "هر چند وقت")) and _contains(
        normalized, ("بشور", "بشوی", "شستشو", "شست و شو")
    ):
        return (
            f"{address}عدد ثابتی برای همه مناسب نیست. با توجه به چربی پوست سر، تعریق و "
            "فعالیتت بشوی؛ اگر پوست سرت زود چرب می‌شود شست‌وشوی منظم با شامپوی مناسب بهتر "
            "از تحمل چربی یا شست‌وشوی خشن است. شامپو را روی ریشه و نرم‌کننده را روی ساقه بزن.",
            ["برای شامپو چه چیزی را بررسی کنم؟", "روتین را کوتاه بگو"],
            "hair_wash_frequency",
        )
    if "شامپو" in normalized and _contains(
        normalized, ("چه", "چی", "ویژگی", "انتخاب", "مناسب")
    ):
        scalp = profile.get("scalp_type")
        need = "کنترل ملایم چربی پوست سر" if scalp == "oily" else "پاک‌کنندگی ملایم"
        return (
            f"{address}برای شامپو اول نیاز پوست سر را ببین، نه خشکی ساقه را؛ برای تو "
            f"{need} مهم است. ادعای محصول و روش مصرفش را بررسی کن و نرم‌کننده را جداگانه "
            "برای ساقه خشک انتخاب کن. اگر شوره، زخم یا خارش ماندگار داری، انتخاب درمانی را "
            "به ارزیابی متخصص بسپار.",
            ["محصولات موجود را نشان بده", "چند بار موهایم را بشویم؟"],
            "hair_shampoo_criteria",
        )
    return None
