import {
  DiscoveryAction,
  SynonymForm,
} from "../../../../components/discovery-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Rule = {
  id: string;
  canonical: string;
  terms: string[];
  kind: string;
  status: string;
  source_label: string;
  owner: string | null;
  reviewed_by: string | null;
};

export default async function SynonymsPage() {
  const rules = await getConsoleApi<Rule[]>("/console/discovery/synonyms/");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">LANGUAGE GOVERNANCE</span>
          <h1>واژه‌ها و تحمل خطا</h1>
          <p>
            فعال‌سازی قانون جدید نیازمند همکار مستقل است و reindex بعدی آن را
            تثبیت می‌کند.
          </p>
        </div>
      </header>
      <section className="taxonomy-layout">
        <SynonymForm />
        <div className="governance-table">
          {(rules ?? []).map((rule) => (
            <article key={rule.id}>
              <div>
                <strong>{rule.canonical}</strong>
                <small>
                  {rule.kind} · {rule.status}
                </small>
              </div>
              <p>{rule.terms.join(" · ")}</p>
              <small>{rule.source_label}</small>
              {rule.status === "draft" && (
                <DiscoveryAction
                  endpoint={`/console/discovery/synonyms/${rule.id}/activate/`}
                  label="فعال‌سازی مستقل"
                />
              )}
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
