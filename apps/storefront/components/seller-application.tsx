"use client";

import { useEffect, useState, type FormEvent } from "react";

import { api, type Problem } from "../lib/api";

type SellerDocument = {
  id: string;
  document_type: string;
  status: string;
  upload_status: string;
  expires_at: string | null;
  rejection_reason: string;
};
type Application = {
  id: string;
  display_name: string;
  legal_type: "individual" | "company";
  registration_country: string;
  status: string;
  decision_reason: string;
  corrective_action: string;
  documents: SellerDocument[];
};
type Upload = { id: string; status: string; original_name: string };
type Workspace = {
  seller: { id: string; display_name: string; status: string };
  role: string;
};
type Appeal = {
  id: string;
  seller_id: string;
  status: string;
  reason: string;
  decision: string;
};

const required = {
  individual: ["identity", "bank", "source_of_goods"],
  company: [
    "registration",
    "tax",
    "bank",
    "beneficial_owner",
    "source_of_goods",
  ],
};

export function SellerApplicationPanel() {
  const [applications, setApplications] = useState<Application[]>([]);
  const [pendingUploads, setPendingUploads] = useState<Record<string, Upload>>(
    {},
  );
  const [workspaces, setWorkspaces] = useState<Workspace[]>([]);
  const [appeals, setAppeals] = useState<Appeal[]>([]);
  const [appealReason, setAppealReason] = useState("");
  const [message, setMessage] = useState("");
  const application = applications[0];

  async function load() {
    try {
      const [applicationItems, workspaceItems, appealItems] = await Promise.all(
        [
          api<Application[]>("/seller/applications/"),
          api<Workspace[]>("/seller/workspaces/"),
          api<Appeal[]>("/seller/appeals/").catch(() => []),
        ],
      );
      setApplications(applicationItems);
      setWorkspaces(workspaceItems);
      setAppeals(appealItems);
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }
  useEffect(() => {
    void Promise.all([
      api<Application[]>("/seller/applications/"),
      api<Workspace[]>("/seller/workspaces/"),
      api<Appeal[]>("/seller/appeals/").catch(() => []),
    ])
      .then(([applicationItems, workspaceItems, appealItems]) => {
        setApplications(applicationItems);
        setWorkspaces(workspaceItems);
        setAppeals(appealItems);
      })
      .catch((error: Problem) => setMessage(error.message));
  }, []);

  async function create(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    try {
      await api<Application>("/seller/applications/", {
        method: "POST",
        body: JSON.stringify({
          legal_type: form.get("legal_type"),
          display_name: form.get("display_name"),
          registration_country: form.get("registration_country"),
          legal_name: form.get("legal_name"),
          registration_number: form.get("registration_number"),
          tax_id: form.get("tax_id"),
          beneficial_owners: [],
          requested_scopes: [],
        }),
      });
      setMessage("پیش‌نویس رمزگذاری‌شده ساخته شد.");
      await load();
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  async function upload(documentType: string, file: File) {
    const body = new FormData();
    body.set("purpose", "seller_document");
    body.set("file", file);
    try {
      const result = await api<Upload>("/uploads/", { method: "POST", body });
      setPendingUploads((current) => ({ ...current, [documentType]: result }));
      setMessage("فایل وارد قرنطینه شد؛ پس از نتیجه clean آن را متصل کنید.");
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  async function attach(documentType: string) {
    const upload = pendingUploads[documentType];
    if (!application || !upload) return;
    try {
      const current = await api<Upload>(`/uploads/${upload.id}/`);
      if (current.status !== "clean") {
        setPendingUploads((items) => ({ ...items, [documentType]: current }));
        setMessage(`وضعیت اسکن هنوز ${current.status} است.`);
        return;
      }
      await api(`/seller/applications/${application.id}/documents/`, {
        method: "POST",
        body: JSON.stringify({
          upload_id: upload.id,
          document_type: documentType,
        }),
      });
      setMessage("سند پاک به درخواست متصل شد.");
      await load();
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  async function submit() {
    if (!application) return;
    try {
      await api(`/seller/applications/${application.id}/submit/`, {
        method: "POST",
        body: JSON.stringify({ contract_accepted: true }),
      });
      setMessage("درخواست و پذیرش نسخه قرارداد ثبت شد.");
      await load();
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  async function appealSeller(sellerId: string) {
    if (appealReason.trim().length < 10) {
      setMessage("دلیل اعتراض باید حداقل ۱۰ نویسه باشد.");
      return;
    }
    try {
      await api("/seller/appeals/", {
        method: "POST",
        body: JSON.stringify({ seller_id: sellerId, reason: appealReason }),
      });
      setAppealReason("");
      setMessage("اعتراض برای بازبینی مستقل ثبت شد.");
      await load();
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  if (!application)
    return (
      <section className="account-panel seller-application">
        <span>SELLER ONBOARDING</span>
        <h1>درخواست فروشندگی</h1>
        <p>
          اطلاعات ثبتی رمزگذاری می‌شود و در فهرست‌ها یا لاگ‌ها نمایش داده
          نمی‌شود.
        </p>
        <form onSubmit={create} className="seller-form">
          <label>
            نوع شخصیت
            <select name="legal_type" defaultValue="company">
              <option value="company">شرکت</option>
              <option value="individual">شخص حقیقی</option>
            </select>
          </label>
          <label>
            نام نمایشی
            <input name="display_name" required maxLength={180} />
          </label>
          <label>
            نام حقوقی
            <input name="legal_name" required maxLength={220} />
          </label>
          <label>
            کشور ثبت (ISO)
            <input
              name="registration_country"
              required
              minLength={2}
              maxLength={2}
              defaultValue="IR"
              dir="ltr"
            />
          </label>
          <label>
            شماره ثبت
            <input name="registration_number" required dir="ltr" />
          </label>
          <label>
            شناسه مالیاتی
            <input name="tax_id" dir="ltr" />
          </label>
          <button type="submit">ساخت پیش‌نویس امن</button>
        </form>
        <p aria-live="polite">{message}</p>
      </section>
    );

  return (
    <section className="account-panel seller-application">
      <span>SELLER ONBOARDING · {application.status}</span>
      <h1>{application.display_name}</h1>
      <p>{application.decision_reason || "گردش KYB در انتظار تکمیل شماست."}</p>
      {application.corrective_action && (
        <strong>{application.corrective_action}</strong>
      )}
      <div className="onboarding-steps">
        <b className="done">۱ · هویت حساب</b>
        <b>۲ · اسناد</b>
        <b>۳ · قرارداد</b>
        <b>۴ · بررسی مستقل</b>
        <b>۵ · Capability</b>
      </div>
      <div className="seller-documents">
        {required[application.legal_type].map((type) => {
          const document = application.documents.find(
            (item) => item.document_type === type,
          );
          const uploadState = pendingUploads[type];
          return (
            <article key={type}>
              <div>
                <strong>{type}</strong>
                <small>
                  {document
                    ? `${document.status} · scan ${document.upload_status}`
                    : "الزامی"}
                </small>
              </div>
              {!document &&
                (application.status === "draft" ||
                  application.status === "needs_info") && (
                  <>
                    <input
                      type="file"
                      accept="application/pdf,image/jpeg,image/png"
                      onChange={(event) => {
                        const file = event.target.files?.[0];
                        if (file) void upload(type, file);
                      }}
                    />
                    {uploadState && (
                      <button type="button" onClick={() => void attach(type)}>
                        بررسی اسکن و اتصال ({uploadState.status})
                      </button>
                    )}
                  </>
                )}
            </article>
          );
        })}
      </div>
      {(application.status === "draft" ||
        application.status === "needs_info") && (
        <button type="button" onClick={() => void submit()}>
          پذیرش قرارداد نسخه‌دار و ارسال
        </button>
      )}
      {workspaces
        .filter(
          ({ seller }) =>
            seller.status === "suspended" ||
            seller.status === "revalidation_due",
        )
        .map(({ seller }) => (
          <article className="seller-appeal" key={seller.id}>
            <strong>اعتراض به وضعیت {seller.display_name}</strong>
            <textarea
              value={appealReason}
              onChange={(event) => setAppealReason(event.target.value)}
              placeholder="دلیل، اقدام اصلاحی و شواهد تازه را شرح دهید"
            />
            <button type="button" onClick={() => void appealSeller(seller.id)}>
              ثبت اعتراض مستقل
            </button>
          </article>
        ))}
      {appeals.length > 0 && (
        <div className="seller-documents">
          {appeals.map((appeal) => (
            <article key={appeal.id}>
              <strong>اعتراض · {appeal.status}</strong>
              <small>{appeal.reason}</small>
              {appeal.decision && <p>{appeal.decision}</p>}
            </article>
          ))}
        </div>
      )}
      <p aria-live="polite">{message}</p>
    </section>
  );
}
