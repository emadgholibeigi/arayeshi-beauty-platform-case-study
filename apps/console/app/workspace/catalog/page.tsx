import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type Dashboard = {
  coverage: {
    brands: Record<string, number>;
    products_published: number;
    skus_published: number;
    candidates: number;
  };
  quality: {
    open_issues: number;
    conflicts: number;
    stale_products: number;
    mean_completeness: number;
  };
  queues: Record<string, number>;
  sources: { active: number; legal_review: number; raw_snapshots: number };
  imports: {
    total: number;
    applied: number;
    failed: number;
    connectors: Array<{
      id: string;
      code: string;
      method: string;
      parser_version: string;
    }>;
  };
};

const levels = [
  ["D0", "کشف‌شده"],
  ["D1", "هویت تأیید"],
  ["D2", "شمارش‌شده"],
  ["D3", "قابل انتشار"],
  ["D4", "آماده تجارت"],
  ["D5", "پایش پیوسته"],
] as const;

export default async function CatalogDashboardPage() {
  const data = await getConsoleApi<Dashboard>("/console/catalog/dashboard/");
  if (!data) {
    return (
      <section className="catalog-console-empty">
        <h1>دسترسی کاتالوگ در این نشست آماده نیست.</h1>
        <p>نقش catalog و نشست MFA‌شده برای مشاهده مرکز عملیات لازم است.</p>
      </section>
    );
  }
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">GLOBAL TRUTH OPERATIONS · PHASE 2</span>
          <h1>مرکز عملیات کاتالوگ</h1>
          <p>Coverage واقعی، کیفیت، freshness، تعارض و صف تصمیم در یک نما.</p>
        </div>
        <Link className="badge good" href="/workspace/catalog/queue">
          {Object.values(data.queues).reduce((sum, value) => sum + value, 0)}{" "}
          کار
        </Link>
      </header>
      <section className="catalog-kpi-grid">
        <article>
          <span>Candidate تحت حاکمیت</span>
          <strong>{data.coverage.candidates.toLocaleString("fa-IR")}</strong>
          <small>هیچ candidate خودکار منتشر نمی‌شود</small>
        </article>
        <article>
          <span>محصول منتشرشده</span>
          <strong>
            {data.coverage.products_published.toLocaleString("fa-IR")}
          </strong>
          <small>دارای revision و evidence معتبر</small>
        </article>
        <article>
          <span>Snapshot خام</span>
          <strong>{data.sources.raw_snapshots.toLocaleString("fa-IR")}</strong>
          <small>immutable و hash‌شده</small>
        </article>
        <article>
          <span>مسئله کیفیت باز</span>
          <strong>{data.quality.open_issues.toLocaleString("fa-IR")}</strong>
          <small>{data.quality.stale_products} رکورد stale</small>
        </article>
      </section>
      <section className="coverage-board">
        <div className="section-title">
          <div>
            <h2>نردبان Coverage برند</h2>
            <p>گزارش صادقانه از کشف تا پایش؛ نه یک درصد ساختگی از «کل جهان».</p>
          </div>
        </div>
        <div className="coverage-levels">
          {levels.map(([code, label]) => (
            <article key={code}>
              <span>{code}</span>
              <strong>{data.coverage.brands[code] ?? 0}</strong>
              <small>{label}</small>
            </article>
          ))}
        </div>
      </section>
      <section className="operation-links">
        <Link href="/workspace/catalog/queue">
          <span>01</span>
          <h2>صف، Diff و Peer Review</h2>
          <p>candidate، revision، تعارض و مسئله کیفیت با SLA.</p>
        </Link>
        <Link href="/workspace/catalog/taxonomy">
          <span>02</span>
          <h2>Taxonomy & Schema</h2>
          <p>closure tree و فیلدهای اجباری هر خانواده محصول.</p>
        </Link>
        <Link href="/workspace/catalog/sources">
          <span>03</span>
          <h2>Source & Rights</h2>
          <p>ناشر، مجوز، terms، بازار و موعد بازبینی.</p>
        </Link>
        <Link href="/workspace/catalog/imports">
          <span>04</span>
          <h2>Import Staging</h2>
          <p>CSV/XLSX/API/OCR، validation و dry-run خط‌به‌خط.</p>
        </Link>
      </section>
    </>
  );
}
