import Link from "next/link";

import { getConsoleApi } from "../../../../lib/server-api";

type Queue = {
  counts: Record<string, number>;
  candidates: Array<{
    id: string;
    entity_type: string;
    normalized_name: string;
    coverage_level: string;
    status: string;
    conflict_status: string;
    created_at: string;
  }>;
  revisions: Array<{
    id: string;
    entity_type: string;
    entity_id: string;
    revision_number: number;
    state: string;
    change_summary: string;
    completeness_score: string;
  }>;
  quality_issues: Array<{
    id: string;
    rule_code: string;
    severity: string;
    message: string;
  }>;
};

export default async function CatalogQueuePage() {
  const data = await getConsoleApi<Queue>("/console/catalog/queue/");
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">DECISION QUEUE</span>
          <h1>صف کاتالوگ</h1>
          <p>
            اولویت با safety، source conflict، freshness و سپس completeness.
          </p>
        </div>
      </header>
      <section className="queue-strip">
        {Object.entries(data?.counts ?? {}).map(([name, count]) => (
          <article key={name}>
            <strong>{count.toLocaleString("fa-IR")}</strong>
            <span>{name}</span>
          </article>
        ))}
      </section>
      <section className="module-table">
        <div className="section-title">
          <div>
            <h2>Revisionهای در انتظار Peer Review</h2>
            <p>نویسنده، بازبین و ناشر باید سه شخص مستقل باشند.</p>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th>Entity</th>
              <th>نسخه</th>
              <th>تغییر</th>
              <th>کامل‌بودن</th>
              <th>عملیات</th>
            </tr>
          </thead>
          <tbody>
            {(data?.revisions ?? []).map((revision) => (
              <tr key={revision.id}>
                <td>{revision.entity_type}</td>
                <td>{revision.revision_number}</td>
                <td>{revision.change_summary}</td>
                <td>{revision.completeness_score}%</td>
                <td>
                  <Link href={"/workspace/catalog/revisions/" + revision.id}>
                    Diff و Preview
                  </Link>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
      <section className="module-table">
        <div className="section-title">
          <div>
            <h2>نمونه Candidateهای D0</h2>
            <p>داده خام تا تصمیم کارشناس به public راه ندارد.</p>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th>نام نرمال</th>
              <th>نوع</th>
              <th>Coverage</th>
              <th>Conflict</th>
            </tr>
          </thead>
          <tbody>
            {(data?.candidates ?? []).map((candidate) => (
              <tr key={candidate.id}>
                <td dir="ltr">{candidate.normalized_name}</td>
                <td>{candidate.entity_type}</td>
                <td>{candidate.coverage_level}</td>
                <td>{candidate.conflict_status}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </>
  );
}
