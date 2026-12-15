import Link from "next/link";

export function CatalogNav() {
  return (
    <nav className="catalog-nav" aria-label="ناوبری کاتالوگ">
      <Link className="brand" href="/">
        آرایشی
      </Link>
      <div>
        <Link href="/search">جست‌وجو</Link>
        <Link href="/catalog">دسته‌بندی‌ها</Link>
        <Link href="/brands">برندها</Link>
        <Link href="/compare">مقایسه</Link>
        <Link href="/magazine">راهنما</Link>
        <Link href="/open-data">منابع داده</Link>
        <Link href="/cart">سبد خرید</Link>
        <Link href="/auth/login">حساب من</Link>
      </div>
    </nav>
  );
}
