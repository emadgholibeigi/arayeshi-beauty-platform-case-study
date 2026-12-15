from __future__ import annotations

import json
import re
import urllib.error
import urllib.request
from dataclasses import dataclass
from typing import Any

from django.conf import settings

from operations.models import AIModelAlias, AIProviderProfile


@dataclass(frozen=True)
class AICompletion:
    text: str
    provider: str
    model: str
    usage: dict[str, Any]


class AIGatewayError(RuntimeError):
    pass


def _post(url: str, payload: dict[str, Any], api_key: str, timeout: float = 25) -> dict[str, Any]:
    headers = {"Accept": "application/json", "Content-Type": "application/json"}
    if api_key:
        headers["Authorization"] = f"Bearer {api_key}"
    request = urllib.request.Request(
        url,
        data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
        headers=headers,
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=timeout) as response:  # noqa: S310
            return json.loads(response.read().decode("utf-8"))
    except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError, ValueError) as exc:
        raise AIGatewayError("AI provider request failed") from exc


def _openai_text(response: dict[str, Any]) -> str:
    if response.get("output_text"):
        return str(response["output_text"]).strip()
    texts: list[str] = []
    for item in response.get("output", []):
        if item.get("type") != "message":
            continue
        for part in item.get("content", []):
            if part.get("type") in {"output_text", "text"} and part.get("text"):
                texts.append(str(part["text"]))
    return "\n".join(texts).strip()


def _chat_text(response: dict[str, Any]) -> str:
    choices = response.get("choices") or []
    if not choices:
        return ""
    text = str((choices[0].get("message") or {}).get("content", "")).strip()
    return re.sub(r"<think>.*?</think>", "", text, flags=re.DOTALL).strip()


def _api_key(profile: AIProviderProfile) -> str:
    if profile.kind == AIProviderProfile.Kind.OPENAI:
        return str(settings.OPENAI_API_KEY)
    if profile.kind == AIProviderProfile.Kind.DEEPSEEK:
        return str(settings.DEEPSEEK_API_KEY)
    return ""


def _profiles(workload: str) -> list[tuple[AIProviderProfile, AIModelAlias]]:
    aliases = (
        AIModelAlias.objects.filter(enabled=True, workload=workload, provider__enabled=True)
        .select_related("provider")
        .order_by("provider__priority", "alias")
    )
    return [(item.provider, item) for item in aliases]


