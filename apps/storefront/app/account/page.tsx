import { getMe } from "../../lib/server-api";

export default async function AccountPage() {
  const me = await getMe();
  return (
    <>
      <header className="page-header">
        <div>
          <span className="eyebrow">MY BEAUTY SPACE</span>
          <h1>سلام {me?.profile?.display_name || "دوست آرایشی"}</h1>
        </div>
        <span className="status-badge">حساب فعال</span>
      </header>
      <div className="account-grid">
        <article>
          <span>هویت‌های تأییدشده</span>
          <strong>{me?.identities.length ?? 0}</strong>
          <p>ایمیل و موبایل متصل به حساب</p>
        </article>
        <article>
          <span>امنیت دومرحله‌ای</span>
          <strong>{me?.mfa_enabled ? "فعال" : "اختیاری"}</strong>
          <p>برای حساب مشتری اختیاری و برای نقش‌های حساس الزامی است.</p>
        </article>
        <article>
          <span>نقش جاری</span>
          <strong>
            {me?.roles.find((role) => role.active)?.code ?? "customer"}
          </strong>
          <p>دسترسی‌ها در لحظه و بر اساس دامنه ارزیابی می‌شوند.</p>
        </article>
      </div>
      <section className="timeline-card">
        <h2>کنترل کامل دست شماست</h2>
        <ol className="timeline">
          <li>
            <i />
            <div>
              <strong>هویت رمزگذاری‌شده</strong>
              <p>مقدار خام در فهرست‌ها و لاگ‌ها نمایش داده نمی‌شود.</p>
            </div>
          </li>
          <li>
            <i />
            <div>
              <strong>نشست‌های قابل ابطال</strong>
              <p>هر دستگاه را جداگانه مدیریت کنید.</p>
            </div>
          </li>
          <li>
            <i />
            <div>
              <strong>رضایت نسخه‌دار</strong>
              <p>شخصی‌سازی و پروفایل زیبایی فقط با انتخاب شما فعال است.</p>
            </div>
          </li>
        </ol>
      </section>
    </>
  );
}
