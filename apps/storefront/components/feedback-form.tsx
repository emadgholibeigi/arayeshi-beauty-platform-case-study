"use client";

import { FormEvent, useState } from "react";

import { api } from "../lib/api";

export function FeedbackForm() {
  const [busy, setBusy] = useState(false);
  const [receipt, setReceipt] = useState("");
  const [error, setError] = useState("");

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setError("");
    const formElement = event.currentTarget;
    const data = new FormData(formElement);
    try {
      const result = await api<{ public_number: string; status: string }>(
        "/engagement/feedback/",
        {
          method: "POST",
          body: JSON.stringify({
            source: "in_product",
            category: data.get("category"),
            body: data.get("body"),
            severity: data.get("severity"),
            segment: "storefront",
            evidence: [],
          }),
        },
      );
      formElement.reset();
      setReceipt(`${result.public_number} · ${result.status}`);
    } catch (cause) {
      setError(
        cause instanceof Error ? cause.message : "ثبت بازخورد انجام نشد.",
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <form className="operations-form" onSubmit={submit}>
      <label>
        موضوع
        <select name="category">
          <option value="feature_request">پیشنهاد قابلیت</option>
          <option value="pain_point">مشکل تجربه</option>
          <option value="accessibility">دسترس‌پذیری</option>
        </select>
      </label>
      <label>
        شدت
        <select name="severity">
          <option value="normal">عادی</option>
          <option value="high">مهم</option>
          <option value="critical">بحرانی</option>
        </select>
      </label>
      <label>
        شرح
        <textarea name="body" minLength={3} maxLength={5000} required />
      </label>
      <button disabled={busy}>{busy ? "در حال ثبت…" : "ثبت بازخورد"}</button>
      <small>
        اطلاعات تماس از متن عمومی حذف می‌شود و بازخورد مشابه به پرونده اصلی متصل
        خواهد شد.
      </small>
      {receipt && (
        <p className="proof-chip" aria-live="polite">
          {receipt}
        </p>
      )}
      {error && (
        <p className="operations-error" role="alert">
          {error}
        </p>
      )}
    </form>
  );
}
