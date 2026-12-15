import { JsonCreateForm } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type CatalogItem = {
  id: string;
  code: string;
  name: string;
  product: string;
  brand: string;
  capability: boolean;
};
type Request = {
  id: string;
  product_name: string;
  external_sku: string;
  status: string;
  due_at: string;
  source_payload: {
    request_type?: string;
    brand_name?: string;
    reason?: string;
  };
};

export default async function SellerCatalogPage() {
  const [items, requests] = await Promise.all([
    getConsoleApi<CatalogItem[]>("/seller/catalog/search/?q="),
    getConsoleApi<Request[]>("/seller/catalog/change-requests/"),
  ]);
  if (!items || !requests)
    return (
      <section className="catalog-console-empty">
        <h1>جست‌وجوی کاتالوگ برای این فروشنده مجاز نیست.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">CONTROLLED CATALOG ACCESS</span>
          <h1>کاتالوگ مجاز و درخواست قلم</h1>
          <p>
            فروشنده master catalog را تغییر نمی‌دهد؛ هر برند یا SKU جدید وارد صف
            کارشناسی می‌شود.
          </p>
        </div>
      </header>
      <section className="marketplace-queue">
        <article>
          <h2>نمونهٔ قلم‌های منتشرشده</h2>
          <div className="capability-list">
            {items.map((item) => (
              <code key={item.id}>
                {item.brand} · {item.name} · {item.code} ·{" "}
                {item.capability ? "مجاز" : "نیازمند capability"}
              </code>
            ))}
          </div>
        </article>
        <JsonCreateForm
          title="درخواست برند یا SKU"
          endpoint="/seller/catalog/change-requests/"
          initialValue={{
            request_type: "brand",
            brand_name: "",
            product_name: "",
            external_sku: "",
            barcode: "",
            source_url: "",
            reason: "",
          }}
        />
        {requests.map((item) => (
          <article key={item.id}>
            <div className="queue-heading">
              <div>
                <h2>{item.source_payload.brand_name || item.product_name}</h2>
                <small>
                  {item.source_payload.request_type} · {item.external_sku}
                </small>
              </div>
              <b>{item.status}</b>
            </div>
            <p>{item.source_payload.reason}</p>
            <small>
              موعد پاسخ: {new Date(item.due_at).toLocaleString("fa-IR")}
            </small>
          </article>
        ))}
      </section>
    </>
  );
}
