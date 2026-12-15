"use client";

import Link from "next/link";
import { FormEvent, useState } from "react";

import { API_BASE } from "../lib/api";

type VisualMatch = {
  confidence: number;
  product_slug: string;
  product: string;
  brand: string;
};

type VisualResponse = {
  persisted_input: boolean;
  notice: string;
  matches: VisualMatch[];
};

export function VisualIdentify() {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<VisualResponse | null>(null);
  const [status, setStatus] = useState("");

  async function submit(event: FormEvent) {
    event.preventDefault();
    if (!file) return;
    setStatus("در حال تحلیل ویژگی تصویر…");
    setResult(null);
    const body = new FormData();
    body.set("image", file);
    try {
      const response = await fetch(`${API_BASE}/discovery/identify/image/`, {
        method: "POST",
        body,
      });
      if (!response.ok) throw new Error("invalid_image");
      const payload = (await response.json()) as VisualResponse;
      setResult(payload);
      setStatus(
        payload.matches.length
          ? "گزینه‌های احتمالی پیدا شد."
          : "تطابقی پیدا نشد.",
      );
    } catch {
      setStatus("تصویر معتبر JPEG، PNG یا WebP تا ۵ مگابایت انتخاب کنید.");
    }
  }

  return (
    <details className="visual-identify">
      <summary>جست‌وجو با تصویر بسته‌بندی</summary>
      <form onSubmit={submit}>
        <p>
          تصویر برای استخراج شباهت رنگ پردازش و ذخیره نمی‌شود؛ این نتیجه اثبات
          اصالت نیست.
        </p>
        <input
          type="file"
          accept="image/jpeg,image/png,image/webp"
          onChange={(event) => setFile(event.target.files?.[0] ?? null)}
          aria-label="تصویر بسته‌بندی"
        />
        <button type="submit" disabled={!file}>
          یافتن گزینه‌های احتمالی
        </button>
      </form>
      <p aria-live="polite">{status}</p>
      {result?.matches.map((match) => (
        <Link href={`/products/${match.product_slug}`} key={match.product_slug}>
          {match.brand} · {match.product} · شباهت تقریبی{" "}
          {Math.round(match.confidence * 100)}٪
        </Link>
      ))}
    </details>
  );
}
