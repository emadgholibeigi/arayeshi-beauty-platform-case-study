import { ApiActionButton } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Appeal = {
  id: string;
  seller_id: string | null;
  application_id?: string | null;
  reason: string;
  status: string;
  decision: string;
  created_at?: string;
};

export default async function MarketplaceAppealsPage() {
  const expert = await getConsoleApi<Appeal[]>("/console/marketplace/appeals/");
  const own = expert ? null : await getConsoleApi<Appeal[]>("/seller/appeals/");
  const appeals = expert ?? own;
  if (!appeals)
    return (
      <section className="catalog-console-empty">
        <h1>صف اعتراض برای این نقش در دسترس نیست.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">INDEPENDENT APPEAL</span>
          <h1>اعتراض‌ها و تصمیم مستقل</h1>
          <p>
            ثبت‌کننده نمی‌تواند درباره اعتراض خودش تصمیم بگیرد؛ نتیجه و توضیح
            ماندگار است.
          </p>
        </div>
      </header>
      <section className="marketplace-queue">
        {appeals.map((appeal) => (
          <article key={appeal.id}>
            <div className="queue-heading">
              <div>
                <h2>
                  {appeal.seller_id ? "اعتراض فروشنده" : "اعتراض درخواست"}
                </h2>
                <code>{appeal.id}</code>
              </div>
              <b>{appeal.status}</b>
            </div>
            <p>{appeal.reason}</p>
            {appeal.decision && <small>تصمیم: {appeal.decision}</small>}
            {expert && appeal.status === "open" && (
              <div className="queue-actions">
                <ApiActionButton
                  endpoint={`/console/marketplace/appeals/${appeal.id}/decision/`}
                  label="نقض تصمیم قبلی"
                  body={{
                    decision: "overturned",
                    note: "مدارک اصلاحی و شواهد مستقل بررسی و اعتراض پذیرفته شد",
                  }}
                />
                <ApiActionButton
                  endpoint={`/console/marketplace/appeals/${appeal.id}/decision/`}
                  label="تأیید تصمیم قبلی"
                  tone="secondary"
                  body={{
                    decision: "upheld",
                    note: "پس از بررسی مستقل، کنترل‌های لازم همچنان احراز نشده است",
                  }}
                />
              </div>
            )}
          </article>
        ))}
      </section>
    </>
  );
}
