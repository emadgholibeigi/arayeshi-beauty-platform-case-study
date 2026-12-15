function localApiBase(): string {
  if (typeof window === "undefined") return "http://localhost:8000/api/v1";
  return `${window.location.protocol}//${window.location.hostname}:8000/api/v1`;
}

export const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? localApiBase();

export type Problem = {
  status: number;
  code: string;
  message: string;
  field_errors?: Record<string, unknown> | null;
  correlation_id?: string;
};

function cookie(name: string): string {
  if (typeof document === "undefined") return "";
  const item = document.cookie
    .split(";")
    .map((part) => part.trim())
    .find((part) => part.startsWith(`${name}=`));
  return item ? decodeURIComponent(item.slice(name.length + 1)) : "";
}

export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const headers = new Headers(init.headers);
  if (init.body && !(init.body instanceof FormData)) {
    headers.set("Content-Type", "application/json");
  }
  const csrf = cookie("csrftoken");
  if (csrf) headers.set("X-CSRFToken", csrf);
  const response = await fetch(`${API_BASE}${path}`, {
    ...init,
    headers,
    credentials: "include",
    cache: "no-store",
  });
  if (!response.ok) {
    const fallback: Problem = {
      status: response.status,
      code: "request_failed",
      message: "درخواست انجام نشد. دوباره تلاش کنید.",
    };
    throw Object.assign(fallback, await response.json().catch(() => ({})));
  }
  if (response.status === 204) return undefined as T;
  return (await response.json()) as T;
}
