import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

export const dynamic = "force-dynamic";

type KnowledgeArticle = {
  slug: string;
  title: string;
  locale: string;
  version: string | number;
  body: string;
  citations: Array<{ title?: string; url?: string } | string>;
};

async function article(slug: string): Promise<KnowledgeArticle | null> {
  const base = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";
  try {
    const response = await fetch(`${base}/operations/support/knowledge/`, {
      cache: "no-store",
    });
    if (!response.ok) return null;
    const payload = (await response.json()) as { results: KnowledgeArticle[] };
    return payload.results.find((item) => item.slug === slug) ?? null;
  } catch {
    return null;
  }
}

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const item = await article((await params).slug);
  return item
    ? {
        title: `${item.title} | دانشنامه آرایشی`,
        description: item.body.slice(0, 160),
      }
    : {};
}

export default async function KnowledgePage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const item = await article((await params).slug);
  if (!item) notFound();
  return (
    <main className="operations-page">
      <nav className="nav">
        <Link className="brand" href="/">
          آرایشی
        </Link>
        <Link href="/assistant">بازگشت به راهنمای هوشمند</Link>
      </nav>
      <header className="operations-hero">
        <span className="eyebrow">
          REVIEWED KNOWLEDGE · REVISION {item.version}
        </span>
        <h1>{item.title}</h1>
        <p>محتوای بازبینی‌شده مورد استفاده راهنمای هوشمند</p>
      </header>
      <article className="operations-result knowledge-article">
        <p>{item.body}</p>
        <div className="assistant-proof-row">
          <span className="proof-chip">زبان {item.locale}</span>
          <span className="proof-chip">نسخه {item.version}</span>
        </div>
        {item.citations.map((citation, index) =>
          typeof citation === "string" ? (
            <span key={`${citation}-${index}`}>{citation}</span>
          ) : citation.url ? (
            <a href={citation.url} key={`${citation.url}-${index}`}>
              {citation.title || citation.url}
            </a>
          ) : null,
        )}
      </article>
    </main>
  );
}
