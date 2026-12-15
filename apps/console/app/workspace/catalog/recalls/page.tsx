import {
  ApiActionButton,
  JsonCreateForm,
} from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Recall = {
  id: string;
  reference: string;
  authority: string;
  jurisdiction: string;
  title: string;
  severity: string;
  consumer_action: string;
  source: string;
  source_url: string;
  published_at: string;
  effective_at: string;
  status: string;
  products: string[];
  skus: string[];
  batches: string[];
};

type Source = { id: string; code: string; status: string };

export default async function RecallsPage() {
  const [recalls, sources] = await Promise.all([
    getConsoleApi<Recall[]>("/console/catalog/recalls/"),
    getConsoleApi<Source[]>("/console/catalog/sources/"),
  ]);
  const defaultSource = sources?.find((source) => source.status === "active");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">SAFETY CONTROL</span>
          <h1>Recall و توقف عرضه</h1>
          <p>
            فعال‌سازی، public availability را recalled و event توقف offer و
            اطلاع خریدار را صادر می‌کند.
          </p>
        </div>
      </header>
      <section className="source-grid">
        {(recalls ?? []).map((recall) => (
          <article key={recall.id}>
            <div>
              <span
                className={
                  "badge " + (recall.status === "active" ? "good" : "muted")
                }
              >
                {recall.status}
              </span>
              <code>{recall.reference}</code>
            </div>
            <h2>{recall.title}</h2>
            <p>{recall.consumer_action}</p>
            <dl>
              <dt>مرجع</dt>
              <dd>{recall.authority}</dd>
              <dt>قلمرو</dt>
              <dd>{recall.jurisdiction}</dd>
              <dt>شدت</dt>
              <dd>{recall.severity}</dd>
            </dl>
            {recall.status === "draft" ? (
              <ApiActionButton
                endpoint={
                  "/console/catalog/recalls/" + recall.id + "/activate/"
                }
                label="فعال‌سازی Recall"
              />
            ) : null}
          </article>
        ))}
      </section>
      {defaultSource ? (
        <JsonCreateForm
          title="ثبت Recall برای بازبینی"
          endpoint="/console/catalog/recalls/"
          initialValue={{
            reference: "AUTHORITY-REFERENCE",
            authority: "Regulatory authority",
            jurisdiction: "IR",
            title: "عنوان هشدار",
            description: "شرح رسمی رخداد",
            severity: "high",
            consumer_action: "مصرف را متوقف و دستور مرجع را دنبال کنید.",
            source: defaultSource.id,
            source_url: "https://regulator.example/recall",
            published_at: "2026-08-01T00:00:00Z",
            effective_at: "2026-08-01T00:00:00Z",
            products: [],
            skus: [],
            batches: [],
          }}
        />
      ) : null}
    </>
  );
}
