import { cookies } from "next/headers";

export type ConsoleMe = {
  id: string;
  profile: null | { display_name: string };
  roles: Array<{
    code: string;
    scope_type: string;
    scope_id: string;
    active: boolean;
  }>;
  mfa_enabled: boolean;
};

export async function getConsoleMe(): Promise<ConsoleMe | null> {
  return getConsoleApi<ConsoleMe>("/me/");
}

export async function getConsoleApi<T>(path: string): Promise<T | null> {
  const jar = await cookies();
  const header = jar
    .getAll()
    .map(({ name, value }) => name + "=" + value)
    .join("; ");
  if (!header.includes("arayeshi_access=")) return null;
  try {
    const response = await fetch(
      (process.env.API_BASE_URL ?? "http://localhost:8000/api/v1") + path,
      { headers: { Cookie: header }, cache: "no-store" },
    );
    return response.ok ? ((await response.json()) as T) : null;
  } catch {
    return null;
  }
}
