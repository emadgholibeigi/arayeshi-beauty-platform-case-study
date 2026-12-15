import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type Dashboard = {
  fulfillment: { awaiting: number; in_transit: number; exceptions: number };
  returns: { open: number; refund_pending: number };
  finance: { unbalanced_journals: number; settlements_pending: number };
  support: { open: number; sla_breached: number };
  sourcing: number;
  ai: { enabled: boolean; active_policy: string | null; flagged: number };
  risk_open: number;
  release_evidence: number;
};

const links = [
  [
    "تأمین و درخواست‌ها",
    "/workspace/operations/sourcing",
    "dedupe، supplier و timeline",
  ],
  [
    "پشتیبانی و دانش",
    "/workspace/operations/support",
    "SLA، کانال‌ها و peer review",
  ],
  [
    "هوش مصنوعی و ایمنی",
    "/workspace/operations/assistant",
    "grounding، eval و kill switch",
  ],
  [
    "BI، ریسک و پیکربندی",
    "/workspace/operations/intelligence",
    "KPI، loyalty و incident",
  ],
  [
    "آمادگی انتشار",
    "/workspace/operations/release",
    "traceability، UAT و drill",
  ],
];

export default async function OperationsPage() {
  const dashboard = await getConsoleApi<Dashboard>(
    "/operations/console/dashboard/",
  );
  const cards = dashboard
    ? [
        ["در انتظار ارسال", dashboard.fulfillment.awaiting],
        ["در مسیر", dashboard.fulfillment.in_transit],
        ["استثنای حمل", dashboard.fulfillment.exceptions],
        ["مرجوعی باز", dashboard.returns.open],
        ["بازپرداخت معلق", dashboard.returns.refund_pending],
        ["دفترکل نامتوازن", dashboard.finance.unbalanced_journals],
        ["تسویه معلق", dashboard.finance.settlements_pending],
        ["SLA نقض‌شده", dashboard.support.sla_breached],
      ]
    : [];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">OPERATIONS CONTROL TOWER · PHASE 6–10</span>
          <h1>کنترل زندهٔ کسب‌وکار</h1>
          <p>از بسته و RMA تا دفترکل، پشتیبانی، ایمنی هوش مصنوعی و انتشار.</p>
        </div>
        <span
          className={`badge ${dashboard?.finance.unbalanced_journals === 0 ? "good" : "warn"}`}
        >
          {dashboard ? "دادهٔ زنده" : "نیازمند نشست مدیر"}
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
      <section className="commerce-console-grid">
        {links.map(([label, href, description]) => (
          <article key={href}>
            <span className="eyebrow">WORKSPACE</span>
            <h2>{label}</h2>
            <p>{description}</p>
            <Link className="badge" href={href}>
              بازکردن میزکار
            </Link>
          </article>
        ))}
      </section>
      <section className="phase-boundary">
        <strong>کنترل مالی</strong>
        <p>
          ثبت‌های مالی immutable و دوطرفه‌اند؛ refund و settlement پرمبلغ به
          تأیید مستقل نیاز دارند.
        </p>
      </section>
    </>
  );
}
