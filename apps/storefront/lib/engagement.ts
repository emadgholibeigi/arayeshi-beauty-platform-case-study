export type ProductReview = {
  id: string;
  rating: number;
  dimensions: Record<string, number>;
  body: string;
  usage_days: number;
  verified_purchase: boolean;
  helpful_count: number;
  published_at: string | null;
  responses: Array<{ seller_id: string; body: string; published_at: string }>;
};

export type ReviewFeed = {
  results: ProductReview[];
  summary: null | {
    review_count: number;
    average_rating: number;
    limitations: string;
    source_review_ids: string[];
  };
};

export type ProductQuestion = {
  id: string;
  body: string;
  published_at: string | null;
  answers: Array<{
    id: string;
    identity_label: "customer" | "seller" | "expert";
    body: string;
    citations: Array<{ title: string; url: string }>;
    published_at: string;
  }>;
};

export type QuestionFeed = { results: ProductQuestion[] };

export type VisualOptionsFeed = {
  results: Array<{
    sku_id: string;
    sku_name: string;
    mode: "try_on" | "shade_match" | "ocr" | "visual_search";
    source_reference: string;
    license_reference: string;
    validated_at: string;
    expires_at: string | null;
  }>;
  processing_default: "on_device";
  beautification_enabled: false;
  disclaimer: string;
  camera_alternative: string;
};

const baseUrl = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";

export async function engagementGet<T>(path: string): Promise<T | null> {
  try {
    const response = await fetch(baseUrl + path, {
      cache: "no-store",
      headers: { Accept: "application/json" },
    });
    return response.ok ? ((await response.json()) as T) : null;
  } catch {
    return null;
  }
}
