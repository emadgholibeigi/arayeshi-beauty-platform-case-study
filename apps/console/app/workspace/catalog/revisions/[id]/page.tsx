import { notFound } from "next/navigation";

import { RevisionActions } from "../../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../../lib/server-api";

type Revision = {
  id: string;
  entity_type: string;
  entity_id: string;
  revision_number: number;
  based_on: string | null;
  state: string;
  data: Record<string, unknown>;
  change_summary: string;
  content_hash: string;
  validation_report: { issues?: Array<Record<string, string>> };
  completeness_score: string;
  conflict_status: string;
  author: string;
  reviewer: string | null;
  publisher: string | null;
  review_note: string;
  evidence: Array<{
    id: string;
    source: string;
    source_url: string;
    publisher: string;
    market: string;
    locale: string;
    field_paths: string[];
    observed_at: string;
    license_confirmed: boolean;
    snapshot_id: string | null;
  }>;
};

export default async function RevisionPage({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id } = await params;
  const revision = await getConsoleApi<Revision>(
    "/console/catalog/revisions/" + id + "/",
  );
  if (!revision) notFound();
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">
            {revision.entity_type} · REVISION {revision.revision_number}
          </span>
          <h1>Diff، Preview و تصمیم</h1>
          <p>{revision.change_summary}</p>
        </div>
        <span className="badge good">{revision.state}</span>
      </header>
      <RevisionActions id={revision.id} state={revision.state} />
      <section className="revision-grid">
        <article>
          <h2>نسخه پیشنهادی</h2>
          <pre dir="ltr">{JSON.stringify(revision.data, null, 2)}</pre>
        </article>
        <article>
          <h2>Validation Report</h2>
          <dl>
            <dt>Completeness</dt>
            <dd>{revision.completeness_score}%</dd>
            <dt>Conflict</dt>
            <dd>{revision.conflict_status}</dd>
            <dt>Based on</dt>
            <dd>{revision.based_on || "نسخه اول"}</dd>
            <dt>Hash</dt>
            <dd>
              <code>{revision.content_hash}</code>
            </dd>
          </dl>
          <pre dir="ltr">
            {JSON.stringify(revision.validation_report, null, 2)}
          </pre>
        </article>
      </section>
      <section className="source-panel-console">
        <h2>Evidence و Source Viewer</h2>
        {revision.evidence.map((evidence) => (
          <article key={evidence.id}>
            <div>
              <strong>{evidence.publisher}</strong>
              <span
                className={
                  "badge " + (evidence.license_confirmed ? "good" : "muted")
                }
              >
                {evidence.license_confirmed ? "مجوز تأیید" : "مسدود"}
              </span>
            </div>
            <p>
              {evidence.market || "GLOBAL"} · {evidence.locale} ·{" "}
              {evidence.field_paths.join("، ")}
            </p>
            <a href={evidence.source_url}>مشاهده منبع اصلی</a>
            <code dir="ltr">
              {evidence.snapshot_id || "no immutable snapshot"}
            </code>
          </article>
        ))}
      </section>
    </>
  );
}
