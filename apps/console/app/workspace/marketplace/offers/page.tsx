import { ApiActionButton } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Offer = {
  id: string;
  status: string;
  seller_name: string;
  sku_name: string;
  sku_code: string;
  warehouse_name: string;
  source_timestamp: string;
  freshness_expires_at: string;
};
type Price = {
  id: string;
  sale_minor: number;
  list_minor: number;
  currency: string;
  status: string;
  outlier_status: string;
  observed_at: string;
};
type QueueItem = {
  offer: Offer;
  prices: Price[];
  stock: null | { available: number; freshness_expires_at: string };
};

export default async function OffersPage() {
  const expert = await getConsoleApi<QueueItem[]>(
    "/console/marketplace/offers/",
  );
  const sellerOffers = expert
    ? null
    : await getConsoleApi<Offer[]>("/seller/offers/");
  const items: QueueItem[] =
    expert ??
    (sellerOffers ?? []).map((offer) => ({ offer, prices: [], stock: null }));
  if (!expert && !sellerOffers)
    return (
      <section className="catalog-console-empty">
        <h1>صف آفر برای این نقش در دسترس نیست.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">OFFER & PRICE CONTROL</span>
          <h1>آفر، قیمت و freshness</h1>
          <p>قیمت در واحد خرد ذخیره و هر تصمیم در history ثبت می‌شود.</p>
        </div>
      </header>
      <section className="marketplace-queue">
        {items.map(({ offer, prices, stock }) => (
          <article key={offer.id}>
            <div className="queue-heading">
              <div>
                <h2>{offer.sku_name}</h2>
                <small>
                  {offer.seller_name} · {offer.warehouse_name} ·{" "}
                  {offer.sku_code}
                </small>
              </div>
              <b>{offer.status}</b>
            </div>
            <p>موجود قابل فروش: {stock?.available ?? "—"}</p>
            {prices.map((price) => (
              <div className="price-row" key={price.id}>
                <code>
                  {price.sale_minor.toLocaleString("fa-IR")} {price.currency}
                </code>
                <span>
                  {price.status} · {price.outlier_status}
                </span>
                {expert && price.status === "pending_review" && (
                  <ApiActionButton
                    endpoint={`/console/marketplace/prices/${price.id}/review/`}
                    label="تأیید قیمت"
                    body={{
                      approve: true,
                      note: "قیمت و guardrail مستقل بررسی شد",
                    }}
                  />
                )}
              </div>
            ))}
            {expert && offer.status === "pending_review" && (
              <ApiActionButton
                endpoint={`/console/marketplace/offers/${offer.id}/review/`}
                label="فعال‌سازی آفر"
                body={{
                  approve: true,
                  note: "مجوز، قیمت و موجودی تازه بررسی شد",
                }}
              />
            )}
          </article>
        ))}
      </section>
    </>
  );
}
