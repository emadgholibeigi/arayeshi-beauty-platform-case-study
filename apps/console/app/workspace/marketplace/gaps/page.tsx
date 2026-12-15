import { ApiActionButton } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Gap = {
  id: string;
  external_sku: string;
  barcode: string;
  product_name: string;
  status: string;
  due_at: string;
  seller: string;
};

export default async function MarketplaceGapsPage() {
  const gaps = await getConsoleApi<Gap[]>("/console/marketplace/catalog-gaps/");
  if (!gaps)
    return (
      <section className="catalog-console-empty">
        <h1>صف gap برای کارشناس فروشنده است.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">UNKNOWN SKU ROUTING</span>
          <h1>قلم‌های ناشناخته فروشندگان</h1>
          <p>هیچ feed فروشنده‌ای master catalog را مستقیم تغییر نمی‌دهد.</p>
        </div>
      </header>
      <section className="marketplace-queue">
        {gaps.map((gap) => (
          <article key={gap.id}>
            <div className="queue-heading">
              <div>
                <h2>{gap.product_name}</h2>
                <code>
                  {gap.external_sku} {gap.barcode}
                </code>
              </div>
              <b>{gap.status}</b>
            </div>
            <small>موعد: {new Date(gap.due_at).toLocaleString("fa-IR")}</small>
            {gap.status === "open" && (
              <ApiActionButton
                endpoint={`/console/marketplace/catalog-gaps/${gap.id}/decision/`}
                label="Triaged"
                body={{
                  status: "triaged",
                  resolution:
                    "برای تطبیق با master catalog به کارشناس داده ارجاع شد",
                }}
              />
            )}
          </article>
        ))}
      </section>
    </>
  );
}
