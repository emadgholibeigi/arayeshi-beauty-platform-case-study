"use client";

import { useState } from "react";

import { commerceRequest, ensureCart } from "../lib/commerce-client";

export function AddToCart({
  offerId,
  disabled,
}: {
  offerId: string;
  disabled: boolean;
}) {
  const [state, setState] = useState<"idle" | "busy" | "done">("idle");
  const [error, setError] = useState("");

  async function add() {
    setState("busy");
    setError("");
    try {
      await ensureCart();
      await commerceRequest("/commerce/cart/lines/", {
        method: "POST",
        body: JSON.stringify({ offer_id: offerId, quantity: 1 }),
      });
      setState("done");
    } catch (reason) {
      setError(
        reason instanceof Error ? reason.message : "افزودن به سبد ناموفق بود.",
      );
      setState("idle");
    }
  }

  return (
    <div className="cart-action">
      <button
        disabled={disabled || state === "busy"}
        onClick={add}
        type="button"
      >
        {state === "busy"
          ? "در حال رزرو انتخاب…"
          : state === "done"
            ? "به سبد اضافه شد"
            : "افزودن این آفر به سبد"}
      </button>
      {state === "done" && <a href="/cart">مشاهده سبد و ادامه خرید</a>}
      {error && <small role="alert">{error}</small>}
    </div>
  );
}
