"use client";

import { useEffect, useState } from "react";

import { api, type Problem } from "../lib/api";

type SavedSearch = {
  id: string;
  name: string;
  query: string;
  filters: Record<string, unknown>;
  alert_opt_in: boolean;
  frequency: string;
};
type Wishlist = {
  id: string;
  name: string;
  visibility: string;
  share_token: string;
  items: Array<{ id: string; product: string; product_slug: string }>;
};
type Comparison = {
  id: string;
  name: string;
  public: boolean;
  share_token: string;
  products: Array<{ slug: string; name: string }>;
};

export function DiscoveryAccount({
  section,
}: {
  section: "saved-searches" | "wishlists" | "comparisons";
}) {
  const [items, setItems] = useState<
    Array<SavedSearch | Wishlist | Comparison>
  >([]);
  const [message, setMessage] = useState("");

  useEffect(() => {
    api<Array<SavedSearch | Wishlist | Comparison>>(`/me/${section}/`)
      .then(setItems)
      .catch((error: Problem) => setMessage(error.message));
  }, [section]);

  return (
    <section className="account-panel">
      <span>DISCOVERY LIBRARY</span>
      <h1>
        {section === "wishlists"
          ? "علاقه‌مندی‌ها"
          : section === "comparisons"
            ? "مقایسه‌های ذخیره‌شده"
            : "جست‌وجوهای ذخیره‌شده"}
      </h1>
      {items.length === 0 ? (
        <div className="account-empty">
          <strong>هنوز چیزی اینجا نیست.</strong>
          <p>در جست‌وجو یا صفحه محصول می‌توانید مورد جدید اضافه کنید.</p>
        </div>
      ) : (
        <div className="account-list">
          {items.map((item) => (
            <article key={item.id}>
              <h2>{item.name}</h2>
              {"query" in item && <p>{item.query || "همه محصولات"}</p>}
              {"items" in item && <p>{item.items.length} محصول</p>}
              {"products" in item && <p>{item.products.length} محصول</p>}
              {"alert_opt_in" in item && (
                <small>
                  {item.alert_opt_in
                    ? `اعلان ${item.frequency}`
                    : "اعلان خاموش"}
                </small>
              )}
              {"visibility" in item && <small>اشتراک: {item.visibility}</small>}
              {"public" in item && (
                <small>{item.public ? "عمومی" : "خصوصی"}</small>
              )}
            </article>
          ))}
        </div>
      )}
      <p aria-live="polite">{message}</p>
    </section>
  );
}
