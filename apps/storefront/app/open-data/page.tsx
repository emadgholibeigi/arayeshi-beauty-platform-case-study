import type { Metadata } from "next";
import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";

export const metadata: Metadata = {
  title: "منابع داده و مجوزها | آرایشی",
  description: "روش جمع‌آوری، کیفیت، انتساب و مجوز داده‌های باز کاتالوگ آرایشی.",
};

export default function OpenDataPage() {
  return (
    <main className="catalog-page article-page">
      <CatalogNav />
      <header className="catalog-hero">
        <span>PROVENANCE &amp; OPEN DATA</span>
        <h1>هر داده باید شناسنامه داشته باشد.</h1>
        <p>
          این صفحه مشخص می‌کند داده از کجا آمده، تحت چه مجوزی استفاده شده و
          کدام بخش هنوز نیازمند بررسی رسمی برند یا بسته‌بندی است.
        </p>
      </header>
      <article className="detail-section">
        <h2>Open Beauty Facts</h2>
        <p>
          بخشی از کاتالوگ با API عمومی Open Beauty Facts و با حفظ شناسه، URL
          رکورد، زمان مشاهده، snapshot و SHA-256 گردآوری شده است. این داده‌ها
          مشارکتی‌اند و جایگزین اطلاعات روی بسته‌بندی یا اعلام رسمی برند نیستند.
        </p>
        <ul>
          <li>
            داده‌های پایگاه تحت مجوز{" "}
            <a href="https://opendatacommons.org/licenses/odbl/1-0/">
              ODbL 1.0
            </a>{" "}
            و با انتساب به Open Beauty Facts contributors استفاده می‌شوند.
          </li>
          <li>
            تصاویر منبع با مجوز{" "}
            <a href="https://creativecommons.org/licenses/by-sa/3.0/">
              CC BY-SA 3.0
            </a>{" "}
            نمایش داده می‌شوند و انتساب کنار تصویر حفظ می‌شود.
          </li>
          <li>
            قیمت، موجودی، کشور سازنده، روش مصرف و هشدارهایی که منبع نگفته باشد
            ساخته یا حدس زده نمی‌شوند.
          </li>
          <li>
            هر به‌روزرسانی، revision جدید می‌سازد؛ نسخه قبلی و مدرک برداشت حذف
            نمی‌شود.
          </li>
        </ul>
        <p>
          <a href="https://world.openbeautyfacts.org/">مشاهده منبع اصلی</a>
          {" · "}
          <a href="https://world.openfoodfacts.org/terms-of-use">
            شرایط استفاده
          </a>
        </p>
        <Link href="/catalog">بازگشت به کاتالوگ</Link>
      </article>
    </main>
  );
}
