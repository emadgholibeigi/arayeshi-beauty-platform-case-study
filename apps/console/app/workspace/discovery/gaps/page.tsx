import { DiscoveryAction } from "../../../../components/discovery-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Gap = {
  id: string;
  sample_redacted: string;
  occurrences: number;
  gap_type: string;
  status: string;
  severity: string;
  due_at: string;
  resolution: string;
};

export default async function GapsPage() {
  const gaps = await getConsoleApi<Gap[]>("/console/discovery/gaps/");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">ZERO-RESULT OPERATIONS</span>
          <h1>هر بن‌بست یک تصمیم.</h1>
          <p>
            عبارت PIIدار هرگز وارد این صف نمی‌شود؛ داده فقط پس از opt-in و
            redaction می‌رسد.
          </p>
        </div>
      </header>
      <section className="gap-list">
        {(gaps ?? []).map((gap) => (
          <article key={gap.id}>
            <div>
              <span
                className={`badge ${gap.status === "resolved" ? "good" : "warn"}`}
              >
                {gap.status}
              </span>
              <strong>{gap.sample_redacted}</strong>
            </div>
            <p>
              {gap.occurrences.toLocaleString("fa-IR")} بار · {gap.gap_type} ·
              SLA {new Date(gap.due_at).toLocaleString("fa-IR")}
            </p>
            {gap.status !== "resolved" && (
              <div className="gap-actions">
                <DiscoveryAction
                  endpoint={`/console/discovery/gaps/${gap.id}/triage/`}
                  label="Synonym gap"
                  body={{
                    gap_type: "synonym",
                    status: "triaged",
                    severity: gap.severity,
                    resolution: "برای بازبینی synonym طبقه‌بندی شد",
                  }}
                />
                <DiscoveryAction
                  endpoint={`/console/discovery/gaps/${gap.id}/triage/`}
                  label="Catalog gap"
                  body={{
                    gap_type: "catalog",
                    status: "triaged",
                    severity: gap.severity,
                    resolution: "به صف پوشش کاتالوگ متصل شد",
                  }}
                />
                <DiscoveryAction
                  endpoint={`/console/discovery/gaps/${gap.id}/triage/`}
                  label="Sourcing"
                  body={{
                    gap_type: "sourcing",
                    status: "triaged",
                    severity: gap.severity,
                    resolution: "candidate درخواست تأمین",
                  }}
                />
              </div>
            )}
          </article>
        ))}
        {!gaps?.length && (
          <div className="catalog-console-empty">
            <h2>Gap بازی وجود ندارد.</h2>
          </div>
        )}
      </section>
    </>
  );
}
