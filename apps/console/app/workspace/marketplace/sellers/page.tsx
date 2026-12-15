import { ApiActionButton } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Seller = {
  id: string;
  display_name: string;
  status: string;
  risk_tier: string;
  authenticity_score: string;
  service_score: string;
  valid_until: string | null;
  verified_documents: number;
  team_members: number;
  active_offers: number;
  capabilities: Array<{
    id: string;
    scope_type: string;
    scope_id: string;
    status: string;
    valid_to: string | null;
  }>;
};

export default async function SellersPage() {
  const sellers = await getConsoleApi<Seller[]>(
    "/console/marketplace/sellers/",
  );
  if (!sellers)
    return (
      <section className="catalog-console-empty">
        <h1>پرتفوی فروشندگان برای این نقش در دسترس نیست.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">SELLER PORTFOLIO</span>
          <h1>فروشنده، ریسک و Capability</h1>
        </div>
      </header>
      <section className="marketplace-queue">
        {sellers.map((seller) => (
          <article key={seller.id}>
            <div className="queue-heading">
              <div>
                <h2>{seller.display_name}</h2>
                <small>
                  risk: {seller.risk_tier} · اصالت {seller.authenticity_score} ·
                  خدمت {seller.service_score}
                </small>
              </div>
              <b>{seller.status}</b>
            </div>
            <p>
              {seller.verified_documents} سند معتبر · {seller.team_members} عضو
              · {seller.active_offers} آفر فعال
            </p>
            <div className="capability-list">
              {seller.capabilities.map((capability) => (
                <code key={capability.id}>
                  {capability.scope_type}:{capability.scope_id} ·{" "}
                  {capability.status}
                </code>
              ))}
            </div>
            <div className="queue-actions">
              <ApiActionButton
                endpoint={`/console/marketplace/sellers/${seller.id}/revalidate/`}
                label="بازاعتبارسنجی یک‌ساله"
                body={{ note: "اسناد و قرارداد دوباره بررسی و معتبر هستند" }}
              />
              <ApiActionButton
                endpoint={`/console/marketplace/sellers/${seller.id}/suspend/`}
                label="تعلیق و توقف آفر"
                tone="secondary"
                body={{ reason: "تعلیق عملیاتی با دلیل ثبت‌شده و قابل پیگیری" }}
              />
            </div>
          </article>
        ))}
      </section>
    </>
  );
}
