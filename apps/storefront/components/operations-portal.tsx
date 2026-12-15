"use client";

import Link from "next/link";
import { FormEvent, useEffect, useRef, useState } from "react";

import {
  AssistantAnswer,
  SourcingRequest,
  SupportTicket,
  assistant,
  createSourcing,
  createTicket,
} from "../lib/operations-client";

type Mode = "assistant" | "requests" | "support" | "returns" | "loyalty";

const copy = {
  assistant: [
    "BEAUTY GUIDE · PHASE 8",
    "راهنمای مستند زیبایی",
    "پاسخ از محتوای منتشرشده، با منبع و کنترل ایمنی.",
  ],
  requests: [
    "SOURCING REQUEST · PHASE 7",
    "محصول یا برند را درخواست کن",
    "درخواست مشابه پیدا می‌شود، رأی می‌گیرد و مرحله‌به‌مرحله قابل پیگیری است.",
  ],
  support: [
    "OMNICHANNEL CARE · PHASE 7",
    "مرکز پشتیبانی",
    "یک پرونده امن برای سفارش، پرداخت، اصالت، محصول یا حریم خصوصی.",
  ],
  returns: [
    "RETURNS · PHASE 6",
    "مرجوعی شفاف",
    "اهلیت، بازرسی، بازپرداخت و timeline عمومی بدون ابهام.",
  ],
  loyalty: [
    "LOYALTY · PHASE 9",
    "ارزش و امتیاز من",
    "دفترکل امتیاز immutable؛ کسب، مصرف، انقضا و برگشت قابل پیگیری.",
  ],
} as const;

function isExpiredConversationError(cause: unknown) {
  return (
    typeof cause === "object" &&
    cause !== null &&
    "status" in cause &&
    cause.status === 404
  );
}

