import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { CatalogNav } from "../../../components/catalog-nav";
import { discoveryGet, type PublicContent } from "../../../lib/discovery";

export const dynamic = "force-dynamic";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const item = await discoveryGet<PublicContent>(`/content/${slug}/`);
  if (!item) return {};
  return {
    title: item.seo_title,
    description: item.seo_description,
    alternates: {
      canonical: item.canonical_path,
      languages: { "fa-IR": item.canonical_path },
    },
    openGraph: {
      title: item.seo_title,
      description: item.seo_description,
      type: "article",
    },
  };
}

function ContentBlock({ block }: { block: Record<string, unknown> }) {
  if (block.type === "steps" && Array.isArray(block.items)) {
    return (
      <ol>
        {block.items.map((item) => (
          <li key={String(item)}>{String(item)}</li>
        ))}
      </ol>
    );
  }
  if (block.type === "faq") {
    return (
      <details open>
        <summary>{String(block.question)}</summary>
        <p>{String(block.answer)}</p>
      </details>
    );
  }
  if (block.type === "definition") {
    return (
      <dl>
        <dt>{String(block.term)}</dt>
        <dd>{String(block.text)}</dd>
      </dl>
    );
  }
  return (
    <p
      className={
        block.type === "callout" ? `content-callout ${String(block.tone)}` : ""
      }
    >
      {String(block.text ?? "")}
    </p>
  );
}

export default async function ArticlePage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const item = await discoveryGet<PublicContent>(`/content/${slug}/`);
  if (!item) notFound();
  const schema = {
    "@context": "https://schema.org",
    "@type": item.schema_type,
    headline: item.title,
    description: item.excerpt,
    datePublished: item.published_at,
    inLanguage: item.locale,
    publisher: { "@type": "Organization", name: "آرایشی" },
  };
  return (
    <main className="catalog-page article-page">
      <CatalogNav />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
      />
      <article>
        <nav aria-label="مسیر صفحه">
          <Link href="/magazine">مجله و راهنما</Link> / {item.kind}
        </nav>
        <header>
          <span>
            {item.kind.toUpperCase()} · REVISION {item.revision}
          </span>
          <h1>{item.title}</h1>
          <p>{item.excerpt}</p>
        </header>
        <section className="article-body">
          {item.body.map((block, index) => (
            <ContentBlock block={block} key={index} />
          ))}
        </section>
        <footer>
          <strong>مالک و منبع محتوا</strong>
          {item.source_url ? (
            <a href={item.source_url}>{item.source_label}</a>
          ) : (
            <span>{item.source_label}</span>
          )}
          <small>
            انتشار: {new Date(item.published_at).toLocaleDateString("fa-IR")}
          </small>
        </footer>
      </article>
    </main>
  );
}
