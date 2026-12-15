import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";
import {
  catalogGet,
  type CatalogBrand,
  type CatalogList,
} from "../../lib/catalog";

export const dynamic = "force-dynamic";

export default async function BrandsPage() {
  const brands = await catalogGet<CatalogList<CatalogBrand>>(
    "/catalog/brands/?limit=100",
  );
  return (
    <main className="catalog-page">
      <CatalogNav />
      <header className="listing-header">
        <span>BRAND UNIVERSE</span>
        <h1>برندهای راستی‌آزمایی‌شده</h1>
        <p>
          تعداد candidateهای کشف‌شده با تعداد برندهای قابل انتشار یکی نیست؛ فقط
          برندهای دارای نسخه و مدرک معتبر اینجا دیده می‌شوند.
        </p>
      </header>
      <section className="brand-grid">
        {(brands?.results ?? []).map((brand) => (
          <Link href={"/brands/" + brand.slug} key={brand.id}>
            <span>{brand.country_code || "GLOBAL"}</span>
            <h2>{brand.name_fa || brand.name}</h2>
            <p>{brand.description?.fa}</p>
            <small>
              {brand.coverage_level} · {brand.products_count} محصول
            </small>
          </Link>
        ))}
      </section>
    </main>
  );
}
