import Link from "next/link";

import { FeedbackForm } from "../../components/feedback-form";

export default function FeedbackPage() {
  return (
    <main className="operations-page">
      <nav className="nav">
        <Link className="brand" href="/">
          آرایشی
        </Link>
        <Link href="/support">پشتیبانی</Link>
      </nav>
      <header className="operations-hero">
        <span className="eyebrow">VOICE OF CUSTOMER</span>
        <h1>صدای شما وارد تصمیم محصول می‌شود</h1>
        <p>
          پیشنهاد، مشکل، دسترس‌پذیری و نیاز جدید با مالک، شدت، فراوانی و موعد
          بررسی ثبت می‌شود.
        </p>
      </header>
      <section className="operations-grid">
        <FeedbackForm />
        <article className="operations-result">
          <h2>بعد چه می‌شود؟</h2>
          <p>
            سامانه موارد مشابه را ادغام می‌کند، بدون حذف شواهد. تیم محصول تصمیم،
            دلیل و موعد بازبینی را ثبت می‌کند.
          </p>
          <p>
            برای مشکل سفارش یا پرداخت از{" "}
            <Link href="/support">تیکت پشتیبانی</Link> استفاده کنید.
          </p>
        </article>
      </section>
    </main>
  );
}
