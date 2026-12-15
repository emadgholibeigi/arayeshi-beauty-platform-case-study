"use client";

import Link from "next/link";
import { useCallback, useEffect, useMemo, useState } from "react";

import { CatalogNav } from "../../components/catalog-nav";
import {
  type CommerceCart,
  commerceRequest,
  ensureCart,
  formatCommerceMoney,
} from "../../lib/commerce-client";

export default function CartPage() {
  const [cart, setCart] = useState<CommerceCart | null>(null);
  const [message, setMessage] = useState("در حال خواندن سبد امن…");

  const load = useCallback(async () => {
    try {
      setCart(await ensureCart());
      setMessage("");
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "سبد در دسترس نیست.",
      );
    }
  }, []);

  useEffect(() => {
    let active = true;
    void ensureCart()
      .then((result) => {
        if (active) {
          setCart(result);
          setMessage("");
        }
      })
      .catch((reason: unknown) => {
        if (active)
          setMessage(
            reason instanceof Error ? reason.message : "سبد در دسترس نیست.",
          );
      });
    return () => {
      active = false;
    };
  }, []);

  const sellers = useMemo(() => {
    const groups = new Map<string, CommerceCart["lines"]>();
    for (const line of cart?.lines ?? []) {
      const group = groups.get(line.current.seller_name) ?? [];
      group.push(line);
      groups.set(line.current.seller_name, group);
    }
    return [...groups.entries()];
  }, [cart]);

  async function change(lineId: string, quantity: number) {
    try {
      const next = await commerceRequest<CommerceCart>(
        `/commerce/cart/lines/${lineId}/`,
        {
          method: "PATCH",
          body: JSON.stringify({ quantity }),
        },
      );
      setCart(next);
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "تغییر تعداد ناموفق بود.",
      );
    }
  }

  async function remove(lineId: string) {
    try {
      await commerceRequest(`/commerce/cart/lines/${lineId}/`, {
        method: "DELETE",
      });
      await load();
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "حذف قلم ناموفق بود.",
      );
    }
  }

  return (
    <main className="catalog-page commerce-page">
      <CatalogNav />
      <header className="commerce-hero">
        <div>
          <span className="eyebrow">EXACT OFFER CART · PHASE 5</span>
          <h1>سبد خرید شفاف</h1>
          <p>
            هر قلم به همان فروشنده، واریانت و قیمت انتخاب‌شده متصل مانده است.
          </p>
        </div>
        <span className="commerce-count">{cart?.lines.length ?? 0} قلم</span>
      </header>
      {message && (
        <p className="commerce-notice" role="status">
          {message}
        </p>
      )}
      {cart && cart.lines.length === 0 ? (
        <section className="commerce-empty">
          <h2>سبد شما هنوز خالی است.</h2>
          <Link href="/catalog">مشاهده کاتالوگ و آفرهای تأییدشده</Link>
        </section>
      ) : (
        <div className="commerce-layout">
          <section className="seller-cart-groups">
            {sellers.map(([seller, lines]) => (
              <article key={seller}>
                <header>
                  <span>ارسال جداگانه</span>
                  <h2>{seller}</h2>
                </header>
                {lines.map((line) => (
                  <div className="cart-line" key={line.id}>
                    <div>
                      <strong>{line.current.product_name}</strong>
                      <small>
                        {line.current.sku_name} · {line.fulfillment_mode}
                      </small>
                      {line.changes.length > 0 && (
                        <em>نیازمند بازبینی: {line.changes.join(" · ")}</em>
                      )}
                    </div>
                    <div className="quantity-control">
                      <button
                        disabled={line.quantity <= 1}
                        onClick={() => void change(line.id, line.quantity - 1)}
                        type="button"
                      >
                        −
                      </button>
                      <span>{line.quantity.toLocaleString("fa-IR")}</span>
                      <button
                        disabled={line.quantity >= line.current.available}
                        onClick={() => void change(line.id, line.quantity + 1)}
                        type="button"
                      >
                        +
                      </button>
                    </div>
                    <strong>
                      {formatCommerceMoney(
                        line.estimated_total_minor,
                        cart?.currency ?? "IRR",
                      )}
                    </strong>
                    <button
                      className="text-button"
                      onClick={() => void remove(line.id)}
                      type="button"
                    >
                      حذف
                    </button>
                  </div>
                ))}
              </article>
            ))}
          </section>
          {cart && (
            <aside className="cart-summary">
              <span>جمع تخمینی سبد</span>
              <strong>
                {formatCommerceMoney(cart.estimated_total_minor, cart.currency)}
              </strong>
              <p>
                تخفیف، ارسال و مبلغ قطعی پس از رزرو ۱۵ دقیقه‌ای checkout محاسبه
                می‌شود.
              </p>
              <Link className="primary-action" href="/checkout">
                ادامه و انتخاب ارسال
              </Link>
              <small>خرید مهمان فعال است؛ ساخت حساب اجباری نیست.</small>
            </aside>
          )}
        </div>
      )}
    </main>
  );
}
