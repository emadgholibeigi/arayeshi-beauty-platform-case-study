import Link from "next/link";

export default function CarePage() {
  return (
    <main className="operations-page">
      <nav className="nav">
        <Link className="brand" href="/">
          آرایشی
        </Link>
        <Link href="/account">حساب من</Link>
      </nav>
      <header className="operations-hero">
        <span className="eyebrow">CONTINUOUS CARE</span>
        <h1>مراقبت قبل و بعد از خرید</h1>
        <p>
          از انتخاب مستند تا مشاوره، یادآوری اختیاری، ثبت تجربه، ایمنی و
          پشتیبانی.
        </p>
      </header>
      <section className="operations-grid">
        <article className="operations-result">
          <h2>انتخاب و مشاوره</h2>
          <p>راهنمای غیرپزشکی منبع‌دار و ارجاع به کارشناس واجد صلاحیت.</p>
          <Link className="primary-action" href="/assistant">
            راهنمای مستند
          </Link>
        </article>
        <article className="operations-result">
          <h2>درخواست و پشتیبانی</h2>
          <p>محصول ناموجود را درخواست کنید یا پرونده سفارش/ایمنی بسازید.</p>
          <Link href="/requests">درخواست کالا</Link>
          <Link href="/support">تیکت پشتیبانی</Link>
        </article>
        <article className="operations-result">
          <h2>مرجوعی و ایمنی</h2>
          <p>timeline مرجوعی، اعتراض بی‌طرفانه و اعلان قابل اثبات recall.</p>
          <Link href="/returns">مرجوعی‌ها</Link>
        </article>
        <article className="operations-result">
          <h2>صدای شما</h2>
          <p>پیشنهاد یا مانع تجربه را مستقیم وارد backlog حاکمیت‌شده کنید.</p>
          <Link href="/feedback">ثبت بازخورد</Link>
        </article>
      </section>
    </main>
  );
}
