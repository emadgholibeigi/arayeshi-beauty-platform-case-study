"use client";

import { useCallback, useEffect, useState } from "react";
import { api } from "../../../lib/api";

type Document = {
  id: number;
  purpose: string;
  title: string;
  version: string;
  required: boolean;
  granted: boolean;
};

export default function PrivacyPage() {
  const [documents, setDocuments] = useState<Document[]>([]);
  const [message, setMessage] = useState("");
  const load = useCallback(
    () => api<Document[]>("/me/consent-documents/").then(setDocuments),
    [],
  );
  useEffect(() => {
    void load();
  }, [load]);
  async function toggle(item: Document) {
    const path = item.granted
      ? "/me/consents/withdraw/"
      : "/me/consents/grant/";
    await api(path, {
      method: "POST",
      headers: item.granted ? {} : { "Idempotency-Key": crypto.randomUUID() },
      body: JSON.stringify({ document_id: item.id }),
    });
    await load();
  }
  async function exportData() {
    const result = await api<{ data: unknown }>("/privacy/export/", {
      method: "POST",
    });
    const blob = new Blob([JSON.stringify(result.data, null, 2)], {
      type: "application/json",
    });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(blob);
    link.download = "arayeshi-data-export.json";
    link.click();
    URL.revokeObjectURL(link.href);
    setMessage("نسخه داده‌ها آماده شد.");
  }
  async function requestDelete() {
    const result = await api<{ execute_after: string }>("/privacy/delete/", {
      method: "POST",
    });
    setMessage(
      `درخواست حذف ثبت شد. مهلت بازگشت: ${new Date(result.execute_after).toLocaleString("fa-IR")}`,
    );
  }
  return (
    <>
      <header className="page-header">
        <div>
          <span className="eyebrow">PRIVACY CENTER</span>
          <h1>رضایت و حریم خصوصی</h1>
        </div>
      </header>
      <div className="consent-list">
        {documents.map((item) => (
          <article key={item.id}>
            <div>
              <strong>{item.title}</strong>
              <small>
                نسخه {item.version} · {item.required ? "الزام خدمت" : "اختیاری"}
              </small>
            </div>
            <button
              disabled={item.required && item.granted}
              className={item.granted ? "secondary-button" : ""}
              onClick={() => toggle(item)}
            >
              {item.granted ? "پس‌گرفتن رضایت" : "اعطای رضایت"}
            </button>
          </article>
        ))}
      </div>
      <section className="danger-zone">
        <h2>حقوق داده</h2>
        <p>
          نسخه قابل‌حمل داده‌ها را دریافت کنید یا حذف حساب را با دوره بازگشت
          درخواست دهید.
        </p>
        <div>
          <button className="secondary-button" onClick={exportData}>
            دریافت خروجی داده
          </button>
          <button className="danger-button" onClick={requestDelete}>
            درخواست حذف حساب
          </button>
        </div>
        <p role="status">{message}</p>
      </section>
    </>
  );
}
