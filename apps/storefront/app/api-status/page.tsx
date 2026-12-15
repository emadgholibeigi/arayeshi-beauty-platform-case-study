import Link from "next/link";

export const dynamic = "force-dynamic";

export default async function ApiStatus() {
  const baseUrl = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";
  let payload: unknown = { status: "unavailable" };
  try {
    const response = await fetch(`${baseUrl}/health/ready/`, {
      cache: "no-store",
    });
    payload = await response.json();
  } catch {
    // The status page intentionally remains available while the API is down.
  }

  return (
    <main className="status-page">
      <Link href="/">بازگشت</Link>
      <h1>وضعیت اتصال</h1>
      <pre dir="ltr">{JSON.stringify(payload, null, 2)}</pre>
    </main>
  );
}
