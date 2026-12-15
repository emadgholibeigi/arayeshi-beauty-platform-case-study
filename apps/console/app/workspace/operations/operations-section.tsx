import Link from "next/link";

const content = {
  engagement: {
    eyebrow: "UGC & VISUAL GOVERNANCE · PHASE 3/8",
    title: "نظرات، پرسش‌ها و پردازش بصری",
    description:
      "moderation چندمرحله‌ای، اعتراض، پاسخ هویت‌دار و نشست‌های دوربین با consent و حذف asset.",
    metrics: [
      "Moderation backlog",
      "Reported reviews",
      "Open appeals",
      "Visual consent expiry",
    ],
    controls: [
      "moderator نمی‌تواند نظر خودش را بررسی کند.",
      "تصویر خام پیش‌فرض نگهداری نمی‌شود و beautification خاموش است.",
    ],
  },
  voc: {
    eyebrow: "VOICE OF CUSTOMER · PHASE 7/9",
    title: "بازخورد و پژوهش مشتری",
    description:
      "taxonomy واحد، dedupe، فراوانی و شدت، مالک تصمیم و مطالعه رضایت‌محور با نمونه متنوع.",
    metrics: [
      "Open feedback",
      "High severity",
      "Duplicate frequency",
      "Research coverage",
    ],
    controls: [
      "PII پیش از تحلیل حذف و متن اصلی رمز می‌شود.",
      "تحلیل funnel جای مصاحبه و usability test را نمی‌گیرد.",
    ],
  },
  sourcing: {
    eyebrow: "SOURCING DESK · PHASE 7",
    title: "درخواست برند و تأمین",
    description:
      "صف dedupe، بررسی کاتالوگ، پرونده تأمین‌کننده، quotation محرمانه و timeline عمومی.",
    metrics: [
      "Submitted / triaged",
      "Duplicate votes",
      "Supplier contacted",
      "Available & notified",
    ],
    controls: [
      "اطلاعات تجاری در timeline عمومی نمایش داده نمی‌شود.",
      "اتصال به SKU فقط پس از انتشار کاتالوگ انجام می‌شود.",
    ],
  },
  support: {
    eyebrow: "OMNICHANNEL SUPPORT · PHASE 7",
    title: "پشتیبانی، SLA و پایگاه دانش",
    description:
      "in-app، chat، ایمیل، تلفن و تلگرام با یک conversation واحد، حذف PII و یادداشت داخلی.",
    metrics: [
      "First response SLA",
      "Resolution SLA",
      "Backlog by severity",
      "CSAT & reopen",
    ],
    controls: [
      "مقاله بدون citation منتشر نمی‌شود.",
      "مالک محتوا نمی‌تواند بازبین نهایی خودش باشد.",
    ],
  },
  assistant: {
    eyebrow: "AI SAFETY LAB · PHASE 8",
    title: "دستیار مستند و ایمن",
    description:
      "retrieval نسخه‌دار، citation، refusal صادقانه، red flag پزشکی، دفاع injection و ابزارهای draft-only.",
    metrics: [
      "Grounded answer rate",
      "Citation validity",
      "Medical escalation",
      "Evaluation pass rate",
    ],
    controls: [
      "Kill switch سراسری و policy version ثبت می‌شود.",
      "هیچ ابزار اثرگذار بدون تأیید کاربر اجرا نمی‌شود.",
    ],
  },
  intelligence: {
    eyebrow: "BUSINESS INTELLIGENCE · PHASE 9",
    title: "KPI، وفاداری، ریسک و تنظیمات",
    description:
      "واژه‌نامه KPI، lineage، ledger امتیاز، signalهای قابل توضیح و configuration revision.",
    metrics: [
      "Revenue & refund",
      "Inventory freshness",
      "Risk queue",
      "Loyalty liability",
    ],
    controls: [
      "رویداد client بدون consent پذیرفته نمی‌شود.",
      "KPI مالی با drift دفترکل نهایی نمی‌شود.",
    ],
  },
  release: {
    eyebrow: "RELEASE ASSURANCE · PHASE 10",
    title: "Traceability و Go / No-Go",
    description:
      "شاهد requirement→code→API→screen→test، UAT، parity، restore drill، canary و rollback.",
    metrics: [
      "Requirement coverage",
      "15 UAT scenarios",
      "4-surface parity",
      "RPO / RTO drills",
    ],
    controls: [
      "آمادگی پیاده‌سازی معادل مجوز production نیست.",
      "blocker خارجی تا ارائه شاهد واقعی باز می‌ماند.",
    ],
  },
} as const;

export function OperationsSection({ kind }: { kind: keyof typeof content }) {
  const section = content[kind];
  return (
    <>
      <header>
        <div>
          <span className="eyebrow">{section.eyebrow}</span>
          <h1>{section.title}</h1>
          <p>{section.description}</p>
        </div>
        <Link className="badge" href="/workspace/operations">
          بازگشت به برج کنترل
        </Link>
      </header>
      <section className="catalog-kpi-grid">
        {section.metrics.map((metric, index) => (
          <article key={metric}>
            <span>0{index + 1}</span>
            <strong>{metric}</strong>
          </article>
        ))}
      </section>
      <section className="commerce-console-grid">
        <article>
          <h2>صف عملیاتی</h2>
          <p>
            فیلتر بازار، مالک، وضعیت، SLA، severity و تاریخ؛ با قفل برخورد
            هم‌زمان و تاریخچه تغییر.
          </p>
        </article>
        <article>
          <h2>جزئیات پرونده</h2>
          <p>
            timeline عمومی و داخلی، ضمیمه قرنطینه‌شده، reason code، ارتباط
            سفارش/فروشنده و audit trail.
          </p>
        </article>
        {section.controls.map((control) => (
          <article key={control}>
            <h2>Guardrail</h2>
            <p>{control}</p>
          </article>
        ))}
      </section>
    </>
  );
}
