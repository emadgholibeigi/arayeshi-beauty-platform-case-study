"use client";
export default function ErrorPage({ reset }: { reset: () => void }) {
  return (
    <main className="denied">
      <h1>مرکز عملیات موقتاً در دسترس نیست</h1>
      <button onClick={reset}>تلاش دوباره</button>
    </main>
  );
}
