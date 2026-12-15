import Link from "next/link";
import { redirect } from "next/navigation";
import type { ReactNode } from "react";

import { getConsoleMe } from "../../lib/server-api";

const customerRoles = new Set(["customer", "seller_applicant"]);

export default async function WorkspaceLayout({
  children,
}: {
  children: ReactNode;
}) {
  const me = await getConsoleMe();
  if (!me) redirect("/login");
  const roles = me.roles.filter((role) => role.active);
  if (!roles.some((role) => !customerRoles.has(role.code)))
    redirect("/access-denied");
  return (
    <main className="console-shell">
      <aside>
        <Link className="mark" href="/workspace">
          آ
        </Link>
        <nav aria-label="مرکز عملیات">
          <Link className="active" href="/workspace">
            نمای کلی
          </Link>
          <Link href="/workspace/platform">مدیریت فروشگاه و کاربران</Link>
          <Link href="/workspace/catalog">مرکز کاتالوگ</Link>
          <Link href="/workspace/catalog/queue">صف و بازبینی</Link>
          <Link href="/workspace/catalog/taxonomy">Taxonomy و Schema</Link>
          <Link href="/workspace/catalog/sources">منابع و مجوز</Link>
          <Link href="/workspace/catalog/imports">ورود گروهی</Link>
          <Link href="/workspace/catalog/recalls">Recall و ایمنی</Link>
          <Link href="/workspace/discovery">مرکز جست‌وجو</Link>
          <Link href="/workspace/discovery/synonyms">زبان و Synonym</Link>
          <Link href="/workspace/discovery/gaps">Zero-result</Link>
          <Link href="/workspace/discovery/content">محتوا و SEO</Link>
          <Link href="/workspace/discovery/indexes">Index و Relevance</Link>
          <Link href="/workspace/marketplace">مرکز فروشندگان</Link>
          <Link href="/workspace/marketplace/applications">
            KYB و درخواست‌ها
          </Link>
          <Link href="/workspace/marketplace/sellers">
            فروشنده و Capability
          </Link>
          <Link href="/workspace/marketplace/offers">آفر و قیمت</Link>
          <Link href="/workspace/marketplace/inventory">موجودی و Feed</Link>
          <Link href="/workspace/marketplace/catalog">درخواست برند و SKU</Link>
          <Link href="/workspace/marketplace/team">تیم و دسترسی</Link>
          <Link href="/workspace/marketplace/appeals">اعتراض‌ها</Link>
          <Link href="/workspace/marketplace/gaps">قلم ناشناخته</Link>
          <Link href="/workspace/commerce">مرکز تجارت و پرداخت</Link>
          <Link href="/workspace/commerce/orders">سفارش‌های فروشنده</Link>
          <Link href="/workspace/operations">عملیات، مرجوعی و مالی</Link>
          <Link href="/workspace/operations/sourcing">تأمین و درخواست‌ها</Link>
          <Link href="/workspace/operations/support">پشتیبانی و دانش</Link>
          <Link href="/workspace/operations/engagement">
            نظرات و پردازش بصری
          </Link>
          <Link href="/workspace/operations/voc">صدای مشتری و پژوهش</Link>
          <Link href="/workspace/operations/assistant">هوش مصنوعی و ایمنی</Link>
          <Link href="/workspace/operations/intelligence">
            BI، ریسک و پیکربندی
          </Link>
          <Link href="/workspace/operations/release">آمادگی انتشار</Link>
        </nav>
        <div className="operator">
          <strong>{me.profile?.display_name || "کاربر عملیات"}</strong>
          <small>{roles.map((role) => role.code).join(" · ")}</small>
        </div>
      </aside>
      <section className="content">{children}</section>
    </main>
  );
}
