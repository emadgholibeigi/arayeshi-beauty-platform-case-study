import {
  ApiActionButton,
  JsonCreateForm,
} from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Source = {
  id: string;
  code: string;
  name: string;
  kind: string;
  publisher: string;
  base_url: string;
  license_code: string;
  redistribution_allowed: boolean;
  automated_access_allowed: boolean;
  status: string;
  next_review_at: string | null;
  legal_notes: string;
};

export default async function CatalogSourcesPage() {
  const sources = await getConsoleApi<Source[]>("/console/catalog/sources/");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">SOURCE REGISTRY</span>
          <h1>منبع، مجوز و Freshness</h1>
          <p>URL عمومی مجوز کپی نیست؛ انتشار فقط با status و rights معتبر.</p>
        </div>
      </header>
      <section className="source-grid">
        {(sources ?? []).map((source) => (
          <article key={source.id}>
            <div>
              <span
                className={
                  "badge " + (source.status === "active" ? "good" : "muted")
                }
              >
                {source.status}
              </span>
              <code>{source.code}</code>
            </div>
            <h2>{source.name}</h2>
            <p>{source.legal_notes}</p>
            <dl>
              <dt>مجوز</dt>
              <dd>{source.license_code}</dd>
              <dt>انتشار مجدد</dt>
              <dd>{source.redistribution_allowed ? "مجاز" : "مسدود"}</dd>
              <dt>دسترسی خودکار</dt>
              <dd>{source.automated_access_allowed ? "مجاز" : "مسدود"}</dd>
            </dl>
            <a href={source.base_url}>مشاهده منبع اصلی</a>
            {source.status === "active" ? (
              <ApiActionButton
                endpoint={"/console/catalog/sources/" + source.id + "/suspend/"}
                label="تعلیق اضطراری منبع"
                tone="secondary"
                body={{ reason: "تعلیق اضطراری از Source Rights Console" }}
              />
            ) : null}
          </article>
        ))}
      </section>
      <JsonCreateForm
        title="ثبت منبع جدید برای بازبینی حقوقی"
        endpoint="/console/catalog/sources/"
        initialValue={{
          code: "brand-source-code",
          name: "Official brand source",
          kind: "official_brand",
          publisher: "Publisher legal name",
          base_url: "https://brand.example/",
          terms_url: "https://brand.example/terms",
          license_code: "CONTRACT-REQUIRED",
          license_url: "https://brand.example/license",
          usage_scope: ["product_master"],
          markets: ["IR"],
          locales: ["fa-IR"],
          redistribution_allowed: false,
          attribution_required: true,
          automated_access_allowed: false,
          status: "review",
          legal_notes: "Pending legal and content agreement.",
        }}
      />
    </>
  );
}
