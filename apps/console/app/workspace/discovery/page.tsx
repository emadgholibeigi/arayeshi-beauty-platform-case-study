import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type Dashboard = {
  synonyms: number;
  active_synonyms: number;
  open_gaps: number;
  overdue_gaps: number;
  saved_searches: number;
  wishlists: number;
  published_content: number;
  latest_index: null | {
    document_count: number;
    backend: string;
    checksum_sha256: string;
    status: string;
  };
  events: Record<string, number>;
};

export default async function DiscoveryDashboardPage() {
  const data = await getConsoleApi<Dashboard>("/console/discovery/dashboard/");
  if (!data)
    return (
      <section className="catalog-console-empty">
        <h1>دسترسی Search Analytics لازم است.</h1>
        <p>نشست MFA و مجوز analytics:read برای این نما الزامی است.</p>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">SEARCH CONTROL ROOM · PHASE 3</span>
          <h1>مرکز جست‌وجو و کشف</h1>
          <p>
            کیفیت زبان، zero-result، محتوا، telemetry رضایت‌محور و سلامت index.
          </p>
        </div>
        <Link className="badge good" href="/workspace/discovery/gaps">
          {data.open_gaps} gap باز
        </Link>
      </header>
      <section className="catalog-kpi-grid">
        <article>
          <span>Synonym فعال</span>
          <strong>{data.active_synonyms.toLocaleString("fa-IR")}</strong>
          <small>از {data.synonyms} قانون ثبت‌شده</small>
        </article>
        <article>
          <span>Gap معوق</span>
          <strong>{data.overdue_gaps.toLocaleString("fa-IR")}</strong>
          <small>هر gap باید owner و SLA داشته باشد</small>
        </article>
        <article>
          <span>محتوای منتشرشده</span>
          <strong>{data.published_content.toLocaleString("fa-IR")}</strong>
          <small>نسخه‌دار و سه‌مرحله‌ای</small>
        </article>
        <article>
          <span>Index</span>
          <strong>{data.latest_index?.document_count ?? 0}</strong>
          <small>{data.latest_index?.backend ?? "هنوز ساخته نشده"}</small>
        </article>
      </section>
      <section className="operation-links discovery-links">
        <Link href="/workspace/discovery/synonyms">
          <span>01</span>
          <h2>زبان و Synonym</h2>
          <p>alias، typo، transliteration و peer review.</p>
        </Link>
        <Link href="/workspace/discovery/gaps">
          <span>02</span>
          <h2>Zero-result Queue</h2>
          <p>طبقه‌بندی synonym/catalog/sourcing با SLA.</p>
        </Link>
        <Link href="/workspace/discovery/content">
          <span>03</span>
          <h2>Editorial CMS</h2>
          <p>guide، FAQ، glossary و SEO revision.</p>
        </Link>
        <Link href="/workspace/discovery/indexes">
          <span>04</span>
          <h2>Index & Relevance</h2>
          <p>reindex اتمیک، parity، checksum و golden set.</p>
        </Link>
      </section>
      <section className="coverage-board">
        <div className="section-title">
          <div>
            <h2>رویدادهای رضایت‌محور</h2>
            <p>
              فقط داده pseudonymous و redacted؛ نبود event به معنی نبود رضایت
              است.
            </p>
          </div>
        </div>
        <div className="event-strip">
          {Object.entries(data.events).map(([name, count]) => (
            <article key={name}>
              <span>{name}</span>
              <strong>{count.toLocaleString("fa-IR")}</strong>
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
