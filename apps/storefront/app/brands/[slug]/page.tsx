import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { CatalogNav } from "../../../components/catalog-nav";
import { catalogGet, type CatalogBrand } from "../../../lib/catalog";

export const dynamic = "force-dynamic";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const brand = await catalogGet<CatalogBrand>(`/catalog/brands/${slug}/`);
  if (!brand) return {};
  const title = `${brand.name_fa || brand.name} | محصولات و منابع برند`;
  const description =
    brand.description?.fa ||
    `محصولات منتشرشده و منابع قابل ردیابی برند ${brand.name}.`;
  return {
    title,
    description,
    alternates: {
      canonical: `/brands/${brand.slug}`,
      languages: { "fa-IR": `/brands/${brand.slug}` },
    },
    openGraph: { title, description, type: "website" },
  };
}

export default async function BrandPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const brand = await catalogGet<CatalogBrand>("/catalog/brands/" + slug + "/");
  if (!brand) notFound();
  const breadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "برندها", item: "/brands" },
      {
        "@type": "ListItem",
        position: 2,
        name: brand.name_fa || brand.name,
        item: `/brands/${brand.slug}`,
      },
    ],
  };
  return (
    <main className="catalog-page">
      <CatalogNav />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }}
      />
      <header className="brand-header">
        <div>
          <span>
            {brand.country_code || "GLOBAL"} · {brand.coverage_level}
          </span>
          <h1>{brand.name_fa || brand.name}</h1>
          <p>{brand.description?.fa}</p>
        </div>
        <div className="proof-stamp">
          <strong>{brand.products_count}</strong>
          <span>محصول منتشرشده</span>
        </div>
      </header>
      <section className="product-grid">
        {(brand.products ?? []).map((product) => (
          <Link
            className="product-card"
            href={"/products/" + product.slug}
            key={product.id}
          >
            <span>{product.category.name}</span>
            <h2>{product.name}</h2>
            <small>نسخه {product.revision}</small>
          </Link>
        ))}
      </section>
      <section className="source-panel">
        <h2>منابع هویت برند</h2>
        {(brand.sources ?? []).map((source) => (
          <a
            href={source.url}
            target="_blank"
            rel="noreferrer"
            key={source.url}
          >
            <strong>{source.name}</strong>
            <span>
              {new Date(source.observed_at).toLocaleDateString("fa-IR")}
            </span>
          </a>
        ))}
      </section>
    </main>
  );
}
