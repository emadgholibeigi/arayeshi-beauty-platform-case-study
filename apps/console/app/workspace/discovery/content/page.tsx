import { JsonCreateForm } from "../../../../components/catalog-actions";
import { ContentRevisionActions } from "../../../../components/discovery-actions";
import { getConsoleApi } from "../../../../lib/server-api";

type Entry = {
  id: string;
  slug: string;
  kind: string;
  locale: string;
  status: string;
  published_revision: string | null;
};
type Revision = {
  id: string;
  entry: string;
  title: string;
  state: string;
  revision_number: number;
  seo_title: string;
  content_hash: string;
  change_summary: string;
};

export default async function ContentPage() {
  const [entries, revisions] = await Promise.all([
    getConsoleApi<Entry[]>("/console/discovery/content/"),
    getConsoleApi<Revision[]>("/console/discovery/content/revisions/"),
  ]);
  const first = entries?.[0];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">EDITORIAL CMS</span>
          <h1>محتوا با نسخه و مالک.</h1>
          <p>
            SEO metadata، منبع، تاریخ بازبینی و knowledge eligibility همراه خود
            revision منتشر می‌شوند.
          </p>
        </div>
      </header>
      <section className="content-console-grid">
        <JsonCreateForm
          title="ساخت Content Entry"
          endpoint="/console/discovery/content/"
          initialValue={{
            slug: "new-guide",
            kind: "guide",
            locale: "fa-IR",
            audience: "public",
            next_review_at: null,
          }}
        />
        <JsonCreateForm
          title="ساخت Revision"
          endpoint="/console/discovery/content/revisions/"
          initialValue={{
            entry: first?.id ?? "ENTRY_UUID",
            title: "عنوان راهنما",
            excerpt: "خلاصه روشن و منبع‌دار",
            body: [{ type: "paragraph", text: "متن ساخت‌یافته" }],
            seo_title: "عنوان سئو",
            seo_description: "توضیح سئو تا ۱۸۰ نویسه",
            canonical_path: "/magazine/new-guide",
            schema_type: "Article",
            source_label: "منبع تحریریه",
            source_url: "",
            related_entities: [],
            knowledge_eligible: true,
            change_summary: "ایجاد راهنمای تازه",
          }}
        />
      </section>
      <section className="governance-table revision-list">
        {(revisions ?? []).map((item) => (
          <article key={item.id}>
            <div>
              <strong>{item.title}</strong>
              <span className="badge">
                r{item.revision_number} · {item.state}
              </span>
            </div>
            <p>{item.change_summary}</p>
            <code>{item.content_hash.slice(0, 18)}…</code>
            <ContentRevisionActions id={item.id} state={item.state} />
          </article>
        ))}
      </section>
    </>
  );
}
