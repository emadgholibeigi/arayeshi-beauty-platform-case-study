"use client";
export default function ErrorPage({ reset }: { reset: () => void }) {
  return (
    <main className="empty-state">
      <span>!</span>
      <h1>مشکلی پیش آمد</h1>
      <p>خطا ثبت شد؛ بدون از دست رفتن داده می‌توانید دوباره تلاش کنید.</p>
      <button onClick={reset}>تلاش دوباره</button>
    </main>
  );
}
