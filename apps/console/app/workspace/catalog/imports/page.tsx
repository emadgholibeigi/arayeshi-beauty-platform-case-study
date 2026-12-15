import {
  ApiActionButton,
  ImportDryRunForm,
} from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Batch = {
  id: string;
  mode: string;
  status: string;
  filename: string;
  total_rows: number;
  valid_rows: number;
  error_rows: number;
  created_at: string;
};

type Dashboard = {
  imports: {
    connectors: Array<{
      id: string;
      code: string;
      method: string;
      parser_version: string;
    }>;
  };
};

export default async function CatalogImportsPage() {
  const [batches, dashboard] = await Promise.all([
    getConsoleApi<Batch[]>("/console/catalog/imports/"),
    getConsoleApi<Dashboard>("/console/catalog/dashboard/"),
  ]);
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">RAW → STAGING → CANDIDATE</span>
          <h1>ورود گروهی امن</h1>
          <p>
            API، CSV، XLSX و OCR ابتدا dry-run می‌شوند؛ apply نیز فقط candidate
            می‌سازد.
          </p>
        </div>
      </header>
      <ImportDryRunForm connectors={dashboard?.imports.connectors ?? []} />
      <section className="module-table">
        <div className="section-title">
          <div>
            <h2>گزارش batchها</h2>
            <p>Preview و خطای هر سطر تا ۲۰۰ ردیف در API قابل مشاهده است.</p>
          </div>
        </div>
        <table>
          <thead>
            <tr>
              <th>فایل</th>
              <th>حالت</th>
              <th>وضعیت</th>
              <th>معتبر / کل</th>
              <th>خطا</th>
              <th>عملیات</th>
            </tr>
          </thead>
          <tbody>
            {(batches ?? []).map((batch) => (
              <tr key={batch.id}>
                <td dir="ltr">{batch.filename}</td>
                <td>{batch.mode}</td>
                <td>{batch.status}</td>
                <td>
                  {batch.valid_rows} / {batch.total_rows}
                </td>
                <td>{batch.error_rows}</td>
                <td>
                  {batch.status === "ready" ? (
                    <ApiActionButton
                      endpoint={
                        "/console/catalog/imports/" + batch.id + "/apply/"
                      }
                      label="Apply به Candidate"
                    />
                  ) : (
                    "—"
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </>
  );
}
