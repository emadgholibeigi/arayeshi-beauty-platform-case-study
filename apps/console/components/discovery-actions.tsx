"use client";

import { useRouter } from "next/navigation";
import { useState, type FormEvent } from "react";

const apiBase =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

function csrfToken() {
  const item = document.cookie
    .split("; ")
    .find((cookie) => cookie.startsWith("csrftoken="));
  return item?.split("=")[1] ?? "";
}

async function mutate(path: string, body?: unknown) {
  const response = await fetch(apiBase + path, {
    method: "POST",
    credentials: "include",
    headers: {
      Accept: "application/json",
      "Content-Type": "application/json",
      "X-CSRFToken": csrfToken(),
    },
    body: body === undefined ? undefined : JSON.stringify(body),
  });
  const payload = response.status === 204 ? null : await response.json();
  if (!response.ok) {
    throw new Error(payload?.message || payload?.detail || "عملیات انجام نشد.");
  }
  return payload;
}

export function DiscoveryAction({
  endpoint,
  label,
  body,
}: {
  endpoint: string;
  label: string;
  body?: unknown;
}) {
  const router = useRouter();
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  return (
    <span className="inline-action">
      <button
        disabled={busy}
        onClick={async () => {
          setBusy(true);
          setMessage("");
          try {
            await mutate(endpoint, body);
            setMessage("ثبت و ممیزی شد.");
            router.refresh();
          } catch (error) {
            setMessage(error instanceof Error ? error.message : "خطا");
          } finally {
            setBusy(false);
          }
        }}
      >
        {busy ? "در حال اجرا…" : label}
      </button>
      <small aria-live="polite">{message}</small>
    </span>
  );
}

export function SynonymForm() {
  const router = useRouter();
  const [message, setMessage] = useState("");
  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    try {
      await mutate("/console/discovery/synonyms/", {
        locale: "fa-IR",
        canonical: form.get("canonical"),
        terms: String(form.get("terms"))
          .split(",")
          .map((item) => item.trim())
          .filter(Boolean),
        kind: form.get("kind"),
        source_label: form.get("source_label"),
        source_url: "",
      });
      setMessage(
        "قانون به‌صورت draft ثبت شد؛ فعال‌سازی باید توسط همکار مستقل انجام شود.",
      );
      event.currentTarget.reset();
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "خطا");
    }
  }
  return (
    <form className="governance-form" onSubmit={submit}>
      <h2>قانون زبانی جدید</h2>
      <label>
        عبارت canonical
        <input name="canonical" required />
      </label>
      <label>
        معادل‌ها با کاما
        <input name="terms" required />
      </label>
      <label>
        نوع
        <select name="kind">
          <option value="equivalent">مترادف</option>
          <option value="typo">غلط املایی</option>
          <option value="transliteration">Transliteration</option>
          <option value="local_name">نام محلی</option>
        </select>
      </label>
      <label>
        منبع/دلیل
        <input name="source_label" required />
      </label>
      <button type="submit">ثبت draft</button>
      <p aria-live="polite">{message}</p>
    </form>
  );
}

export function ContentRevisionActions({
  id,
  state,
}: {
  id: string;
  state: string;
}) {
  if (state === "draft" || state === "changes_requested") {
    return (
      <DiscoveryAction
        endpoint={`/console/discovery/content/revisions/${id}/submit/`}
        label="ارسال برای بازبینی"
      />
    );
  }
  if (state === "in_review") {
    return (
      <DiscoveryAction
        endpoint={`/console/discovery/content/revisions/${id}/review/`}
        label="تأیید همکار"
        body={{ approve: true, note: "منبع، SEO و لحن بازبینی شد" }}
      />
    );
  }
  if (state === "approved") {
    return (
      <DiscoveryAction
        endpoint={`/console/discovery/content/revisions/${id}/publish/`}
        label="انتشار مستقل"
      />
    );
  }
  return null;
}
