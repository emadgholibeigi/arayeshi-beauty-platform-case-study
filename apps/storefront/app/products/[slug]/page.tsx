import type { Metadata } from "next";
import Link from "next/link";
import { notFound } from "next/navigation";

import { CatalogNav } from "../../../components/catalog-nav";
import { AddToCart } from "../../../components/add-to-cart";
import { ProductDiscoveryActions } from "../../../components/product-discovery-actions";
import { ProductEngagement } from "../../../components/product-engagement";
import { ShareProduct } from "../../../components/share-product";
import { catalogGet, type CatalogProduct } from "../../../lib/catalog";
import {
  formatMinor,
  marketplaceGet,
  type ProductOffers,
} from "../../../lib/marketplace";
import {
  engagementGet,
  type QuestionFeed,
  type ReviewFeed,
  type VisualOptionsFeed,
} from "../../../lib/engagement";

export const dynamic = "force-dynamic";

export async function generateMetadata({
  params,
}: {
  params: Promise<{ slug: string }>;
}): Promise<Metadata> {
  const { slug } = await params;
  const product = await catalogGet<CatalogProduct>(
    `/catalog/products/${slug}/`,
  );
  if (!product) return {};
  const description = text(product.description).slice(0, 170);
  return {
    title: `${product.name} | ${product.brand.name_fa || product.brand.name}`,
    description,
    alternates: {
      canonical: `/products/${product.slug}`,
      languages: { "fa-IR": `/products/${product.slug}` },
    },
    openGraph: {
      title: product.name,
      description,
      type: "website",
      images: product.media[0]?.url
        ? [{ url: product.media[0].url, alt: product.media[0].alt }]
        : [],
    },
  };
}

function text(value: { fa?: string; en?: string } | undefined) {
  return value?.fa || value?.en || "—";
}

function fact(value: unknown): string {
  if (value === null || value === undefined || value === "") return "ثبت نشده";
  if (Array.isArray(value)) return value.map(fact).join("، ");
  if (typeof value === "object") {
    const item = value as Record<string, unknown>;
    return [item.value, item.unit, item.label].filter(Boolean).map(fact).join(" ") ||
      JSON.stringify(value);
  }
  if (value === "not_stated") return "در منبع ثبت نشده";
  return String(value).replaceAll("_", " ");
}

