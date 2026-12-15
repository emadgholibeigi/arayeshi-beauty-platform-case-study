"use client";

import Link from "next/link";
import { useParams } from "next/navigation";
import { useEffect, useState } from "react";

import { CatalogNav } from "../../../components/catalog-nav";
import {
  commerceRequest,
  formatCommerceMoney,
} from "../../../lib/commerce-client";

type Order = {
  public_number: string;
  status: string;
  currency: string;
  placed_at: string;
  totals: { total_minor: number };
  invoice: { number: string; status: string; content_hash: string };
  seller_orders: Array<{
    public_number: string;
    seller: { name: string };
    status: string;
    totals: { total_minor: number };
    lines: Array<{
      id: string;
      quantity: number;
      product: { product_name: string; sku_name: string };
    }>;
    timeline: Array<{ to: string; reason: string; occurred_at: string }>;
  }>;
  timeline: Array<{ to: string; reason: string; occurred_at: string }>;
};

export default function OrderPage() {
  const params = useParams<{ public_number: string }>();
  const [order, setOrder] = useState<Order | null>(null);
  const [error, setError] = useState("");
  useEffect(() => {
    void commerceRequest<Order>(`/commerce/orders/${params.public_number}/`)
      .then(setOrder)
      .catch((reason: unknown) =>
        setError(reason instanceof Error ? reason.message : "سفارش یافت نشد."),
      );
  }, [params.public_number]);
  return (
    <main className="catalog-page commerce-page">
      <CatalogNav />
      {error && (
        <section className="commerce-empty">
          <h1>دسترسی به سفارش ممکن نیست.</h1>
          <p>{error}</p>
        </section>
      )}
      {order && (
        <>
          <header className="commerce-hero order-hero">
            <div>
              <span className="eyebrow">ORDER CONFIRMED</span>
              <h1>{order.public_number}</h1>
              <p>{new Date(order.placed_at).toLocaleString("fa-IR")}</p>
            </div>
            <strong>
              {formatCommerceMoney(order.totals.total_minor, order.currency)}
            </strong>
          </header>
          <section className="order-proof">
            <span>فاکتور {order.invoice.number}</span>
            <code>{order.invoice.content_hash.slice(0, 20)}…</code>
            <b>{order.status}</b>
          </section>
          <section className="seller-order-grid">
            {order.seller_orders.map((sellerOrder) => (
              <article key={sellerOrder.public_number}>
                <span>{sellerOrder.public_number}</span>
                <h2>{sellerOrder.seller.name}</h2>
                <b>{sellerOrder.status}</b>
                {sellerOrder.lines.map((line) => (
                  <p key={line.id}>
                    {line.quantity} × {line.product.product_name} ·{" "}
                    {line.product.sku_name}
                  </p>
                ))}
                <ol className="order-timeline">
                  {sellerOrder.timeline.map((item) => (
                    <li key={item.occurred_at}>
                      <i />
                      <div>
                        <strong>{item.to}</strong>
                        <small>{item.reason}</small>
                      </div>
                    </li>
                  ))}
                </ol>
                <strong>
                  {formatCommerceMoney(
                    sellerOrder.totals.total_minor,
                    order.currency,
                  )}
                </strong>
              </article>
            ))}
          </section>
          <Link href="/catalog">بازگشت به کاتالوگ</Link>
        </>
      )}
    </main>
  );
}
