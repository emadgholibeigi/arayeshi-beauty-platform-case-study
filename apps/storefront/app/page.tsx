import Link from "next/link";

export const dynamic = "force-dynamic";

type Health = { status: string; service?: string; check?: string };

async function getHealth(): Promise<Health | null> {
  const baseUrl = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";
  try {
    const response = await fetch(`${baseUrl}/health/live/`, {
      cache: "no-store",
    });
    return response.ok ? ((await response.json()) as Health) : null;
  } catch {
    return null;
  }
}

export default async function Home() {
  const health = await getHealth();
  return (
    <main>
      <nav className="nav" aria-label="ناوبری اصلی">
        <span className="brand">آرایشی</span>
        <a className="phase" href="/auth/login">
          ورود / حساب من
        </a>
      </nav>
      <section className="hero">
        <div className="eyebrow">BEAUTY, WITH PROOF</div>
        <h1>زیبایی را دقیق‌تر انتخاب کن.</h1>
        <p>
          کاتالوگ منبع‌دار، پیشنهاد فروشندگان تأییدشده و راهنمای هوشمند؛ در یک
          تجربه آرام و شفاف.
        </p>
        <div className="actions">
          <Link className="primary-action" href="/catalog">
            کشف کاتالوگ منبع‌دار
          </Link>
          <Link href="/brands">مشاهده برندها</Link>
          <Link href="/assistant">راهنمای هوشمند</Link>
          <Link href="/requests">درخواست کالا</Link>
        </div>
      </section>
      <section className="signal-grid" aria-label="ستون‌های تجربه">
        <article>
          <span>01</span>
          <h2>Truth Layer</h2>
          <p>هر ادعا با منبع، بازار و تاریخ راستی‌آزمایی.</p>
        </article>
        <article>
          <span>02</span>
          <h2>Shade Lab</h2>
          <p>واریانت دقیق، سواچ و امتحان مجازی کنترل‌شده.</p>
        </article>
        <article>
          <span>03</span>
          <h2>Offer Confidence</h2>
          <p>قیمت نهایی، موجودی تازه و فروشنده قابل پیگیری.</p>
        </article>
      </section>
      <footer>
        <span
          className={health ? "health health--ok" : "health"}
          aria-live="polite"
        >
          <i /> API {health ? "متصل" : "در انتظار اجرا"}
        </span>
        <span>Android · iOS · Windows · Web</span>
        <Link href="/open-data">منابع داده و مجوزها</Link>
      </footer>
    </main>
  );
}
