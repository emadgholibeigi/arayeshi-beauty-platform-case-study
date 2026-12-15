"use client";

import Link from "next/link";
import { useEffect, useState } from "react";

import { CatalogNav } from "../../components/catalog-nav";
import {
  type Checkout,
  type Payment,
  type ShippingOptions,
  commerceRequest,
  ensureCart,
  formatCommerceMoney,
} from "../../lib/commerce-client";

type Document = {
  purpose: string;
  version: string;
  content_hash: string;
  url: string;
};

const initialAddress = {
  country_code: "IR",
  region_code: "TEH",
  city: "تهران",
  postal_code: "",
  line1: "",
  line2: "",
  recipient_name: "",
  phone: "",
};

export default function CheckoutPage() {
  const [address, setAddress] = useState(initialAddress);
  const [shipping, setShipping] = useState<ShippingOptions | null>(null);
  const [selections, setSelections] = useState<
    Record<string, { service_id: string }>
  >({});
  const [checkout, setCheckout] = useState<Checkout | null>(null);
  const [documents, setDocuments] = useState<Document[]>([]);
  const [accepted, setAccepted] = useState(false);
  const [payment, setPayment] = useState<Payment | null>(null);
  const [message, setMessage] = useState("");

  useEffect(() => {
    void ensureCart().catch(() =>
      setMessage("برای checkout ابتدا یک آفر به سبد اضافه کنید."),
    );
    void commerceRequest<{ documents: Document[] }>(
      "/commerce/checkout-documents/",
    )
      .then((result) => setDocuments(result.documents))
      .catch(() => setMessage("اسناد حقوقی checkout در دسترس نیست."));
  }, []);

  function update(field: keyof typeof initialAddress, value: string) {
    setAddress((current) => ({ ...current, [field]: value }));
  }

  async function loadShipping() {
    setMessage("");
    try {
      const result = await commerceRequest<ShippingOptions>(
        "/commerce/cart/shipping-options/",
        { method: "POST", body: JSON.stringify({ address }) },
      );
      setShipping(result);
      setSelections(
        Object.fromEntries(
          result.sellers.map((seller) => [
            seller.seller_id,
            { service_id: seller.rates[0]?.service_id ?? "" },
          ]),
        ),
      );
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "روش ارسال یافت نشد.",
      );
    }
  }

  async function createQuote() {
    try {
      const result = await commerceRequest<Checkout>("/commerce/checkouts/", {
        method: "POST",
        headers: { "Idempotency-Key": crypto.randomUUID() },
        body: JSON.stringify({
          address,
          shipping_selections: selections,
          age_confirmed: true,
          accept_changes: true,
        }),
      });
      setCheckout(result);
      setMessage("موجودی و قیمت تا زمان نمایش‌داده‌شده رزرو شد.");
    } catch (reason) {
      setMessage(
        reason instanceof Error
          ? reason.message
          : "ساخت مبلغ نهایی ناموفق بود.",
      );
    }
  }

  async function pay() {
    if (!checkout || !accepted) return;
    try {
      await commerceRequest(`/commerce/checkouts/${checkout.id}/confirm/`, {
        method: "POST",
        body: JSON.stringify({ accepted_documents: documents }),
      });
      const intent = await commerceRequest<Payment>(
        `/commerce/checkouts/${checkout.id}/payments/`,
        {
          method: "POST",
          headers: { "Idempotency-Key": crypto.randomUUID() },
          body: JSON.stringify({ provider: "sandbox" }),
        },
      );
      setPayment(intent);
      setMessage(
        "درگاه آزمایشی آماده است؛ در تولید redirect به درگاه واقعی انجام می‌شود.",
      );
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "ایجاد پرداخت ناموفق بود.",
      );
    }
  }

  async function completeSandbox(outcome: "captured" | "failed") {
    const token = payment?.attempt?.redirect_url?.split("token=")[1];
    if (!token) return;
    try {
      const result = await commerceRequest<Payment>(
        "/commerce/payments/sandbox/complete/",
        {
          method: "POST",
          body: JSON.stringify({ attempt_token: token, outcome }),
        },
      );
      setPayment(result);
      setMessage(
        result.status === "captured"
          ? "پرداخت تأیید و سفارش تشکیل شد."
          : "پرداخت ناموفق بود؛ موجودی آزاد شد.",
      );
    } catch (reason) {
      setMessage(
        reason instanceof Error ? reason.message : "نتیجه پرداخت دریافت نشد.",
      );
    }
  }

  return (
    <main className="catalog-page commerce-page">
      <CatalogNav />
      <header className="commerce-hero">
        <div>
          <span className="eyebrow">SECURE CHECKOUT</span>
          <h1>تکمیل خرید</h1>
        </div>
        <div className="checkout-steps">
          <b>۱ آدرس</b>
          <b>۲ ارسال</b>
          <b>۳ بازبینی</b>
          <b>۴ پرداخت</b>
        </div>
      </header>
      {message && (
        <p className="commerce-notice" role="status">
          {message}
        </p>
      )}
      <section className="checkout-panel">
        <div className="checkout-section">
          <span>01 · DELIVERY ADDRESS</span>
          <h2>گیرنده و نشانی</h2>
          <div className="address-grid">
            <label>
              نام گیرنده
              <input
                value={address.recipient_name}
                onChange={(event) =>
                  update("recipient_name", event.target.value)
                }
              />
            </label>
            <label>
              شماره تماس
              <input
                value={address.phone}
                onChange={(event) => update("phone", event.target.value)}
              />
            </label>
            <label>
              شهر
              <input
                value={address.city}
                onChange={(event) => update("city", event.target.value)}
              />
            </label>
            <label>
              کد پستی
              <input
                value={address.postal_code}
                onChange={(event) => update("postal_code", event.target.value)}
              />
            </label>
            <label className="wide">
              نشانی
              <input
                value={address.line1}
                onChange={(event) => update("line1", event.target.value)}
              />
            </label>
          </div>
          <button onClick={() => void loadShipping()} type="button">
            بررسی محدوده و روش ارسال
          </button>
        </div>
        {shipping && (
          <div className="checkout-section">
            <span>02 · SPLIT SHIPPING</span>
            <h2>{shipping.zone.name}</h2>
            {shipping.sellers.map((seller) => (
              <fieldset key={seller.seller_id}>
                <legend>{seller.seller_name}</legend>
                {seller.rates.map((rate) => (
                  <label className="shipping-choice" key={rate.service_id}>
                    <input
                      checked={
                        selections[seller.seller_id]?.service_id ===
                        rate.service_id
                      }
                      name={`shipping-${seller.seller_id}`}
                      onChange={() =>
                        setSelections((current) => ({
                          ...current,
                          [seller.seller_id]: { service_id: rate.service_id },
                        }))
                      }
                      type="radio"
                    />
                    <span>
                      <strong>{rate.name}</strong>
                      <small>
                        {rate.minimum_hours} تا {rate.maximum_hours} ساعت
                      </small>
                    </span>
                    <b>{formatCommerceMoney(rate.amount_minor)}</b>
                  </label>
                ))}
              </fieldset>
            ))}
            <button onClick={() => void createQuote()} type="button">
              رزرو موجودی و محاسبه قطعی
            </button>
          </div>
        )}
        {checkout && (
          <div className="checkout-section total-review">
            <span>03 · REPRODUCIBLE TOTAL</span>
            <h2>خلاصه نهایی</h2>
            <dl>
              <div>
                <dt>جمع کالا</dt>
                <dd>{formatCommerceMoney(checkout.totals.subtotal_minor)}</dd>
              </div>
              <div>
                <dt>تخفیف</dt>
                <dd>
                  −{" "}
                  {formatCommerceMoney(
                    checkout.totals.item_discount_minor +
                      checkout.totals.order_discount_minor,
                  )}
                </dd>
              </div>
              <div>
                <dt>ارسال</dt>
                <dd>
                  {formatCommerceMoney(
                    checkout.totals.shipping_minor -
                      checkout.totals.shipping_discount_minor,
                  )}
                </dd>
              </div>
              <div>
                <dt>مالیات</dt>
                <dd>{formatCommerceMoney(checkout.totals.tax_minor)}</dd>
              </div>
              <div className="grand">
                <dt>مبلغ پرداخت</dt>
                <dd>{formatCommerceMoney(checkout.totals.total_minor)}</dd>
              </div>
            </dl>
            <p>
              اعتبار رزرو تا{" "}
              {new Date(checkout.expires_at).toLocaleTimeString("fa-IR")} است.
            </p>
            <label className="consent-check">
              <input
                checked={accepted}
                onChange={(event) => setAccepted(event.target.checked)}
                type="checkbox"
              />
              <span>
                نسخه جاری شرایط فروش، حریم خصوصی و سیاست بازگشت را خواندم و
                می‌پذیرم.
              </span>
            </label>
            <button
              disabled={!accepted || !!payment}
              onClick={() => void pay()}
              type="button"
            >
              ایجاد پرداخت امن
            </button>
          </div>
        )}
        {payment && (
          <div className="checkout-section payment-state">
            <span>04 · PAYMENT ADAPTER</span>
            <h2>وضعیت: {payment.status}</h2>
            {payment.status === "pending" && (
              <div className="sandbox-actions">
                <button
                  onClick={() => void completeSandbox("captured")}
                  type="button"
                >
                  شبیه‌سازی پرداخت موفق
                </button>
                <button
                  className="secondary"
                  onClick={() => void completeSandbox("failed")}
                  type="button"
                >
                  شبیه‌سازی پرداخت ناموفق
                </button>
              </div>
            )}
            {payment.order_public_number && (
              <Link
                className="primary-action"
                href={`/orders/${payment.order_public_number}`}
              >
                مشاهده سفارش و timeline
              </Link>
            )}
          </div>
        )}
      </section>
    </main>
  );
}
