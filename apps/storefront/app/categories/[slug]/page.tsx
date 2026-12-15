import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { CatalogNav } from "../../../components/catalog-nav";
import { catalogGet, type CatalogCategory } from "../../../lib/catalog";

export const dynamic = "force-dynamic";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const category = await catalogGet<CatalogCategory>(
    `/catalog/categories/${slug}/`,
  );
  if (!category) return {};
  const title = `${category.name_fa} | راهنما و محصولات`;
  const description = `مرور محصولات منتشرشده، ویژگی‌ها و راهنمای منبع‌دار دسته ${category.name_fa}.`;
  return {
    title,
    description,
    alternates: {
      canonical: `/categories/${category.slug}`,
      languages: { "fa-IR": `/categories/${category.slug}` },
    },
    openGraph: { title, description, type: "website" },
  };
}

export default async function CategoryPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const category = await catalogGet<CatalogCategory>(
    "/catalog/categories/" + slug + "/",
  );
  if (!category) notFound();
  const breadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      {
        "@type": "ListItem",
        position: 1,
        name: "دسته‌بندی‌ها",
        item: "/catalog",
      },
      {
        "@type": "ListItem",
        position: 2,
        name: category.name_fa,
        item: `/categories/${category.slug}`,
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
      <header className="listing-header">
        <span>{category.name_en}</span>
        <h1>{category.name_fa}</h1>
        <p>
          ویژگی‌های اجباری و فیلترهای این دسته از schema حاکمیتی ارث می‌برند.
        </p>
      </header>
      <nav className="category-ribbon" aria-label="زیردسته‌ها">
        {(category.children ?? []).map((child) => (
          <Link href={"/categories/" + child.slug} key={child.id}>
            <strong>{child.name_fa}</strong>
            <span>{child.product_count} محصول</span>
          </Link>
        ))}
      </nav>
      <section className="product-grid">
        {(category.products ?? []).map((product) => (
          <Link
            className="product-card"
            href={"/products/" + product.slug}
            key={product.id}
          >
            <span>{product.brand.name_fa || product.brand.name}</span>
            <h2>{product.name}</h2>
            <small>{product.lifecycle}</small>
          </Link>
        ))}
      </section>
    </main>
  );
}
