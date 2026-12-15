"use client";

import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

const compareKey = "arayeshi_compare_v1";
const wishlistKey = "arayeshi_wishlist_v1";

function read(key: string): string[] {
  try {
    return JSON.parse(localStorage.getItem(key) ?? "[]") as string[];
  } catch {
    return [];
  }
}

export function ProductDiscoveryActions({
  slug,
  category,
}: {
  slug: string;
  category: string;
}) {
  const router = useRouter();
  const [compared, setCompared] = useState(false);
  const [saved, setSaved] = useState(false);
  const [message, setMessage] = useState("");

  useEffect(() => {
    const frame = window.requestAnimationFrame(() => {
      setCompared(read(compareKey).includes(slug));
      setSaved(read(wishlistKey).includes(slug));
    });
    return () => window.cancelAnimationFrame(frame);
  }, [slug]);

  function toggleCompare() {
    const current = read(compareKey);
    const currentCategory = localStorage.getItem(`${compareKey}_category`);
    if (
      !current.includes(slug) &&
      current.length &&
      currentCategory !== category
    ) {
      setMessage("مقایسه فقط بین محصولات یک دستهٔ نهایی ممکن است.");
      return;
    }
    const next = current.includes(slug)
      ? current.filter((item) => item !== slug)
      : [...current, slug].slice(-4);
    localStorage.setItem(compareKey, JSON.stringify(next));
    if (next.length) localStorage.setItem(`${compareKey}_category`, category);
    else localStorage.removeItem(`${compareKey}_category`);
    setCompared(next.includes(slug));
    setMessage(
      next.length >= 2
        ? "مقایسه آماده است."
        : "برای مقایسه یک محصول دیگر انتخاب کنید.",
    );
  }

  function toggleSaved() {
    const current = read(wishlistKey);
    const next = current.includes(slug)
      ? current.filter((item) => item !== slug)
      : [...current, slug];
    localStorage.setItem(wishlistKey, JSON.stringify(next));
    setSaved(next.includes(slug));
    setMessage(
      next.includes(slug)
        ? "در این دستگاه ذخیره شد؛ با ورود همگام کنید."
        : "از ذخیره‌ها حذف شد.",
    );
  }

  return (
    <div className="discovery-actions">
      <button type="button" aria-pressed={saved} onClick={toggleSaved}>
        {saved ? "ذخیره شده" : "افزودن به علاقه‌مندی"}
      </button>
      <button type="button" aria-pressed={compared} onClick={toggleCompare}>
        {compared ? "در مقایسه" : "مقایسه"}
      </button>
      {compared && (
        <button
          type="button"
          className="primary-action"
          onClick={() =>
            router.push(`/compare?products=${read(compareKey).join(",")}`)
          }
        >
          دیدن جدول
        </button>
      )}
      <small aria-live="polite">{message}</small>
    </div>
  );
}
