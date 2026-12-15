import { getConsoleApi } from "../../../../lib/server-api";

type SellerOrders = {
  results: Array<{
    public_number: string;
    status: string;
    currency: string;
    totals: { total_minor: number };
    seller_orders: Array<{
      public_number: string;
      status: string;
      seller: { id: string; name: string };
      totals: { total_minor: number };
      dispatch_due_at: string;
      lines: Array<{
        id: string;
        quantity: number;
        product: { product_name: string; sku_name: string };
      }>;
      timeline: Array<{ to: string; reason: string; occurred_at: string }>;
    }>;
  }>;
};

export default async function CommerceOrdersPage() {
  const seller = await getConsoleApi<SellerOrders>("/commerce/seller/orders/");
  if (!seller)
    return (
      <section className="catalog-console-empty">
        <h1>سفارش فروشنده در دسترس نیست.</h1>
        <p>عضویت فعال seller و scope صحیح لازم است.</p>
      </section>
    );
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">SELLER ORDER INBOX</span>
          <h1>سفارش‌های قابل اجرا</h1>
          <p>فقط زیرسفارش همین فروشنده و حداقل داده لازم نمایش داده می‌شود.</p>
        </div>
        <span className="badge good">{seller.results.length} سفارش</span>
      </header>
      <section className="marketplace-queue">
        {seller.results
          .flatMap((order) => order.seller_orders)
          .map((item) => (
            <article key={item.public_number}>
              <div className="queue-heading">
                <div>
                  <code>{item.public_number}</code>
                  <h2>{item.seller.name}</h2>
                  <small>
                    مهلت تحویل به عملیات:{" "}
                    {new Date(item.dispatch_due_at).toLocaleString("fa-IR")}
                  </small>
                </div>
                <span className="badge">{item.status}</span>
              </div>
              <div className="document-strip">
                {item.lines.map((line) => (
                  <div key={line.id}>
                    <strong>{line.product.product_name}</strong>
                    <small>
                      {line.product.sku_name} · تعداد{" "}
                      {line.quantity.toLocaleString("fa-IR")}
                    </small>
                  </div>
                ))}
              </div>
              <div className="phase-boundary">
                <strong>مرز فاز ۵</strong>
                <p>
                  پذیرش، بسته‌بندی، label و tracking فعال‌اند؛ ثبت
                  وضعیت ساختگی انجام نمی‌شود.
                </p>
              </div>
            </article>
          ))}
      </section>
    </>
  );
}
