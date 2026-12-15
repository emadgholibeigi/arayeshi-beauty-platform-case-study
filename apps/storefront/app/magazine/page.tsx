import Link from "next/link";

import { CatalogNav } from "../../components/catalog-nav";
import { discoveryGet, type PublicContent } from "../../lib/discovery";

export const dynamic = "force-dynamic";

export default async function MagazinePage() {
  const content = await discoveryGet<PublicContent[]>("/content/?locale=fa-IR");
  return (
    <main className="catalog-page magazine-page">
      <CatalogNav />
      <header className="magazine-hero">
        <span>EDITORIAL, WITH OWNERSHIP</span>
        <h1>راهنماهایی که تاریخ و منبع دارند.</h1>
        <p>
          ادعای برند، توضیح تحریریه و تجربه کاربر در اینجا با هم مخلوط نمی‌شوند.
        </p>
      </header>
      <section className="editorial-grid">
        {(content ?? []).map((item) => (
          <Link href={`/magazine/${item.slug}`} key={item.id}>
            <span>{item.kind}</span>
            <h2>{item.title}</h2>
            <p>{item.excerpt}</p>
            <small>
              نسخه {item.revision} ·{" "}
              {new Date(item.published_at).toLocaleDateString("fa-IR")}
            </small>
          </Link>
        ))}
      </section>
    </main>
  );
}
