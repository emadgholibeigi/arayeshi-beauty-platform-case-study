import Link from "next/link";
import { notFound } from "next/navigation";

import { CatalogNav } from "../../../components/catalog-nav";
import { marketplaceGet, type PublicSeller } from "../../../lib/marketplace";

export const dynamic = "force-dynamic";

export default async function SellerPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const seller = await marketplaceGet<PublicSeller>(
    `/marketplace/sellers/${slug}/`,
  );
  if (!seller) notFound();
  return (
    <main className="catalog-page seller-public-page">
      <CatalogNav />
      <header className="search-hero">
        <span>VERIFIED SELLER PROFILE</span>
        <h1>{seller.display_name}</h1>
        <p>
          فروشنده تأییدشده پلتفرم · کشور ثبت {seller.registration_country} · از{" "}
          {new Date(seller.approved_at).toLocaleDateString("fa-IR")}
        </p>
      </header>
      <section className="catalog-kpi-grid">
        <article>
          <span>آفر فعال</span>
          <strong>{seller.active_offer_count.toLocaleString("fa-IR")}</strong>
        </article>
        <article>
          <span>امتیاز اصالت</span>
          <strong>
            {Number(seller.authenticity_score).toLocaleString("fa-IR")}
          </strong>
        </article>
        <article>
          <span>امتیاز خدمت</span>
          <strong>
            {Number(seller.service_score).toLocaleString("fa-IR")}
          </strong>
        </article>
      </section>
      <section className="offer-empty">
        <strong>حریم خصوصی و راستی‌آزمایی</strong>
        <p>
          وضعیت تأیید و امتیازها عمومی‌اند؛ اسناد KYB، اطلاعات بانکی و نشانی
          انبار هیچ‌گاه در پروفایل عمومی نمایش داده نمی‌شوند.
        </p>
        <Link href="/search?in_stock=true">مشاهده کالاهای موجود</Link>
      </section>
    </main>
  );
}
