export type PublicOffer = {
  id: string;
  seller: {
    id: string;
    slug: string;
    display_name: string;
    service_score: string;
    authenticity_score: string;
  };
  sku: { id: string; code: string; name: string; shade_name: string };
  warehouse: { id: string; name: string };
  price: null | {
    list_minor: number;
    sale_minor: number;
    tax_minor: number;
    final_minor: number;
    currency: string;
    starts_at: string;
    ends_at: string | null;
    observed_at: string;
  };
  available: number;
  inventory_updated_at: string | null;
  offer_updated_at: string;
  lead_time_hours: number;
  authenticity_policy: string;
  return_policy: string;
  purchaseable: boolean;
  unavailable_reasons: string[];
  selection_score: number;
  selection_explanation: string;
};

export type ProductOffers = {
  product_slug: string;
  selected_offer_id: string | null;
  selection_policy: string;
  offers: PublicOffer[];
  capabilities: Record<string, boolean>;
};

export type PublicSeller = {
  id: string;
  display_name: string;
  slug: string;
  legal_type: string;
  registration_country: string;
  status: string;
  authenticity_score: string;
  service_score: string;
  approved_at: string;
  active_offer_count: number;
  verification: string;
};

const baseUrl = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";

export async function marketplaceGet<T>(path: string): Promise<T | null> {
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

export function formatMinor(value: number, currency: string) {
  return new Intl.NumberFormat("fa-IR", {
    style: "currency",
    currency,
    maximumFractionDigits: currency === "IRR" ? 0 : 2,
  }).format(value / (currency === "IRR" ? 1 : 100));
}
