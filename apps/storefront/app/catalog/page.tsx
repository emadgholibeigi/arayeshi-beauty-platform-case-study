import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";
import { SearchBox } from "../../components/search-box";
import {
  catalogGet,
  type CatalogCategory,
  type CatalogList,
  type CatalogProduct,
} from "../../lib/catalog";

export const dynamic = "force-dynamic";

export default async function CatalogPage({
  searchParams,
}: {
  searchParams: Promise<{ q?: string }>;
}) {
  const { q = "" } = await searchParams;
  const [categories, products] = await Promise.all([
    catalogGet<CatalogCategory[]>("/catalog/categories/"),
    catalogGet<CatalogList<CatalogProduct>>(
      "/catalog/products/" + (q ? "?q=" + encodeURIComponent(q) : ""),
    ),
  ]);
  const roots = (categories ?? []).filter((item) => item.depth === 1);
  return (
    <main className="catalog-page">
      <CatalogNav />
      <header className="catalog-hero">
        <span>REFERENCE BEAUTY CATALOG</span>
        <h1>محصول را با مدرک بشناس.</h1>
        <p>
          محصول، ترکیبات، ادعاها، بازار و نسخه را جدا از قیمت و موجودی فروشنده
          ببین؛ هر حقیقت منتشرشده باید قابل ردیابی باشد.
        </p>
        <SearchBox initialValue={q} />
      </header>
      <section className="category-ribbon" aria-label="دسته‌ها">
        {roots.map((category) => (
          <Link href={"/categories/" + category.slug} key={category.id}>
            <strong>{category.name_fa}</strong>
            <span>{category.name_en}</span>
          </Link>
        ))}
      </section>
      <section className="catalog-section">
        <div className="catalog-heading">
          <div>
            <span>PUBLISHED TRUTH</span>
            <h2>محصولات منتشرشده</h2>
          </div>
          <Link href="/brands">همه برندها</Link>
        </div>
        {products?.results.length ? (
          <div className="product-grid">
            {products.results.map((product) => (
              <Link
                className="product-card"
                href={"/products/" + product.slug}
                key={product.id}
              >
                <div
                  className="product-visual"
                  style={{
                    backgroundColor:
                      product.media[0]?.dominant_color || "#eee4e9",
                    backgroundImage: product.media[0]
                      ? "url(" + product.media[0].url + ")"
                      : undefined,
                  }}
                  role="img"
                  aria-label={product.media[0]?.alt || product.name}
                />
                <span>{product.brand.name_fa || product.brand.name}</span>
                <h3>{product.name}</h3>
                <small>
                  نسخه {product.revision} · {product.coverage_level}
                </small>
              </Link>
            ))}
          </div>
        ) : (
          <div className="catalog-empty">
            <h3>هنوز داده منتشرشده در API محلی نیست.</h3>
            <p>
              برای دیدن fixture منبع‌دار، فرمان seed فاز ۲ را با گزینه demo اجرا
              کنید. candidateها هرگز خودکار اینجا نمی‌آیند.
            </p>
          </div>
        )}
      </section>
    </main>
  );
}
