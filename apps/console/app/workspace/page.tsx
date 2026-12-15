import { getConsoleMe } from "../../lib/server-api";

const modules = [
  ["Identity", "هویت، نشست و MFA", "فعال", "good"],
  ["Access", "RBAC + ABAC دامنه‌محور", "فعال", "good"],
  ["Audit", "رویداد تغییرناپذیر و Correlation ID", "فعال", "good"],
  ["Catalog", "مدیریت دانش و محصول", "فعال", "good"],
  ["Commerce", "سفارش، مالی و فروشنده", "فعال", "good"],
  ["AI", "چندرسانه‌ای، RAG و ارزیابی", "کنترل‌شده", "good"],
] as const;

export default async function WorkspacePage() {
  const me = await getConsoleMe();
  const active = me?.roles.filter((role) => role.active) ?? [];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">CONTROL PLANE · RELEASE CANDIDATE</span>
          <h1>مرکز کنترل یکپارچه فروشگاه</h1>
          <p>کاربر، کاتالوگ، فروشنده، سفارش، مالی، پشتیبانی و AI در یک میزکار.</p>
        </div>
        <span className="badge">MFA {me?.mfa_enabled ? "فعال" : "لازم"}</span>
      </header>
      <div className="metric-grid">
        <article>
          <span>نقش فعال</span>
          <strong>{active.length}</strong>
          <small>ابطال دسترسی بی‌درنگ اعمال می‌شود</small>
        </article>
        <article>
          <span>مدل تصمیم</span>
          <strong>DENY</strong>
          <small>پیش‌فرض امن: عدم دسترسی</small>
        </article>
        <article>
          <span>سطح ردیابی</span>
          <strong>100%</strong>
          <small>ورود، رضایت و تغییر نقش</small>
        </article>
      </div>
      <section className="module-table" id="access">
        <div className="section-title">
          <div>
            <h2>قابلیت‌های عملیاتی</h2>
            <p>پوسته مشترک نقش‌های فروشنده، کارشناس و مدیر</p>
          </div>
          <button>درخواست بازبینی دسترسی</button>
        </div>
        <table>
          <thead>
            <tr>
              <th>ماژول</th>
              <th>دامنه</th>
              <th>وضعیت</th>
            </tr>
          </thead>
          <tbody>
            {modules.map(([name, detail, state, tone]) => (
              <tr key={name}>
                <td dir="ltr">
                  <strong>{name}</strong>
                </td>
                <td>{detail}</td>
                <td>
                  <span className={`badge ${tone}`}>{state}</span>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
      <section className="role-grid" id="security">
        {active.map((role) => (
          <article key={`${role.code}-${role.scope_id}`}>
            <span className="role-icon">◇</span>
            <div>
              <h2>{role.code}</h2>
              <p>
                {role.scope_type}:{role.scope_id}
              </p>
            </div>
            <span className="badge good">فعال</span>
          </article>
        ))}
      </section>
      <section className="audit-strip" id="audit">
        <span className="pulse" />
        <div>
          <strong>خط ممیزی روشن است</strong>
          <p>اطلاعات حساس پیش از ثبت redacted و رخدادها تغییرناپذیر هستند.</p>
        </div>
        <code dir="ltr">GET /api/v1/console-api/audit/</code>
      </section>
    </>
  );
}
