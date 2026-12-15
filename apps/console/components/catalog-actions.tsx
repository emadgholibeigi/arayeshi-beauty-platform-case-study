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

async function mutate(path: string, method: string, body?: unknown) {
  const response = await fetch(apiBase + path, {
    method,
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
    throw new Error(
      payload?.message || payload?.detail || "عملیات کاتالوگ انجام نشد.",
    );
  }
  return payload;
}

export function RevisionActions({ id, state }: { id: string; state: string }) {
  const router = useRouter();
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  async function run(action: string, body?: unknown) {
    setBusy(true);
    setMessage("");
    try {
      await mutate(
        "/console/catalog/revisions/" + id + "/" + action + "/",
        "POST",
        body,
      );
      setMessage("عملیات با ممیزی ثبت شد.");
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "خطای ناشناخته");
    } finally {
      setBusy(false);
    }
  }
  return (
    <div className="revision-actions">
      {state === "draft" || state === "changes_requested" ? (
        <button disabled={busy} onClick={() => run("submit")}>
          ارسال برای بازبینی
        </button>
      ) : null}
      {state === "in_review" ? (
        <>
          <button
            disabled={busy}
            onClick={() =>
              run("review", { approve: true, note: "بازبینی همکار تأیید شد" })
            }
          >
            تأیید همکار
          </button>
          <button
            className="secondary-button"
            disabled={busy}
            onClick={() =>
              run("review", {
                approve: false,
                note: "برای اصلاح به نویسنده بازگردانده شد",
              })
            }
          >
            درخواست اصلاح
          </button>
        </>
      ) : null}
      {state === "approved" ? (
        <button disabled={busy} onClick={() => run("publish")}>
          انتشار مستقل
        </button>
      ) : null}
      <span aria-live="polite">{message}</span>
    </div>
  );
}

export function JsonCreateForm({
  title,
  endpoint,
  initialValue,
}: {
  title: string;
  endpoint: string;
  initialValue: Record<string, unknown>;
}) {
  const router = useRouter();
  const [value, setValue] = useState(JSON.stringify(initialValue, null, 2));
  const [message, setMessage] = useState("");
  async function submit(event: FormEvent) {
    event.preventDefault();
    try {
      await mutate(endpoint, "POST", JSON.parse(value));
      setMessage("ثبت شد.");
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "JSON نامعتبر است.");
    }
  }
  return (
    <form className="json-form" onSubmit={submit}>
      <h3>{title}</h3>
      <textarea
        dir="ltr"
        value={value}
        onChange={(event) => setValue(event.target.value)}
        spellCheck={false}
      />
      <button type="submit">اعتبارسنجی و ثبت</button>
      <span aria-live="polite">{message}</span>
    </form>
  );
}

export function ImportDryRunForm({
  connectors,
}: {
  connectors: Array<{ id: string; code: string; method: string }>;
}) {
  const router = useRouter();
  const [connector, setConnector] = useState(connectors[0]?.id ?? "");
  const [rows, setRows] = useState(
    JSON.stringify(
      [
        {
          external_id: "supplier-row-001",
          entity_type: "product",
          name: "Candidate name",
          market: "IR",
        },
      ],
      null,
      2,
    ),
  );
  const [message, setMessage] = useState("");
  async function submit(event: FormEvent) {
    event.preventDefault();
    try {
      const payload = await mutate("/console/catalog/imports/", "POST", {
        connector,
        filename: "console-dry-run.json",
        rows: JSON.parse(rows),
      });
      setMessage(
        "Dry-run: " +
          payload.valid_rows +
          " معتبر، " +
          payload.error_rows +
          " خطادار. هنوز master تغییر نکرد.",
      );
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "ورودی نامعتبر است.");
    }
  }
  return (
    <form className="json-form" onSubmit={submit}>
      <h3>Dry-run داده ورودی</h3>
      <label>
        Connector
        <select
          value={connector}
          onChange={(event) => setConnector(event.target.value)}
        >
          {connectors.map((item) => (
            <option value={item.id} key={item.id}>
              {item.code} · {item.method}
            </option>
          ))}
        </select>
      </label>
      <textarea
        dir="ltr"
        value={rows}
        onChange={(event) => setRows(event.target.value)}
        spellCheck={false}
      />
      <button type="submit" disabled={!connector}>
        اجرای Dry-run
      </button>
      <span aria-live="polite">{message}</span>
    </form>
  );
}

export function ApiActionButton({
  endpoint,
  label,
  body,
  tone = "primary",
}: {
  endpoint: string;
  label: string;
  body?: unknown;
  tone?: "primary" | "secondary";
}) {
  const router = useRouter();
  const [message, setMessage] = useState("");
  const [busy, setBusy] = useState(false);
  async function run() {
    setBusy(true);
    try {
      await mutate(endpoint, "POST", body);
      setMessage("انجام شد.");
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "عملیات انجام نشد.");
    } finally {
      setBusy(false);
    }
  }
  return (
    <span className="inline-action">
      <button
        type="button"
        className={tone === "secondary" ? "secondary-button" : ""}
        disabled={busy}
        onClick={run}
      >
        {label}
      </button>
      <small aria-live="polite">{message}</small>
    </span>
  );
}
