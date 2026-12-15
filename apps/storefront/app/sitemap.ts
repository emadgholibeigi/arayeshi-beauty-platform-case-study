import type { MetadataRoute } from "next";

import {
  catalogGet,
  type CatalogBrand,
  type CatalogList,
  type CatalogProduct,
  type CatalogCategory,
} from "../lib/catalog";
import { discoveryGet, type PublicContent } from "../lib/discovery";

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const origin = process.env.SITE_URL ?? "http://localhost:3000";
  const [brands, products, categories, content] = await Promise.all([
    catalogGet<CatalogList<CatalogBrand>>("/catalog/brands/?limit=100"),
    catalogGet<CatalogList<CatalogProduct>>("/catalog/products/?limit=100"),
    catalogGet<CatalogCategory[]>("/catalog/categories/"),
    discoveryGet<PublicContent[]>("/content/?locale=fa-IR"),
  ]);
  const staticItems: MetadataRoute.Sitemap = [
    { url: origin, changeFrequency: "daily", priority: 1 },
    { url: `${origin}/search`, changeFrequency: "daily", priority: 0.9 },
    { url: `${origin}/catalog`, changeFrequency: "daily", priority: 0.9 },
    { url: `${origin}/brands`, changeFrequency: "weekly", priority: 0.8 },
    { url: `${origin}/magazine`, changeFrequency: "weekly", priority: 0.8 },
  ];
  return [
    ...staticItems,
    ...(brands?.results ?? []).map((item) => ({
      url: `${origin}/brands/${item.slug}`,
      changeFrequency: "weekly" as const,
      priority: 0.8,
    })),
    ...(products?.results ?? []).map((item) => ({
      url: `${origin}/products/${item.slug}`,
      lastModified: item.published_at,
      changeFrequency: "weekly" as const,
      priority: 0.9,
    })),
    ...(categories ?? []).map((item) => ({
      url: `${origin}/categories/${item.slug}`,
      changeFrequency: "weekly" as const,
      priority: 0.7,
    })),
    ...(content ?? []).map((item) => ({
      url: `${origin}/magazine/${item.slug}`,
      lastModified: item.published_at,
      changeFrequency: "monthly" as const,
      priority: 0.7,
    })),
  ];
}
