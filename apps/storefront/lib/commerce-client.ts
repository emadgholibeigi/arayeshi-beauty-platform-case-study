import { API_BASE } from "./api";

export const cartTokenKey = "arayeshi_guest_cart_token";

export type CartLine = {
  id: string;
  offer_id: string;
  quantity: number;
  fulfillment_mode: string;
  bundle: null | { id: string; name: string };
  current: {
    seller_id: string;
    seller_name: string;
    product_name: string;
    sku_name: string;
    available: number;
    price: null | { final_minor: number; currency: string };
  };
  changes: string[];
  estimated_total_minor: number;
};

export type CommerceCart = {
  id: string;
  currency: string;
  status: string;
  version: number;
  expires_at: string;
  lines: CartLine[];
  estimated_total_minor: number;
  guest_token?: string;
};

export type ShippingOptions = {
  zone: { id: string; code: string; name: string };
  sellers: Array<{
    seller_id: string;
    seller_name: string;
    rates: Array<{
      service_id: string;
      service_code: string;
      name: string;
      amount_minor: number;
      minimum_hours: number;
      maximum_hours: number;
    }>;
    pickup_points: Array<{ id: string; name: string; city: string }>;
  }>;
};

export type Checkout = {
  id: string;
  status: string;
  currency: string;
  expires_at: string;
  changes: Array<Record<string, unknown>>;
  shipping_selections: Record<string, Record<string, unknown>>;
  totals: {
    subtotal_minor: number;
    item_discount_minor: number;
    order_discount_minor: number;
    shipping_minor: number;
    shipping_discount_minor: number;
    tax_minor: number;
    gift_wrap_minor: number;
    total_minor: number;
  };
  lines: Array<{
    id: string;
    seller_id: string;
    quantity: number;
    product: { product_name: string; sku_name: string };
    total_minor: number;
  }>;
};

export type Payment = {
  id: string;
  status: string;
  order_public_number: string | null;
  attempt: null | { redirect_url: string | null; status: string };
};

export async function commerceRequest<T>(
  path: string,
  init: RequestInit = {},
): Promise<T> {
  const token =
    typeof window === "undefined" ? null : localStorage.getItem(cartTokenKey);
  const response = await fetch(API_BASE + path, {
    ...init,
    cache: "no-store",
    headers: {
      Accept: "application/json",
      ...(init.body ? { "Content-Type": "application/json" } : {}),
      ...(token ? { "X-Cart-Token": token } : {}),
      ...init.headers,
    },
  });
  const data = (await response.json().catch(() => null)) as
    (T & { message?: string }) | null;
  if (!response.ok)
    throw new Error(data?.message ?? "درخواست قابل پردازش نبود.");
  return data as T;
}

export async function ensureCart(): Promise<CommerceCart> {
  const token = localStorage.getItem(cartTokenKey);
  if (token) {
    try {
      return await commerceRequest<CommerceCart>("/commerce/cart/");
    } catch {
      localStorage.removeItem(cartTokenKey);
    }
  }
  const cart = await commerceRequest<CommerceCart>("/commerce/cart/", {
    method: "POST",
    body: JSON.stringify({ currency: "IRR" }),
  });
  if (!cart.guest_token) throw new Error("توکن امن سبد دریافت نشد.");
  localStorage.setItem(cartTokenKey, cart.guest_token);
  return cart;
}

export function formatCommerceMoney(value: number, currency = "IRR") {
  return new Intl.NumberFormat("fa-IR", {
    style: "currency",
    currency,
    maximumFractionDigits: currency === "IRR" ? 0 : 2,
  }).format(currency === "IRR" ? value : value / 100);
}
