import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type Operations = {
  dashboard: {
    active_carts: number;
    live_checkouts: number;
    expired_reservations: number;
    payments: Record<string, number>;
    orders: number;
    seller_orders: number;
    webhook_failures: number;
    reconciliation_variances: number;
  };
  payments: Array<{
    id: string;
    reference: string;
    status: string;
    amount_minor: number;
    currency: string;
    failure_code: string;
    order_number: string | null;
  }>;
  promotions: Array<{
    id: string;
    code: string;
    name: string;
    scope: string;
    funding: string;
    status: string;
    budget_minor: number | null;
    consumed_budget_minor: number;
  }>;
  shipping_rates: Array<{
    id: string;
    service: string;
    zone: string;
    currency: string;
    base_minor: number;
    per_item_minor: number;
    active: boolean;
  }>;
  webhook_inbox: Array<{
    external_event_id: string;
    provider: string;
    signature_status: string;
    status: string;
    error_code: string;
  }>;
  privacy_notice: string;
};

function money(value: number, currency = "IRR") {
  return new Intl.NumberFormat("fa-IR", {
    style: "currency",
    currency,
    maximumFractionDigits: 0,
  }).format(value);
}

export default async function CommerceOperationsPage() {
  const operations = await getConsoleApi<Operations>(
    "/commerce/console/operations/",
  );
  if (!operations)
    return (
      <section className="catalog-console-empty">
        <h1>داشبورد سراسری تجارت برای این نقش قابل نمایش نیست.</h1>
        <p>
          مدیر می‌تواند همه جریان‌ها را ببیند؛ فروشنده سفارش‌های scoped خود را
          می‌بیند.
        </p>
        <Link className="badge" href="/workspace/commerce/orders">
          ورود به سفارش‌های فروشنده
        </Link>
      </section>
    );
  const dashboard = operations.dashboard;
  const cards = [
    ["سبد فعال", dashboard.active_carts],
    ["checkout زنده", dashboard.live_checkouts],
    ["سفارش والد", dashboard.orders],
    ["زیرسفارش فروشنده", dashboard.seller_orders],
    ["وب‌هوک خطادار", dashboard.webhook_failures],
    ["مغایرت تطبیق", dashboard.reconciliation_variances],
  ];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">COMMERCE CONTROL TOWER · PHASE 5</span>
          <h1>خرید، پرداخت و سفارش</h1>
          <p>هر مبلغ از component tree تا سفارش و وب‌هوک قابل پیگیری است.</p>
        </div>
        <Link className="badge good" href="/workspace/commerce/orders">
          سفارش‌ها
        </Link>
      </header>
      <section className="catalog-kpi-grid">
        {cards.map(([label, value]) => (
          <article key={String(label)}>
            <span>{label}</span>
            <strong>{Number(value).toLocaleString("fa-IR")}</strong>
          </article>
        ))}
      </section>
      <section className="commerce-console-grid">
        <article>
          <div className="queue-heading">
            <div>
              <span>PAYMENT INTENTS</span>
              <h2>پرداخت‌های اخیر</h2>
            </div>
            <b>{operations.payments.length}</b>
          </div>
          <div className="compact-list">
            {operations.payments.slice(0, 8).map((payment) => (
              <div key={payment.id}>
                <code>{payment.reference}</code>
                <span>
                  {payment.status}
                  {payment.failure_code ? ` · ${payment.failure_code}` : ""}
                </span>
                <strong>{money(payment.amount_minor, payment.currency)}</strong>
              </div>
            ))}
          </div>
        </article>
        <article>
          <div className="queue-heading">
            <div>
              <span>PROMOTION BUDGET</span>
              <h2>کمپین و funding</h2>
            </div>
            <b>{operations.promotions.length}</b>
          </div>
          <div className="compact-list">
            {operations.promotions.map((promotion) => (
              <div key={promotion.id}>
                <code>{promotion.code}</code>
                <span>
                  {promotion.scope} · {promotion.funding} · {promotion.status}
                </span>
                <strong>
                  {money(promotion.consumed_budget_minor)} /{" "}
                  {promotion.budget_minor ? money(promotion.budget_minor) : "∞"}
                </strong>
              </div>
            ))}
          </div>
        </article>
        <article>
          <div className="queue-heading">
            <div>
              <span>SHIPPING MATRIX</span>
              <h2>نرخ و محدوده</h2>
            </div>
            <b>{operations.shipping_rates.length}</b>
          </div>
          <div className="compact-list">
            {operations.shipping_rates.map((rate) => (
              <div key={rate.id}>
                <strong>{rate.service}</strong>
                <span>{rate.zone}</span>
                <b>{money(rate.base_minor, rate.currency)}</b>
              </div>
            ))}
          </div>
        </article>
        <article>
          <div className="queue-heading">
            <div>
              <span>WEBHOOK INBOX</span>
              <h2>امنیت callback</h2>
            </div>
            <b>{operations.webhook_inbox.length}</b>
          </div>
          <div className="compact-list">
            {operations.webhook_inbox.slice(0, 8).map((event) => (
              <div key={`${event.provider}-${event.external_event_id}`}>
                <code>{event.external_event_id}</code>
                <span>{event.signature_status}</span>
                <b>{event.status}</b>
              </div>
            ))}
          </div>
        </article>
      </section>
      <section className="phase-boundary">
        <strong>حداقل‌سازی داده</strong>
        <p>{operations.privacy_notice}</p>
      </section>
    </>
  );
}
