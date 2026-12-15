import { cookies } from "next/headers";

export type Me = {
  id: string;
  status: string;
  identities: Array<{ id: string; kind: string; masked_value: string }>;
  profile: null | {
    display_name: string;
    locale: string;
    timezone: string;
    display_currency: string;
  };
  roles: Array<{
    code: string;
    scope_type: string;
    scope_id: string;
    active: boolean;
  }>;
  mfa_enabled: boolean;
};

export async function getMe(): Promise<Me | null> {
  const jar = await cookies();
  const cookieHeader = jar
    .getAll()
    .map(({ name, value }) => `${name}=${value}`)
    .join("; ");
  if (!cookieHeader.includes("arayeshi_access=")) return null;
  const base = process.env.API_BASE_URL ?? "http://localhost:8000/api/v1";
  try {
    const response = await fetch(`${base}/me/`, {
      headers: { Cookie: cookieHeader },
      cache: "no-store",
    });
    return response.ok ? ((await response.json()) as Me) : null;
  } catch {
    return null;
  }
}
