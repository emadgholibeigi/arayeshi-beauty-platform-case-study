import { ApiActionButton } from "../../../../components/catalog-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Application = {
  id: string;
  display_name: string;
  legal_type: string;
  registration_country: string;
  status: string;
  submitted_at: string | null;
  decision_reason: string;
  documents: Array<{
    id: string;
    document_type: string;
    status: string;
    upload_status: string;
    expires_at: string | null;
  }>;
};

export default async function MarketplaceApplicationsPage() {
  const applications = await getConsoleApi<Application[]>(
    "/console/marketplace/applications/",
  );
  if (!applications)
    return (
      <section className="catalog-console-empty">
        <h1>مجوز seller:verify لازم است.</h1>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">KYB WORK QUEUE</span>
          <h1>درخواست‌های فروشندگی</h1>
          <p>اسناد فقط پس از malware scan و با بازبین مستقل تأیید می‌شوند.</p>
        </div>
      </header>
      <section className="marketplace-queue">
        {applications.map((application) => (
          <article key={application.id}>
            <div className="queue-heading">
              <div>
                <h2>{application.display_name}</h2>
                <small>
                  {application.legal_type} · {application.registration_country}
                </small>
              </div>
              <b>{application.status}</b>
            </div>
            <div className="document-strip">
              {application.documents.map((document) => (
                <div key={document.id}>
                  <span>{document.document_type}</span>
                  <small>
                    {document.status} · scan: {document.upload_status}
                  </small>
                  {document.status === "pending" && (
                    <ApiActionButton
                      endpoint={`/console/marketplace/documents/${document.id}/review/`}
                      label="تأیید سند"
                      body={{
                        approve: true,
                        note: "سند و اعتبار fixture/عملیاتی بررسی شد",
                      }}
                    />
                  )}
                </div>
              ))}
            </div>
            {application.status === "submitted" ||
            application.status === "under_review" ? (
              <div className="queue-actions">
                <ApiActionButton
                  endpoint={`/console/marketplace/applications/${application.id}/decision/`}
                  label="تأیید KYB"
                  body={{
                    decision: "approve",
                    reason: "چک‌لیست، قرارداد و اسناد تأیید شد",
                    corrective_action: "",
                  }}
                />
                <ApiActionButton
                  endpoint={`/console/marketplace/applications/${application.id}/decision/`}
                  label="نیاز به اصلاح"
                  tone="secondary"
                  body={{
                    decision: "needs_info",
                    reason: "اطلاعات تکمیلی لازم است",
                    corrective_action: "سند معتبر و خوانا بارگذاری شود",
                  }}
                />
              </div>
            ) : null}
          </article>
        ))}
      </section>
    </>
  );
}
