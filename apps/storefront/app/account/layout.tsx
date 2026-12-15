import Link from "next/link";
import { redirect } from "next/navigation";
import type { ReactNode } from "react";

import { getMe } from "../../lib/server-api";

export default async function AccountLayout({
  children,
}: {
  children: ReactNode;
}) {
  const me = await getMe();
  if (!me) redirect("/auth/login");
  return (
    <main className="account-shell">
      <aside>
        <Link className="brand" href="/">
          آرایشی
        </Link>
        <div className="account-person">
          <span>{me.profile?.display_name?.slice(0, 1) || "آ"}</span>
          <div>
            <strong>{me.profile?.display_name || "کاربر آرایشی"}</strong>
            <small>{me.identities[0]?.masked_value}</small>
          </div>
        </div>
        <nav aria-label="حساب کاربری">
          <Link href="/account">نمای کلی</Link>
          <Link href="/account/profile">پروفایل و ترجیحات</Link>
          <Link href="/account/addresses">نشانی‌ها</Link>
          <Link href="/account/wishlists">علاقه‌مندی‌ها</Link>
          <Link href="/account/saved-searches">جست‌وجوهای ذخیره‌شده</Link>
          <Link href="/account/comparisons">مقایسه‌های من</Link>
          <Link href="/account/security">امنیت و نشست‌ها</Link>
          <Link href="/account/privacy">رضایت و حریم خصوصی</Link>
          <Link href="/account/seller">درخواست فروشندگی</Link>
        </nav>
      </aside>
      <section className="account-content">{children}</section>
    </main>
  );
}
