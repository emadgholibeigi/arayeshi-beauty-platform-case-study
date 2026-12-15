import { type CatalogProduct } from "./catalog";

export type SearchFacet = { value: string; count: number };

export type SearchResponse = {
  query: string;
  normalized_query: string;
  corrected_query: string | null;
  count: number;
  limit: number;
  offset: number;
  results: Array<
    CatalogProduct & {
      search_score: number;
      sponsored: boolean;
      price_min?: number | null;
      in_stock?: boolean | null;
      seller_count?: number;
      offer_count?: number;
      commerce?: {
        currency?: string | null;
        price_min?: number | null;
        in_stock?: boolean;
        seller_count?: number;
        offer_count?: number;
      };
    }
  >;
  facets: {
    brand: SearchFacet[];
    category: SearchFacet[];
    lifecycle: SearchFacet[];
    country: SearchFacet[];
    attributes: Array<{
      code: string;
      values: SearchFacet[];
    }>;
  };
  backend: string;
  degraded: boolean;
  took_ms: number;
  capabilities: Record<string, boolean>;
};

export type PublicContent = {
  id: string;
  slug: string;
  kind: "guide" | "faq" | "glossary" | "collection" | "landing";
  locale: string;
  title: string;
  excerpt: string;
  body: Array<Record<string, unknown>>;
  seo_title: string;
  seo_description: string;
  canonical_path: string;
  schema_type: string;
  source_label: string;
  source_url: string;
  related_entities: Array<Record<string, unknown>>;
  revision: number;
  published_at: string;
  next_review_at: string | null;
};

export type CompareResponse = {
  category: { name: string; slug: string; path: string };
  products: CatalogProduct[];
  rows: Array<{
    code: string;
    values: unknown[];
    different: boolean;
  }>;
  source_notice: string;
};

const serverBase = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";

export async function discoveryGet<T>(path: string): Promise<T | null> {
  try {
    const response = await fetch(serverBase + path, {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    if (!response.ok) return null;
    return (await response.json()) as T;
  } catch {
    return null;
  }
}

export async function discoveryPost<T>(
  path: string,
  body: unknown,
): Promise<T | null> {
  try {
    const response = await fetch(serverBase + path, {
      method: "POST",
      cache: "no-store",
      headers: {
        Accept: "application/json",
        "Content-Type": "application/json",
      },
      body: JSON.stringify(body),
    });
    if (!response.ok) return null;
    return (await response.json()) as T;
  } catch {
    return null;
  }
}
