import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type SellerDashboard = {
  seller: { id: string; display_name: string; status: string };
  offers: number;
  active_offers: number;
  pending_offers: number;
  stock_items: number;
  low_stock: number;
  stale_stock: number;
  document_expiry: number;
  open_catalog_gaps: number;
  financial_metrics: null;
  financial_notice: string;
};

type ExpertDashboard = {
  applications: Record<string, number>;
  sellers: Record<string, number>;
  offers_pending: number;
  prices_pending: number;
  documents_expiring_30d: number;
  stale_inventory: number;
  catalog_gaps_overdue: number;
};

export default async function MarketplaceDashboardPage() {
  const [seller, expert] = await Promise.all([
    getConsoleApi<SellerDashboard>("/seller/dashboard/"),
    getConsoleApi<ExpertDashboard>("/console/marketplace/dashboard/"),
  ]);
  if (!seller && !expert)
    return (
      <section className="catalog-console-empty">
        <h1>فضای فروشنده برای این نقش فعال نیست.</h1>
        <p>عضویت seller یا مجوز seller:verify و نشست MFA لازم است.</p>
      </section>
    );
  const cards = seller
    ? [
        ["آفر فعال", seller.active_offers],
        ["در انتظار بررسی", seller.pending_offers],
        ["قلم موجودی", seller.stock_items],
        ["موجودی کم", seller.low_stock],
        ["موجودی stale", seller.stale_stock],
        ["سند نزدیک انقضا", seller.document_expiry],
      ]
    : [
        ["درخواست ثبت‌شده", expert?.applications.submitted ?? 0],
        ["آفر در انتظار", expert?.offers_pending ?? 0],
        ["قیمت در انتظار", expert?.prices_pending ?? 0],
        ["سند نزدیک انقضا", expert?.documents_expiring_30d ?? 0],
        ["موجودی stale", expert?.stale_inventory ?? 0],
        ["Gap معوق", expert?.catalog_gaps_overdue ?? 0],
      ];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">TRUSTED SUPPLY CONTROL · PHASE 4</span>
          <h1>
            {seller ? seller.seller.display_name : "مرکز عملیات فروشندگان"}
          </h1>
          <p>KYB، capability، آفر، قیمت، انبار و دفترکل در یک سطح کنترل.</p>
        </div>
        <span className="badge good">
          {seller?.seller.status ?? "expert queue"}
        </span>
      </header>
      <section className="catalog-kpi-grid">
        {cards.map(([label, value]) => (
          <article key={String(label)}>
            <span>{label}</span>
            <strong>{Number(value).toLocaleString("fa-IR")}</strong>
          </article>
        ))}
      </section>
      <section className="operation-links marketplace-links">
        <Link href="/workspace/marketplace/applications">
          <span>01</span>
          <h2>KYB و قرارداد</h2>
          <p>سند پاک، تصمیم مستقل و بازاعتبارسنجی.</p>
        </Link>
        <Link href="/workspace/marketplace/sellers">
          <span>02</span>
          <h2>Capability</h2>
          <p>دسترسی دقیق برند، دسته یا SKU و evidence اصالت.</p>
        </Link>
        <Link href="/workspace/marketplace/offers">
          <span>03</span>
          <h2>Offer & Price</h2>
          <p>guardrail، peer review، freshness و فعال‌سازی.</p>
        </Link>
        <Link href="/workspace/marketplace/inventory">
          <span>04</span>
          <h2>Inventory Ledger</h2>
          <p>موجودی قابل دسترس، journal و سلامت feed.</p>
        </Link>
        <Link href="/workspace/marketplace/catalog">
          <span>05</span>
          <h2>درخواست کاتالوگ</h2>
          <p>درخواست برند یا SKU بدون تغییر مستقیم master.</p>
        </Link>
        <Link href="/workspace/marketplace/team">
          <span>06</span>
          <h2>تیم و دامنه</h2>
          <p>نقش حداقلی و محدودسازی در سطح انبار.</p>
        </Link>
      </section>
      {seller && (
        <section className="phase-boundary">
          <strong>مرز فاز مالی</strong>
          <p>{seller.financial_notice}</p>
        </section>
      )}
    </>
  );
}
