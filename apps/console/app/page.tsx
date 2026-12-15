const workspaces = [
  { title: "فروشنده", detail: "آفر، موجودی، سفارش و مالی", tone: "seller" },
  { title: "کارشناس", detail: "کاتالوگ، پشتیبانی، تأمین و AI", tone: "expert" },
  { title: "مدیر", detail: "مالی، دسترسی، تحلیل و کنترل کل", tone: "admin" },
] as const;

export default function ConsoleHome() {
  return (
    <main>
      <aside>
        <div className="mark">آ</div>
        <nav aria-label="منوی پنل">
          <a className="active" href="#overview">
            نمای کلی
          </a>
          <a href="#workspaces">فضاهای کاری</a>
          <a href="#health">سلامت سامانه</a>
        </nav>
        <small>Release candidate · All operational phases</small>
      </aside>
      <section className="content" id="overview">
        <header>
          <div>
            <span className="eyebrow">CONTROL PLANE</span>
            <h1>مرکز عملیات آرایشی</h1>
          </div>
          <a className="badge" href="/login">
            ورود امن
          </a>
        </header>
        <div className="metric-grid">
          <article>
            <span>محیط</span>
            <strong>Local</strong>
            <small>Config جدا و امن</small>
          </article>
          <article>
            <span>API</span>
            <strong>v1</strong>
            <small>OpenAPI contract-first</small>
          </article>
          <article>
            <span>دسترسی</span>
            <strong>RBAC + ABAC</strong>
            <small>فعال و دامنه‌محور</small>
          </article>
        </div>
        <div className="workspace-grid" id="workspaces">
          {workspaces.map((workspace) => (
            <article
              className={`workspace ${workspace.tone}`}
              key={workspace.title}
            >
              <i />
              <h2>{workspace.title}</h2>
              <p>{workspace.detail}</p>
              <a className="badge" href="/workspace">ورود به میزکار</a>
            </article>
          ))}
        </div>
        <section className="health-card" id="health">
          <div>
            <span className="pulse" />
            <strong>Backend health contract</strong>
          </div>
          <code dir="ltr">GET /api/v1/health/ready/</code>
        </section>
      </section>
    </main>
  );
}
