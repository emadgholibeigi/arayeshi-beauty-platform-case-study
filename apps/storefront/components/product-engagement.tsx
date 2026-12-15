"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

import { api } from "../lib/api";
import type {
  QuestionFeed,
  ReviewFeed,
  VisualOptionsFeed,
} from "../lib/engagement";

const identity = {
  customer: "مشتری",
  seller: "فروشنده تأییدشده",
  expert: "کارشناس",
};

export function ProductEngagement({
  slug,
  reviews,
  questions,
  visual,
}: {
  slug: string;
  reviews: ReviewFeed;
  questions: QuestionFeed;
  visual: VisualOptionsFeed;
}) {
  const router = useRouter();
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function submitReview(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setMessage("");
    const formElement = event.currentTarget;
    const data = new FormData(formElement);
    try {
      await api(`/engagement/products/${slug}/reviews/`, {
        method: "POST",
        body: JSON.stringify({
          rating: Number(data.get("rating")),
          body: data.get("body"),
          usage_days: Number(data.get("usage_days")),
          dimensions: {},
          self_reported_context: {},
        }),
      });
      formElement.reset();
      setMessage("نظر برای بررسی ثبت شد؛ نتیجه moderation قابل پیگیری است.");
      router.refresh();
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : "برای ثبت نظر ابتدا وارد شوید.",
      );
    } finally {
      setBusy(false);
    }
  }

  async function submitQuestion(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setMessage("");
    const formElement = event.currentTarget;
    const data = new FormData(formElement);
    try {
      await api(`/engagement/products/${slug}/questions/`, {
        method: "POST",
        body: JSON.stringify({ body: data.get("body") }),
      });
      formElement.reset();
      setMessage(
        "پرسش ثبت شد و پس از بررسی با برچسب هویت پاسخ‌دهنده منتشر می‌شود.",
      );
      router.refresh();
    } catch (error) {
      setMessage(
        error instanceof Error
          ? error.message
          : "برای ثبت پرسش ابتدا وارد شوید.",
      );
    } finally {
      setBusy(false);
    }
  }

  async function helpful(reviewId: string) {
    setBusy(true);
    try {
      await api(`/engagement/reviews/${reviewId}/vote/`, {
        method: "POST",
        body: JSON.stringify({ helpful: true }),
      });
      router.refresh();
    } catch (error) {
      setMessage(error instanceof Error ? error.message : "ثبت رأی انجام نشد.");
    } finally {
      setBusy(false);
    }
  }

  return (
    <section
      className="detail-section engagement-section"
      aria-labelledby="community-title"
    >
      <div className="catalog-heading">
        <div>
          <span>VERIFIED COMMUNITY</span>
          <h2 id="community-title">تجربه واقعی و پرسش‌وپاسخ</h2>
        </div>
        <small>
          نظر کاربر، پاسخ فروشنده و نظر کارشناس با هویت جدا نمایش داده می‌شوند.
        </small>
      </div>
      {visual.results.length > 0 && (
        <aside className="visual-options" aria-label="قابلیت‌های تطبیق بصری">
          <div>
            <strong>تطبیق بصری کالیبره‌شده</strong>
            <span>
              {visual.results.length.toLocaleString("fa-IR")} گزینه معتبر ·
              پردازش پیش‌فرض روی دستگاه · بدون زیباترسازی تصویر
            </span>
          </div>
          <p>{visual.disclaimer}</p>
          <small>{visual.camera_alternative}</small>
        </aside>
      )}
      {reviews.summary && (
        <article className="review-summary">
          <strong>
            {reviews.summary.average_rating.toLocaleString("fa-IR")} از ۵
          </strong>
          <span>
            بر پایه {reviews.summary.review_count.toLocaleString("fa-IR")} نظر
            منتشرشده
          </span>
          <small>{reviews.summary.limitations}</small>
        </article>
      )}
      <div className="engagement-grid">
        <div>
          <h3>نظرهای منتشرشده</h3>
          {reviews.results.length ? (
            reviews.results.map((review) => (
              <article className="review-card" key={review.id}>
                <div>
                  <strong aria-label={`${review.rating} از ۵`}>
                    {"★".repeat(review.rating)}
                    {"☆".repeat(5 - review.rating)}
                  </strong>
                  {review.verified_purchase && <span>خرید تأییدشده</span>}
                </div>
                <p>{review.body}</p>
                <small>
                  {review.usage_days.toLocaleString("fa-IR")} روز استفاده
                </small>
                <button
                  type="button"
                  disabled={busy}
                  onClick={() => helpful(review.id)}
                >
                  مفید بود · {review.helpful_count.toLocaleString("fa-IR")}
                </button>
                {review.responses.map((response) => (
                  <blockquote key={`${review.id}-${response.seller_id}`}>
                    پاسخ فروشنده: {response.body}
                  </blockquote>
                ))}
              </article>
            ))
          ) : (
            <p className="empty-note">هنوز نظر منتشرشده‌ای وجود ندارد.</p>
          )}
          <form className="compact-engagement-form" onSubmit={submitReview}>
            <h3>ثبت تجربه</h3>
            <label>
              امتیاز
              <select name="rating" defaultValue="5">
                <option value="5">۵</option>
                <option value="4">۴</option>
                <option value="3">۳</option>
                <option value="2">۲</option>
                <option value="1">۱</option>
              </select>
            </label>
            <label>
              مدت استفاده (روز)
              <input
                name="usage_days"
                type="number"
                min="0"
                max="3650"
                defaultValue="7"
              />
            </label>
            <label>
              تجربه شما
              <textarea name="body" minLength={3} maxLength={5000} required />
            </label>
            <button disabled={busy}>ارسال برای بررسی</button>
          </form>
        </div>
        <div>
          <h3>پرسش‌های محصول</h3>
          {questions.results.length ? (
            questions.results.map((question) => (
              <article className="question-card" key={question.id}>
                <strong>{question.body}</strong>
                {question.answers.map((answer) => (
                  <div key={answer.id}>
                    <span>{identity[answer.identity_label]}</span>
                    <p>{answer.body}</p>
                    {answer.citations.map((citation) => (
                      <a href={citation.url} key={citation.url}>
                        {citation.title}
                      </a>
                    ))}
                  </div>
                ))}
              </article>
            ))
          ) : (
            <p className="empty-note">هنوز پرسش منتشرشده‌ای وجود ندارد.</p>
          )}
          <form className="compact-engagement-form" onSubmit={submitQuestion}>
            <h3>یک پرسش دقیق بپرسید</h3>
            <label>
              پرسش
              <textarea name="body" minLength={3} maxLength={2000} required />
            </label>
            <button disabled={busy}>ثبت پرسش</button>
          </form>
        </div>
      </div>
      <p aria-live="polite" className="engagement-message">
        {message}
      </p>
    </section>
  );
}