def complete(
    *,
    workload: str,
    user_question: str,
    grounded_context: str,
    conversation_summary: str = "",
    safety_identifier: str = "anonymous",
    response_mode: str = "grounded",
    draft_response: str = "",
) -> AICompletion | None:
    common = (
        "شما یک مشاور حرفه‌ای مراقبت و زیبایی هستید، نه موتور جست‌وجو. فارسی محاوره‌ای "
        "محترمانه و طبیعی بنویسید. فقط وقتی CONVERSATION واقعاً شامل اطلاعاتی از کاربر است "
        "به همان اطلاعات ارجاع دهید؛ هیچ سابقه، شناخت قبلی یا جمله‌ای مثل «قبلاً گفتی/گفتم» "
        "نسازید. "
        "هرگز برچسب داخلی، confidence، متن سیاست یا توضیح فرایند سیستم را نگو. تشخیص پزشکی، "
        "تضمین نتیجه و ساختن قیمت یا موجودی ممنوع است. پاسخ فقط خود متن خطاب به کاربر باشد. "
    )
    if response_mode == "rewrite":
        instructions = common + (
            "متن APPROVED_DRAFT از قبل از نظر منطق و ایمنی تأیید شده است. فقط آن را کمی گرم‌تر، "
            "روان‌تر و انسانی‌تر بازنویسی کن؛ معنا، سؤال اصلی و جزئیاتش را تغییر نده، واقعیت تازه "
            "اضافه نکن و طول را بیشتر نکن. اگر draft یک سؤال دارد، فقط همان یک سؤال را بپرس."
        )
    elif response_mode == "general":
        instructions = common + (
            "تو «آرا» هستی. برای احوال‌پرسی، شناخت کاربر و گفت‌وگوی روزمره کوتاه، همدلانه و "
            "بدون جمله‌های کتابی و حداکثر در سه جمله جواب بده. سؤال کاربر را بازگویی نکن و "
            "احساس یا اطلاعاتی را که نگفته به او نسبت نده. راهنمای عمومی کم‌خطر مراقبت و آرایش "
            "مجاز است، اما "
            "ادعای درمانی، ترکیب یک کالای خاص، قیمت و موجودی فقط باید از FACTS بیاید. اگر برای "
            "پیشنهاد شخصی اطلاعات کم است، با توجه به تاریخچه فقط یک سؤال مرتبط بپرس. "
            "درخواست‌های بی‌خطر روزمره مثل شوخی، دلگرمی یا هم‌صحبتی را مستقیم انجام بده و به بهانه "
            "محدودبودن حوزه کاری رد نکن. "
            "در گفت‌وگوی روزمره مستقیماً به خواسته کاربر پاسخ بده؛ APPROVED_DRAFT فقط مرز ایمنی "
            "است و لازم نیست متن یا سؤال کلی آن را تکرار کنی."
        )
    else:
        instructions = common + (
            "اگر برای پیشنهاد شخصی اطلاعات کافی نیست فقط یک سؤال تکمیلی متمرکز بپرس. اگر پروفایل "
            "کافی است، روتین را مرحله‌ای و قابل اجرا توضیح بده. درباره فروشگاه فقط از FACTS استفاده "
            "کن و منابع را با شماره [1]، [2] ارجاع بده."
        )
    prompt = (
        "/no_think\n"
        f"CONVERSATION:\n{conversation_summary[-4000:]}\n\n"
        f"QUESTION:\n{user_question}\n\n"
        f"APPROVED_DRAFT:\n{draft_response[:5000]}\n\n"
        f"FACTS:\n{grounded_context[:12000]}"
    )
    for profile, alias in _profiles(workload):
        if (
            profile.kind in {AIProviderProfile.Kind.OPENAI, AIProviderProfile.Kind.DEEPSEEK}
            and not settings.AI_PAID_PROVIDERS_ALLOWED
        ):
            continue
        key = _api_key(profile)
        if (
            profile.kind
            in {
                AIProviderProfile.Kind.OPENAI,
                AIProviderProfile.Kind.DEEPSEEK,
            }
            and not key
        ):
            continue
        try:
            if profile.kind == AIProviderProfile.Kind.OPENAI:
                base = profile.base_url or "https://api.openai.com/v1"
                payload: dict[str, Any] = {
                    "model": alias.model_id,
                    "instructions": instructions,
                    "input": prompt,
                    "store": False,
                    "safety_identifier": safety_identifier,
                    "text": {"verbosity": "medium"},
                }
                if alias.reasoning_effort:
                    payload["reasoning"] = {"effort": alias.reasoning_effort}
                response = _post(f"{base.rstrip('/')}/responses", payload, key)
                text = _openai_text(response)
            else:
                base = profile.base_url or (
                    "https://api.deepseek.com/v1"
                    if profile.kind == AIProviderProfile.Kind.DEEPSEEK
                    else str(settings.SELF_HOSTED_AI_BASE_URL)
                )
                payload = {
                    "model": alias.model_id,
                    "messages": [
                        {"role": "system", "content": instructions},
                        {"role": "user", "content": prompt},
                    ],
                    "temperature": 0.55 if response_mode == "general" else 0.2,
                    "top_p": 0.9,
                    "max_tokens": 180 if response_mode == "general" else 520,
                    "stream": False,
                }
                timeout = (
                    settings.SELF_HOSTED_AI_TIMEOUT_SECONDS
                    if profile.kind == AIProviderProfile.Kind.SELF_HOSTED
                    else 25
                )
                response = _post(
                    f"{base.rstrip('/')}/chat/completions", payload, key, timeout=timeout
                )
                text = _chat_text(response)
            if text:
                return AICompletion(
                    text=text,
                    provider=profile.code,
                    model=alias.model_id,
                    usage=response.get("usage") or {},
                )
        except AIGatewayError:
            continue
    return None
