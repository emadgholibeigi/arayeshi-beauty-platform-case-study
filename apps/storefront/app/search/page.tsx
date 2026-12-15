import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";
import { ProductDiscoveryActions } from "../../components/product-discovery-actions";
import { SearchBox } from "../../components/search-box";
import { VisualIdentify } from "../../components/visual-identify";
import { discoveryGet, type SearchResponse } from "../../lib/discovery";

export const dynamic = "force-dynamic";

function value(input: string | string[] | undefined) {
  return Array.isArray(input) ? (input[0] ?? "") : (input ?? "");
}

function searchUrl(
  current: Record<string, string | string[] | undefined>,
  patch: Record<string, string | undefined>,
) {
  const params = new URLSearchParams();
  for (const [key, raw] of Object.entries(current)) {
    const item = value(raw);
    if (item) params.set(key, item);
  }
  for (const [key, item] of Object.entries(patch)) {
    if (item) params.set(key, item);
    else params.delete(key);
  }
  return `/search?${params.toString()}`;
}

export default async function SearchPage({
  searchParams,
}: {
  searchParams: Promise<Record<string, string | string[] | undefined>>;
}) {
  const params = await searchParams;
  const query = value(params.q);
  const apiParams = new URLSearchParams();
  for (const [key, raw] of Object.entries(params)) {
    const item = value(raw);
    if (item) apiParams.set(key, item);
  }
  const result = await discoveryGet<SearchResponse>(
    `/discovery/search/?${apiParams.toString()}`,
  );
  return (
    <main className="catalog-page search-page">
      <CatalogNav />
      <header className="search-hero">
        <span>SEARCH, EXPLAINED</span>
        <h1>
          {query ? `نتیجه برای «${query}»` : "هر محصول را از چند مسیر پیدا کن."}
        </h1>
        <SearchBox initialValue={query} />
        <VisualIdentify />
        {result && (
          <p>
            {result.count.toLocaleString("fa-IR")} نتیجه ·{" "}
            {result.took_ms.toLocaleString("fa-IR")}ms
            {result.degraded && " · حالت پایدار پشتیبان فعال است"}
          </p>
        )}
      </header>
      <div className="search-layout">
        <aside className="filter-panel" aria-label="فیلتر نتایج">
          <div>
            <strong>مرتب‌سازی</strong>
            {[
              ["relevance", "مرتبط‌ترین"],
              ["newest", "جدیدترین"],
              ["rating", "بالاترین امتیاز"],
              ["price_asc", "کمترین قیمت"],
            ].map(([key, label]) => (
              <Link href={searchUrl(params, { sort: key })} key={key}>
                {label}
                {key.startsWith("price") &&
                  !result?.capabilities.price &&
                  " (پس از فعال‌شدن آفر)"}
              </Link>
            ))}
          </div>
          {[
            ["category", "دسته", result?.facets.category],
            ["brand", "برند", result?.facets.brand],
            ["lifecycle", "وضعیت", result?.facets.lifecycle],
            ["country", "کشور", result?.facets.country],
          ].map(([key, label, facets]) => (
            <div key={String(key)}>
              <strong>{String(label)}</strong>
              {(facets as SearchResponse["facets"]["brand"] | undefined)?.map(
                (facet) => (
                  <Link
                    href={searchUrl(params, { [String(key)]: facet.value })}
                    key={facet.value}
                  >
                    <span>{facet.value}</span>
                    <small>{facet.count.toLocaleString("fa-IR")}</small>
                  </Link>
                ),
              )}
            </div>
          ))}
          {result?.facets.attributes.map((facet) => (
            <div key={facet.code}>
              <strong>{facet.code}</strong>
              {facet.values.map((item) => (
                <Link
                  href={searchUrl(params, {
                    [`attr.${facet.code}`]: item.value,
                  })}
                  key={item.value}
                >
                  <span>{item.value}</span>
                  <small>{item.count.toLocaleString("fa-IR")}</small>
                </Link>
              ))}
            </div>
          ))}
          <form className="ingredient-filters" action="/search" method="get">
            {["q", "sort", "category", "brand", "lifecycle", "country"].map(
              (key) =>
                value(params[key]) ? (
                  <input
                    type="hidden"
                    name={key}
                    value={value(params[key])}
                    key={key}
                  />
                ) : null,
            )}
            <strong>ترکیبات</strong>
            <label>
              دارای INCI
              <input
                name="ingredient_include"
                defaultValue={value(params.ingredient_include)}
              />
            </label>
            <label>
              فاقد INCI
              <input
                name="ingredient_exclude"
                defaultValue={value(params.ingredient_exclude)}
              />
            </label>
            <button type="submit">اعمال ترکیبات</button>
          </form>
          <Link
            className="clear-filters"
            href={query ? `/search?q=${encodeURIComponent(query)}` : "/search"}
          >
            پاک‌کردن فیلترها
          </Link>
        </aside>
        <section className="search-results" aria-live="polite">
          {result?.results.length ? (
            <div className="product-grid">
              {result.results.map((product) => (
                <article
                  className="product-card search-product"
                  key={product.id}
                >
                  <Link href={`/products/${product.slug}`}>
                    <div
                      className="product-visual"
                      style={{
                        backgroundColor:
                          product.media[0]?.dominant_color || "#eee4e9",
                        backgroundImage: product.media[0]
                          ? `url(${product.media[0].url})`
                          : undefined,
                      }}
                      role="img"
                      aria-label={product.media[0]?.alt || product.name}
                    />
                    <span>{product.brand.name_fa || product.brand.name}</span>
                    <h2>{product.name}</h2>
                    <small>
                      {product.category.name} · {product.coverage_level}
                    </small>
                    {product.commerce?.price_min != null &&
                      product.commerce.currency && (
                        <strong className="search-price">
                          {new Intl.NumberFormat("fa-IR", {
                            style: "currency",
                            currency: product.commerce.currency,
                            maximumFractionDigits:
                              product.commerce.currency === "IRR" ? 0 : 2,
                          }).format(
                            product.commerce.price_min /
                              (product.commerce.currency === "IRR" ? 1 : 100),
                          )}
                        </strong>
                      )}
                    {product.commerce?.in_stock && (
                      <small className="search-stock">
                        موجود نزد {product.commerce.seller_count} فروشنده
                      </small>
                    )}
                    {product.sponsored && <b className="sponsored">اسپانسر</b>}
                  </Link>
                  <ProductDiscoveryActions
                    slug={product.slug}
                    category={product.category.slug}
                  />
                </article>
              ))}
            </div>
          ) : (
            <div className="zero-result">
              <span>ZERO RESULT, NOT A DEAD END</span>
              <h2>نتیجهٔ منتشرشده‌ای پیدا نشد.</h2>
              <p>
                املای عبارت را تغییر دهید، دسته‌ها را ببینید یا درخواست بررسی
                قلم بدهید. query حساس بدون رضایت ذخیره نمی‌شود.
              </p>
              <div>
                <Link href="/catalog">مرور دسته‌ها</Link>
                <Link href="/auth/login?next=/account/saved-searches">
                  ذخیره و دریافت اعلان اختیاری
                </Link>
              </div>
            </div>
          )}
        </section>
      </div>
    </main>
  );
}
