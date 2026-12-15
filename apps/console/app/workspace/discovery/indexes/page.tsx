import { DiscoveryAction } from "../../../../components/discovery-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type IndexRun = {
  id: string;
  index_name: string;
  alias: string;
  backend: string;
  status: string;
  document_count: number;
  source_count: number;
  checksum_sha256: string;
  started_at: string;
  error: string;
};
type Golden = {
  id: string;
  code: string;
  query: string;
  expected: string[];
  family: string;
  max_rank: number;
};

export default async function IndexesPage() {
  const [runs, golden] = await Promise.all([
    getConsoleApi<IndexRun[]>("/console/discovery/indexes/"),
    getConsoleApi<Golden[]>("/console/discovery/golden/"),
  ]);
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">ZERO-DOWNTIME INDEXING</span>
          <h1>Index، parity و relevance.</h1>
          <p>
            نسخه تازه کامل ساخته و شمارش می‌شود؛ سپس alias به‌صورت اتمیک جابه‌جا
            می‌شود.
          </p>
        </div>
        <div className="header-actions">
          <DiscoveryAction
            endpoint="/console/discovery/indexes/"
            label="Reindex کامل"
          />
          <DiscoveryAction
            endpoint="/console/discovery/golden/evaluate/"
            label="اجرای Golden Set"
          />
        </div>
      </header>
      <section className="index-runs">
        {(runs ?? []).map((run) => (
          <article key={run.id}>
            <div>
              <strong>{run.index_name}</strong>
              <span
                className={`badge ${run.status === "ready" ? "good" : "warn"}`}
              >
                {run.status}
              </span>
            </div>
            <p>
              {run.backend} · {run.document_count}/{run.source_count} سند
            </p>
            <code>{run.checksum_sha256 || run.error}</code>
            <small>{new Date(run.started_at).toLocaleString("fa-IR")}</small>
          </article>
        ))}
      </section>
      <section className="coverage-board">
        <div className="section-title">
          <div>
            <h2>Golden Query Coverage</h2>
            <p>
              خانواده، زبان ترکیبی، محصول و long-tail؛ این‌ها رفتار واقعی کاربر
              نیستند.
            </p>
          </div>
        </div>
        <div className="golden-grid">
          {(golden ?? []).map((item) => (
            <article key={item.id}>
              <span>{item.family}</span>
              <strong>{item.query}</strong>
              <small>
                Top {item.max_rank}: {item.expected.join(" · ")}
              </small>
            </article>
          ))}
        </div>
      </section>
    </>
  );
}
