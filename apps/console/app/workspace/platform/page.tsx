import Link from "next/link";

import { getConsoleApi } from "../../../lib/server-api";

type UserRow = {
  id: string;
  identities: Array<{ masked_value: string; kind: string; verified_at: string | null }>;
  display_name: string;
  status: string;
  active_sessions: number;
  orders: number;
  tickets: number;
  role_assignments: Array<{ role__code: string; scope_type: string; scope_id: string }>;
};

type Provider = {
  code: string;
  display_name: string;
  enabled: boolean;
  sandbox: boolean;
  health: string;
};

const modules = [
  ["کاربران و دسترسی", "هویت ماسک‌شده، نشست، رضایت، نقش و audit"],
  ["فروش و سفارش", "سبد رهاشده، سفارش، مرسوله، مرجوعی و refund"],
  ["مالی و پرداخت", "زرین‌پال، COD، مغایرت، فاکتور، تسویه و اقساط"],
  ["رشد و CRM", "تخفیف، وفاداری، اشتراک، پیشنهادگر و cohort"],
  ["اعتماد و پشتیبانی", "نظر، moderation، تیکت، SLA و پیامک"],
  ["هوش مصنوعی", "provider، RAG، پژوهش رسمی، ارزیابی و صوت محصول"],
] as const;

export default async function PlatformPage() {
  const [users, providers] = await Promise.all([
    getConsoleApi<{ results: UserRow[] }>("/console-api/users/"),
    getConsoleApi<{ results: Provider[] }>("/commerce/console/payment-providers/"),
  ]);
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">STORE MANAGEMENT · ALL CLIENTS</span>
          <h1>مدیریت یکپارچه فروشگاه</h1>
          <p>دید عملیاتی مدیر کل و مدیر فروشگاه؛ هر اقدام حساس با MFA و audit.</p>
        </div>
        <span className={`badge ${users ? "good" : "warn"}`}>
          {users ? "داده زنده" : "نیازمند MFA و مجوز"}
        </span>
      </header>
      <section className="commerce-console-grid">
        {modules.map(([title, detail]) => (
          <article key={title}>
            <span className="eyebrow">OPERATION MODULE</span>
            <h2>{title}</h2>
            <p>{detail}</p>
          </article>
        ))}
      </section>
      <section className="module-table">
        <div className="section-title">
          <div><h2>کاربران اخیر</h2><p>PII در این projection ماسک شده است.</p></div>
          <Link className="badge" href="/workspace">بازبینی دسترسی</Link>
        </div>
        <table>
          <thead><tr><th>کاربر</th><th>وضعیت</th><th>نقش</th><th>سفارش / تیکت</th></tr></thead>
          <tbody>
            {(users?.results ?? []).slice(0, 20).map((user) => (
              <tr key={user.id}>
                <td><strong>{user.display_name || user.identities[0]?.masked_value || user.id}</strong></td>
                <td><span className={`badge ${user.status === "active" ? "good" : "warn"}`}>{user.status}</span></td>
                <td>{user.role_assignments.map((role) => role.role__code).join("، ") || "customer"}</td>
                <td>{user.orders.toLocaleString("fa-IR")} / {user.tickets.toLocaleString("fa-IR")}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
      <section className="module-table">
        <div className="section-title"><div><h2>ارائه‌دهندگان پرداخت</h2><p>کلیدها هرگز نمایش داده نمی‌شوند.</p></div></div>
        <table>
          <thead><tr><th>ارائه‌دهنده</th><th>محیط</th><th>سلامت</th><th>فعال</th></tr></thead>
          <tbody>
            {(providers?.results ?? []).map((provider) => (
              <tr key={provider.code}>
                <td>{provider.display_name}</td><td>{provider.sandbox ? "آزمایشی" : "واقعی"}</td>
                <td>{provider.health}</td><td>{provider.enabled ? "بله" : "خیر"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </>
  );
}