export default async function ProductPage({
  params,
}: {
  params: Promise<{ slug: string }>;
}) {
  const { slug } = await params;
  const [product, offerData, reviewData, questionData, visualData] =
    await Promise.all([
      catalogGet<CatalogProduct>("/catalog/products/" + slug + "/"),
      marketplaceGet<ProductOffers>(`/catalog/products/${slug}/offers/`),
      engagementGet<ReviewFeed>(`/engagement/products/${slug}/reviews/`),
      engagementGet<QuestionFeed>(`/engagement/products/${slug}/questions/`),
      engagementGet<VisualOptionsFeed>(
        `/engagement/products/${slug}/visual-options/`,
      ),
    ]);
  if (!product) notFound();
  const schema = {
    "@context": "https://schema.org",
    "@type": "Product",
    name: product.name,
    description: text(product.description),
    image: product.media.map((item) => item.url),
    brand: {
      "@type": "Brand",
      name: product.brand.name_fa || product.brand.name,
    },
    category: product.category.name,
    sku: product.skus[0]?.code,
    ...(offerData?.offers.some((offer) => offer.purchaseable)
      ? {
          offers: {
            "@type": "AggregateOffer",
            offerCount: offerData.offers.filter((offer) => offer.purchaseable)
              .length,
            lowPrice: Math.min(
              ...offerData.offers
                .filter((offer) => offer.purchaseable && offer.price)
                .map((offer) => offer.price?.final_minor ?? Number.MAX_VALUE),
            ),
            priceCurrency:
              offerData.offers.find((offer) => offer.purchaseable)?.price
                ?.currency || "IRR",
          },
        }
      : {}),
  };
  const breadcrumb = {
    "@context": "https://schema.org",
    "@type": "BreadcrumbList",
    itemListElement: [
      { "@type": "ListItem", position: 1, name: "کاتالوگ", item: "/catalog" },
      {
        "@type": "ListItem",
        position: 2,
        name: product.category.name,
        item: `/categories/${product.category.slug}`,
      },
      {
        "@type": "ListItem",
        position: 3,
        name: product.name,
        item: `/products/${product.slug}`,
      },
    ],
  };
  return (
    <main className="catalog-page">
      <CatalogNav />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(schema) }}
      />
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(breadcrumb) }}
      />
      {product.recalls.length > 0 && (
        <section className="recall-banner" role="alert">
          <strong>هشدار ایمنی / Recall</strong>
          {product.recalls.map((recall) => (
            <p key={recall.reference}>
              {recall.title}: {recall.consumer_action} —{" "}
              <a href={recall.source_url}>منبع مرجع</a>
            </p>
          ))}
        </section>
      )}
      {product.attributes.data_quality ===
        "community_open_data_unverified_against_current_packaging" && (
        <section className="recall-banner" role="note">
          <strong>داده بازِ مشارکتی</strong>
          <p>
            این رکورد از داده عمومی Open Beauty Facts آمده و پروفایل رسمی برند
            محسوب نمی‌شود. پیش از مصرف، نام، ترکیبات و هشدارهای روی بسته‌بندی
            فعلی را ملاک قرار دهید.
          </p>
        </section>
      )}
      <section className="product-detail-hero">
        <div
          className="product-gallery"
          style={{
            backgroundColor: product.media[0]?.dominant_color || "#eee4e9",
            backgroundImage: product.media[0]
              ? "url(" + product.media[0].url + ")"
              : undefined,
          }}
          role="img"
          aria-label={product.media[0]?.alt || product.name}
        >
          <span>{product.media[0]?.attribution}</span>
        </div>
        <div className="product-intro">
          <Link href={"/brands/" + product.brand.slug}>
            {product.brand.name_fa || product.brand.name}
          </Link>
          <h1>{product.name}</h1>
          <p>{text(product.description)}</p>
          <div className="proof-row">
            <span>نسخه {product.revision}</span>
            <span>{product.coverage_level}</span>
            <span>{product.lifecycle}</span>
          </div>
          <div className="availability-card">
            <strong>
              {product.availability === "recalled"
                ? "عرضه متوقف"
                : offerData?.selected_offer_id
                  ? "موجود نزد فروشنده تأییدشده"
                  : "کاتالوگ مرجع"}
            </strong>
            <p>
              {offerData?.selected_offer_id
                ? "قیمت، موجودی و زمان ثبت منبع به‌صورت زنده کنترل شده‌اند."
                : "هنوز آفر تازه و قابل خریدی برای این کالا ثبت نشده است."}
            </p>
          </div>
          <ShareProduct title={product.name} />
          <ProductDiscoveryActions
            slug={product.slug}
            category={product.category.slug}
          />
        </div>
      </section>
      <section className="detail-section offer-section" id="offers">
        <div className="catalog-heading">
          <div>
            <span>VERIFIED MARKETPLACE OFFERS</span>
            <h2>قیمت و موجودی فروشنده‌ها</h2>
          </div>
          <small>انتخاب پیشنهادی توضیح‌پذیر است و اسپانسر پنهان ندارد.</small>
        </div>
        {offerData?.offers.length ? (
          <div className="offer-grid">
            {offerData.offers.map((offer) => (
              <article
                className={
                  offer.id === offerData.selected_offer_id
                    ? "offer-card selected"
                    : "offer-card"
                }
                key={offer.id}
              >
                <div className="offer-heading">
                  <div>
                    {offer.id === offerData.selected_offer_id && (
                      <span>پیشنهاد منتخب</span>
                    )}
                    <Link href={`/sellers/${offer.seller.slug}`}>
                      {offer.seller.display_name}
                    </Link>
                  </div>
                  <b
                    className={offer.purchaseable ? "stock-live" : "stock-off"}
                  >
                    {offer.purchaseable
                      ? `${offer.available.toLocaleString("fa-IR")} موجود`
                      : "غیرقابل خرید"}
                  </b>
                </div>
                {offer.price ? (
                  <div className="offer-price">
                    <strong>
                      {formatMinor(
                        offer.price.final_minor,
                        offer.price.currency,
                      )}
                    </strong>
                    {offer.price.list_minor > offer.price.sale_minor && (
                      <del>
                        {formatMinor(
                          offer.price.list_minor,
                          offer.price.currency,
                        )}
                      </del>
                    )}
                    <small>مالیات لحاظ‌شده: {offer.price.tax_minor}</small>
                  </div>
                ) : (
                  <p>قیمت معتبر در دسترس نیست.</p>
                )}
                <dl className="offer-facts">
                  <div>
                    <dt>ارسال</dt>
                    <dd>حداکثر {offer.lead_time_hours} ساعت</dd>
                  </div>
                  <div>
                    <dt>اصالت</dt>
                    <dd>{offer.authenticity_policy}</dd>
                  </div>
                  <div>
                    <dt>بازگشت</dt>
                    <dd>{offer.return_policy}</dd>
                  </div>
                  <div>
                    <dt>آخرین موجودی</dt>
                    <dd>
                      {offer.inventory_updated_at
                        ? new Date(offer.inventory_updated_at).toLocaleString(
                            "fa-IR",
                          )
                        : "ناموجود"}
                    </dd>
                  </div>
                </dl>
                <p className="selection-note">{offer.selection_explanation}</p>
                {!offer.purchaseable &&
                  offer.unavailable_reasons.length > 0 && (
                    <small className="offer-reasons">
                      کنترل‌های مانع: {offer.unavailable_reasons.join(" · ")}
                    </small>
                  )}
                <AddToCart offerId={offer.id} disabled={!offer.purchaseable} />
              </article>
            ))}
          </div>
        ) : (
          <div className="offer-empty">
            <strong>هنوز فروشنده‌ای آفر معتبر ثبت نکرده است.</strong>
            <p>
              می‌توانید کالا را ذخیره کنید تا بعداً از موجودشدن آن باخبر شوید.
            </p>
          </div>
        )}
      </section>
      <section className="truth-grid">
        <article>
          <span>HOW TO USE</span>
          <h2>روش مصرف رسمی</h2>
          <p>{text(product.usage)}</p>
        </article>
        <article>
          <span>WARNINGS</span>
          <h2>هشدارها</h2>
          <p>{text(product.warnings)}</p>
        </article>
      </section>
      <section className="detail-section">
        <div className="catalog-heading">
          <div>
            <span>MARKET-AWARE FORMULA</span>
            <h2>ترکیبات اعلام‌شده</h2>
          </div>
        </div>
        <p className="formula-notice">{product.formula_notice}</p>
        {!product.formulas.length && product.ingredient_text && (
          <div className="formula-card">
            <div>
              <strong>فهرست خام ثبت‌شده در منبع</strong>
              <small>هنوز به واژگان INCI ساخت‌یافته تبدیل و بازبینی نشده است.</small>
            </div>
            <p dir="auto">{product.ingredient_text}</p>
          </div>
        )}
        {product.formulas.map((formula) => (
          <div className="formula-card" key={formula.id}>
            <div>
              <strong>نسخه {formula.version}</strong>
              <a href={formula.source_url}>منبع: {formula.source}</a>
            </div>
            <ol>
              {formula.ingredients.map((ingredient) => (
                <li key={formula.id + "-" + ingredient.position}>
                  <strong>{ingredient.inci}</strong>
                  <span>{ingredient.name_fa}</span>
                  <small>{ingredient.functions.join(" · ")}</small>
                </li>
              ))}
            </ol>
          </div>
        ))}
      </section>
      <section className="detail-section">
        <h2>مشخصات ثبت‌شده</h2>
        <dl className="offer-facts">
          {Object.entries(product.attributes)
            .filter(([key]) => !["source_record_url", "data_quality"].includes(key))
            .map(([key, value]) => (
              <div key={key}>
                <dt>{key.replaceAll("_", " ")}</dt>
                <dd>{fact(value)}</dd>
              </div>
            ))}
        </dl>
      </section>
      <section className="detail-section">
        <h2>ادعاهای رسمی</h2>
        <div className="claim-list">
          {product.claims.map((claim) => (
            <article key={claim.kind + "-" + claim.source_url}>
              <span>{claim.kind}</span>
              <p>{claim.text}</p>
              <a href={claim.source_url}>مشاهده منبع · {claim.source}</a>
            </article>
          ))}
        </div>
      </section>
      <section className="detail-section">
        <h2>SKU و واریانت</h2>
        <div className="sku-list">
          {product.skus.map((sku) => (
            <article key={sku.id}>
              <span className="shade-dot" />
              <div>
                <strong>{sku.name}</strong>
                <small>
                  {sku.code} · {sku.quantity.value} {sku.quantity.unit} ·{" "}
                  {sku.market}
                </small>
              </div>
            </article>
          ))}
        </div>
      </section>
      <ProductEngagement
        slug={product.slug}
        reviews={reviewData ?? { results: [], summary: null }}
        questions={questionData ?? { results: [] }}
        visual={
          visualData ?? {
            results: [],
            processing_default: "on_device",
            beautification_enabled: false,
            disclaimer: "",
            camera_alternative: "انتخاب دستی رنگ و SKU در دسترس است.",
          }
        }
      />
      <section className="source-panel">
        <h2>ردپای منابع</h2>
        {product.sources.map((source) => (
          <a
            href={source.url}
            target="_blank"
            rel="noreferrer"
            key={source.url}
          >
            <strong>{source.publisher || source.name}</strong>
            <span>
              {source.market || "GLOBAL"} · {source.locale} ·{" "}
              {new Date(source.observed_at).toLocaleDateString("fa-IR")}
            </span>
            {source.snapshot_sha256 && (
              <code>{source.snapshot_sha256.slice(0, 16)}…</code>
            )}
            {source.license_code && (
              <small>
                مجوز داده: {source.license_code}
                {source.attribution_required ? " · انتساب الزامی" : ""}
              </small>
            )}
          </a>
        ))}
        <Link href="/open-data">جزئیات منابع باز، مجوز و روش جمع‌آوری</Link>
      </section>
    </main>
  );
}
