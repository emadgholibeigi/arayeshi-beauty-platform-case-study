export type CatalogList<T> = {
  count: number;
  next_offset: number | null;
  results: T[];
};

export type CatalogBrand = {
  id: string;
  slug: string;
  name: string;
  name_fa: string;
  country_code: string;
  description: { fa?: string; en?: string };
  coverage_level: string;
  products_count: number;
  products?: CatalogProduct[];
  sources?: CatalogSource[];
};

export type CatalogSource = {
  name: string;
  publisher?: string;
  url: string;
  market?: string;
  locale?: string;
  observed_at: string;
  snapshot_sha256?: string;
  license_code?: string;
  license_url?: string;
  attribution_required?: boolean;
};

export type CatalogProduct = {
  id: string;
  slug: string;
  name: string;
  brand: { name: string; name_fa: string; slug: string };
  category: { name: string; slug: string; path: string };
  lifecycle: string;
  coverage_level: string;
  revision: number;
  published_at: string;
  description: { fa?: string; en?: string };
  usage: { fa?: string; en?: string };
  warnings: { fa?: string; en?: string };
  attributes: Record<string, unknown>;
  ingredient_text?: string;
  claims: Array<{
    kind: string;
    text: string;
    source: string;
    source_url: string;
  }>;
  formulas: Array<{
    id: string;
    market: string;
    version: string;
    packaging_check_required: boolean;
    source: string;
    source_url: string;
    ingredients: Array<{
      inci: string;
      name_fa: string;
      functions: string[];
      position: number;
    }>;
  }>;
  media: Array<{
    id: string;
    kind: string;
    url: string;
    alt: string;
    dominant_color: string;
    attribution: string;
    license_code?: string;
    license_url?: string;
  }>;
  sources: CatalogSource[];
  skus: Array<{
    id: string;
    code: string;
    name: string;
    shade_name: string;
    quantity: { value: string | null; unit: string };
    market: string;
    lifecycle: string;
    published: boolean;
  }>;
  recalls: Array<{
    reference: string;
    title: string;
    severity: string;
    consumer_action: string;
    source_url: string;
  }>;
  availability: string;
  formula_notice: string;
};

export type CatalogCategory = {
  id: string;
  code: string;
  slug: string;
  name_fa: string;
  name_en: string;
  path: string;
  depth: number;
  product_count: number;
  children?: CatalogCategory[];
  products?: CatalogProduct[];
};

const baseUrl = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";

export async function catalogGet<T>(path: string): Promise<T | null> {
  try {
    const response = await fetch(baseUrl + path, {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    if (!response.ok) return null;
    return (await response.json()) as T;
  } catch {
    return null;
  }
}