export function OperationsPortal({ mode }: { mode: Mode }) {
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");
  const [turns, setTurns] = useState<
    Array<{ question: string; response: AssistantAnswer }>
  >([]);
  const [request, setRequest] = useState<SourcingRequest | null>(null);
  const [ticket, setTicket] = useState<SupportTicket | null>(null);
  const session = useRef("");
  const conversation = useRef("");
  const [eyebrow, title, description] = copy[mode];

  useEffect(() => {
    if (mode !== "assistant") return;
    const storedSession = sessionStorage.getItem("arayeshi.assistant.session");
    const storedConversation = sessionStorage.getItem(
      "arayeshi.assistant.conversation",
    );
    session.current =
      storedSession || `web-assistant-${crypto.randomUUID()}`;
    conversation.current = storedConversation || "";
    if (!storedSession)
      sessionStorage.setItem("arayeshi.assistant.session", session.current);
  }, [mode]);

  async function askQuestion(question: string) {
    const clean = question.trim();
    if (!clean || busy) return;
    setBusy(true);
    setError("");
    try {
      if (!session.current) {
        session.current = `web-assistant-${crypto.randomUUID()}`;
        sessionStorage.setItem("arayeshi.assistant.session", session.current);
      }
      let response: AssistantAnswer;
      try {
        response = await assistant(
          clean,
          session.current,
          conversation.current || undefined,
        );
      } catch (cause) {
        if (!conversation.current || !isExpiredConversationError(cause)) throw cause;
        conversation.current = "";
        sessionStorage.removeItem("arayeshi.assistant.conversation");
        response = await assistant(clean, session.current);
      }
      conversation.current = response.conversation_id;
      sessionStorage.setItem(
        "arayeshi.assistant.conversation",
        response.conversation_id,
      );
      setTurns((current) => [...current, { question: clean, response }]);
    } catch (cause) {
      setError(
        cause instanceof Error
          ? cause.message
          : "ارتباط با راهنمای هوشمند برقرار نشد. دوباره تلاش کنید.",
      );
    } finally {
      setBusy(false);
    }
  }

  async function submit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formElement = event.currentTarget;
    const form = new FormData(formElement);
    if (mode === "assistant") {
      await askQuestion(String(form.get("question")));
      formElement.reset();
      return;
    }
    setBusy(true);
    setError("");
    try {
      if (mode === "requests") {
        setRequest(
          await createSourcing({
            request_type: form.get("request_type"),
            name: form.get("name"),
            brand_name: form.get("brand_name"),
            market: "IR",
            visibility: "private",
            details: { note: form.get("note") },
          }),
        );
      } else if (mode === "support") {
        setTicket(
          await createTicket({
            category: form.get("category"),
            severity: form.get("severity"),
            subject: form.get("subject"),
            message: form.get("message"),
            channel: "in_app",
          }),
        );
      }
    } catch (cause) {
      setError(
        cause instanceof Error
          ? cause.message
          : "درخواست انجام نشد؛ ابتدا وارد حساب شوید.",
      );
    } finally {
      setBusy(false);
    }
  }

  return (
    <main className="operations-page">
      <nav className="nav">
        <Link className="brand" href="/">
          آرایشی
        </Link>
        <Link href="/account">حساب من</Link>
      </nav>
      <header className="operations-hero">
        <span className="eyebrow">{eyebrow}</span>
        <h1>{title}</h1>
        <p>{description}</p>
      </header>
      <nav className="operations-tabs" aria-label="خدمات پس از خرید">
        <Link href="/assistant">راهنمای هوشمند</Link>
        <Link href="/requests">درخواست کالا</Link>
        <Link href="/support">پشتیبانی</Link>
        <Link href="/returns">مرجوعی</Link>
        <Link href="/loyalty">وفاداری</Link>
      </nav>
      {mode === "assistant" && (
        <section className="assistant-shell">
          <div className="assistant-statusbar">
            <span className="assistant-online">● آرا آنلاین است</span>
            <span>مشاوره پوست، مو و انتخاب محصول</span>
            <span>متصل به کاتالوگ و موجودی فروشگاه</span>
          </div>
          <div className="assistant-conversation" aria-live="polite">
            {turns.length === 0 && (
              <article className="assistant-welcome">
                <span className="assistant-avatar">آ</span>
                <div>
                  <h2>سلام، چطور می‌توانم راهنمایی‌تان کنم؟</h2>
                  <p>
                    من آرا هستم. هر طور راحتی درباره پوست، مو یا محصولی که دنبالش
                    هستی با من حرف بزن؛ لازم نیست سؤال را رسمی بنویسی.
                  </p>
                </div>
              </article>
            )}
            {turns.map((turn) => (
              <div className="assistant-turn" key={turn.response.message_id}>
                <p className="assistant-user-message">{turn.question}</p>
                <article className="assistant-answer">
                  <header>
                    <span className="assistant-avatar">آ</span>
                    <div>
                      <strong>آرا</strong>
                      <small>
                        {turn.response.safety_label === "medical_escalation"
                          ? "راهنمای ایمنی فوری"
                          : "مشاور مراقبت و زیبایی"}
                      </small>
                    </div>
                  </header>
                  <p className="assistant-answer-text">
                    {turn.response.answer}
                  </p>
                  {turn.response.consultation &&
                    turn.response.consultation.progress > 0 && (
                    <div className="assistant-consultation">
                      <p>
                        <strong>تا اینجا فهمیدم: </strong>
                        {turn.response.consultation.summary}
                      </p>
                    </div>
                  )}
                  {turn.response.products.length > 0 && (
                    <div className="assistant-products">
                      {turn.response.products.map((product) => (
                        <Link
                          className="assistant-product-card"
                          href={product.url}
                          key={product.id}
                        >
                          <small>
                            {product.brand} · {product.category}
                          </small>
                          <strong>{product.name}</strong>
                          <span
                            className={
                              product.available ? "stock-live" : "stock-off"
                            }
                          >
                            {product.available && product.price
                              ? `${product.price.final_minor.toLocaleString("fa-IR")} ${product.price.currency}`
                              : "فعلاً ناموجود"}
                          </span>
                        </Link>
                      ))}
                    </div>
                  )}
                  {turn.response.citations.length > 0 && (
                    <div className="assistant-proof-row">
                      <span className="proof-chip">بررسی‌شده با منبع</span>
                      <span className="proof-chip">
                        بدون پیشنهاد تبلیغاتی پنهان
                      </span>
                    </div>
                  )}
                  {turn.response.citations.length > 0 && (
                    <details className="assistant-sources">
                      <summary>
                        مشاهده{" "}
                        {turn.response.citations.length.toLocaleString("fa-IR")}{" "}
                        منبع
                      </summary>
                      {turn.response.citations.map((item) => (
                        <Link
                          key={`${item.url}-${item.revision}`}
                          href={item.url}
                        >
                          {item.title} · نسخه {item.revision}
                        </Link>
                      ))}
                    </details>
                  )}
                  {turn.response.requires_human && (
                    <Link className="assistant-human" href="/support">
                      ادامه با کارشناس انسانی
                    </Link>
                  )}
                  <div className="assistant-followups">
                    {turn.response.follow_up_questions.map((question) => (
                      <button
                        disabled={busy}
                        key={question}
                        onClick={() => void askQuestion(question)}
                        type="button"
                      >
                        {question}
                      </button>
                    ))}
                  </div>
                </article>
              </div>
            ))}
            {busy && (
              <p className="assistant-thinking">یک لحظه، دارم بررسی می‌کنم…</p>
            )}
          </div>
          {turns.length === 0 && (
            <div className="assistant-starters">
              {[
                "برای پوست چرب یک روتین ساده پیشنهاد بده",
                "محصولات لومرا را مقایسه کن",
                "قیمت و موجودی رژ لب Velvet Proof چقدر است؟",
                "چطور اصالت کالای آرایشی را بررسی کنم؟",
              ].map((question) => (
                <button
                  disabled={busy}
                  key={question}
                  onClick={() => void askQuestion(question)}
                  type="button"
                >
                  {question}
                </button>
              ))}
            </div>
          )}
          <form className="assistant-composer" onSubmit={submit}>
            <textarea
              aria-label="پیام به راهنمای هوشمند"
              name="question"
              required
              minLength={2}
              placeholder="مثلاً پوست من چرب و حساس است؛ یک روتین ساده می‌خواهم…"
            />
            <button disabled={busy}>{busy ? "…" : "ارسال"}</button>
            <small>
              راهنمای عمومی است و جای تشخیص پزشکی را نمی‌گیرد. اطلاعات تماس در
              پیام ذخیره نمی‌شود.
            </small>
          </form>
        </section>
      )}
      {mode === "requests" && (
        <section className="operations-grid">
          <form className="operations-form" onSubmit={submit}>
            <label>
              نوع درخواست
              <select name="request_type">
                <option value="product">محصول</option>
                <option value="brand">برند</option>
                <option value="variant">رنگ/واریانت</option>
                <option value="restock">موجودشدن</option>
              </select>
            </label>
            <label>
              نام دقیق
              <input name="name" required />
            </label>
            <label>
              برند
              <input name="brand_name" />
            </label>
            <label>
              توضیح
              <textarea name="note" />
            </label>
            <button disabled={busy}>ثبت و بررسی مشابه‌ها</button>
          </form>
          <article className="operations-result">
            <h2>رهگیری درخواست</h2>
            {request ? (
              <>
                <strong>{request.public_number}</strong>
                <p>
                  {request.name} · {request.status}
                </p>
                <span className="proof-chip">
                  {request.vote_count.toLocaleString("fa-IR")} رأی
                </span>
              </>
            ) : (
              <p>پس از ثبت، شماره عمومی و وضعیت مراحل را می‌بینید.</p>
            )}
          </article>
        </section>
      )}
      {mode === "support" && (
        <section className="operations-grid">
          <form className="operations-form" onSubmit={submit}>
            <label>
              موضوع
              <select name="category">
                <option value="order">سفارش</option>
                <option value="payment">پرداخت</option>
                <option value="shipping">ارسال</option>
                <option value="return">مرجوعی</option>
                <option value="authenticity">اصالت و ایمنی</option>
                <option value="privacy">حریم خصوصی</option>
              </select>
            </label>
            <label>
              فوریت
              <select name="severity">
                <option value="normal">عادی</option>
                <option value="high">بالا</option>
                <option value="urgent">فوری</option>
              </select>
            </label>
            <label>
              عنوان
              <input name="subject" required />
            </label>
            <label>
              پیام
              <textarea name="message" required />
            </label>
            <button disabled={busy}>ایجاد تیکت امن</button>
          </form>
          <article className="operations-result">
            <h2>SLA پرونده</h2>
            {ticket ? (
              <>
                <strong>{ticket.public_number}</strong>
                <p>
                  {ticket.subject} · {ticket.status}
                </p>
                <span className="proof-chip">
                  پاسخ تا{" "}
                  {new Date(ticket.first_response_due_at).toLocaleString(
                    "fa-IR",
                  )}
                </span>
              </>
            ) : (
              <p>
                کانال‌ها در یک پرونده ادغام و اطلاعات تماس در گزارش‌ها حذف
                می‌شود.
              </p>
            )}
          </article>
        </section>
      )}
      {(mode === "returns" || mode === "loyalty") && (
        <section className="operations-grid">
          <article className="operations-result">
            <h2>{mode === "returns" ? "مرجوعی‌های من" : "دفترکل امتیاز من"}</h2>
            <p>برای حفظ حریم خصوصی، جزئیات پس از ورود نمایش داده می‌شود.</p>
            <Link className="primary-action" href="/auth/login">
              ورود امن
            </Link>
          </article>
          <article>
            <h2>{mode === "returns" ? "مراحل" : "شفافیت"}</h2>
            <p>
              {mode === "returns"
                ? "درخواست ← اهلیت ← دریافت ← بازرسی ← بازپرداخت ← بسته‌شدن"
                : "هر تغییر امتیاز reason، reference، balance-after و زمان دارد و حذف‌پذیر نیست."}
            </p>
          </article>
        </section>
      )}
      {error && (
        <p className="operations-error" role="alert">
          {error}
        </p>
      )}
    </main>
  );
}
