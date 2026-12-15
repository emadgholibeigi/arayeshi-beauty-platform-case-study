import { getConsoleApi } from "../../../../lib/server-api";

type Stock = {
  id: string;
  sku_code: string;
  warehouse_code: string;
  on_hand: number;
  reserved: number;
  damaged: number;
  available: number;
  reorder_point: number;
  source_timestamp: string;
  freshness_expires_at: string;
};
type Feed = {
  id: string;
  name: string;
  kind: string;
  status: string;
  last_success_at: string | null;
  consecutive_failures: number;
  freshness_sla_minutes: number;
};

export default async function InventoryPage() {
  const [stock, feeds] = await Promise.all([
    getConsoleApi<Stock[]>("/seller/inventory/"),
    getConsoleApi<Feed[]>("/seller/feeds/"),
  ]);
  if (!stock)
    return (
      <section className="catalog-console-empty">
        <h1>نمای موجودی فقط برای تیم فروشنده مجاز است.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">INVENTORY LEDGER</span>
          <h1>موجودی و سلامت Feed</h1>
          <p>
            available = on-hand − reserved − damaged − safety stock؛ نه یک عدد
            مستقل.
          </p>
        </div>
      </header>
      <section className="inventory-table">
        <div className="table-head">
          <b>SKU</b>
          <b>انبار</b>
          <b>On hand</b>
          <b>Reserved</b>
          <b>Damaged</b>
          <b>Available</b>
        </div>
        {stock.map((item) => (
          <div key={item.id}>
            <code>{item.sku_code}</code>
            <span>{item.warehouse_code}</span>
            <span>{item.on_hand}</span>
            <span>{item.reserved}</span>
            <span>{item.damaged}</span>
            <strong>{item.available}</strong>
          </div>
        ))}
      </section>
      <section className="marketplace-queue">
        <h2>Feedها</h2>
        {feeds?.map((feed) => (
          <article key={feed.id}>
            <div className="queue-heading">
              <strong>
                {feed.name} · {feed.kind}
              </strong>
              <b>{feed.status}</b>
            </div>
            <small>
              SLA {feed.freshness_sla_minutes} دقیقه · شکست متوالی{" "}
              {feed.consecutive_failures}
            </small>
          </article>
        ))}
      </section>
    </>
  );
}
