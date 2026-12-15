import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";
import { discoveryPost, type CompareResponse } from "../../lib/discovery";

export const dynamic = "force-dynamic";

function display(value: unknown) {
  if (value === null || value === undefined || value === "") return "—";
  if (Array.isArray(value)) return value.join("، ");
  if (typeof value === "object") return JSON.stringify(value);
  return String(value);
}

export default async function ComparePage({
  searchParams,
}: {
  searchParams: Promise<{ products?: string }>;
}) {
  const { products = "" } = await searchParams;
  const slugs = products.split(",").filter(Boolean).slice(0, 4);
  const comparison =
    slugs.length >= 2
      ? await discoveryPost<CompareResponse>("/discovery/compare/", {
          products: slugs,
        })
      : null;
  return (
    <main className="catalog-page compare-page">
      <CatalogNav />
      <header className="listing-header">
        <span>COMPARE WITH SOURCES</span>
        <h1>تفاوت‌ها را کنار هم ببین.</h1>
        <p>
          حداقل دو و حداکثر چهار محصول هم‌رده؛ داده هر ستون از revision منتشرشده
          می‌آید.
        </p>
      </header>
      {comparison ? (
        <>
          <div
            className="compare-scroll"
            tabIndex={0}
            aria-label="جدول مقایسه محصولات"
          >
            <table className="compare-table">
              <thead>
                <tr>
                  <th scope="col">ویژگی</th>
                  {comparison.products.map((product) => (
                    <th scope="col" key={product.id}>
                      <Link href={`/products/${product.slug}`}>
                        {product.name}
                      </Link>
                      <small>
                        {product.brand.name_fa || product.brand.name}
                      </small>
                    </th>
                  ))}
                </tr>
              </thead>
              <tbody>
                {comparison.rows.map((row) => (
                  <tr
                    className={row.different ? "different" : ""}
                    key={row.code}
                  >
                    <th scope="row">{row.code}</th>
                    {row.values.map((item, index) => (
                      <td key={`${row.code}-${comparison.products[index].id}`}>
                        {display(item)}
                      </td>
                    ))}
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          <p className="source-notice">{comparison.source_notice}</p>
        </>
      ) : (
        <div className="zero-result">
          <h2>دو محصول هم‌رده انتخاب کنید.</h2>
          <p>از صفحه نتیجه یا محصول، دکمه «مقایسه» را بزنید.</p>
          <Link href="/search">رفتن به جست‌وجو</Link>
        </div>
      )}
    </main>
  );
}
