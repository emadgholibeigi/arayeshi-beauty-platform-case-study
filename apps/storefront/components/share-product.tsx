"use client";

import { useState } from "react";

export function ShareProduct({ title }: { title: string }) {
  const [message, setMessage] = useState("");
  async function share() {
    if (navigator.share) {
      await navigator.share({ title, url: window.location.href });
      return;
    }
    await navigator.clipboard.writeText(window.location.href);
    setMessage("لینک کپی شد");
  }
  return (
    <span className="share-control">
      <button type="button" onClick={share}>
        اشتراک‌گذاری
      </button>
      <small aria-live="polite">{message}</small>
    </span>
  );
}
