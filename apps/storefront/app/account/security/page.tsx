"use client";

import { useCallback, useEffect, useState } from "react";
import { useRouter } from "next/navigation";
import { api } from "../../../lib/api";

type Session = {
  id: string;
  current: boolean;
  device: { name: string; platform: string };
  last_seen_at: string;
  revoked_at: string | null;
  mfa_verified_at: string | null;
};

export default function SecurityPage() {
  const router = useRouter();
  const [sessions, setSessions] = useState<Session[]>([]);
  const load = useCallback(
    () => api<Session[]>("/me/sessions/").then(setSessions),
    [],
  );
  useEffect(() => {
    void load();
    const codes = sessionStorage.getItem("newRecoveryCodes");
    if (codes) sessionStorage.removeItem("newRecoveryCodes");
  }, [load]);
  async function revoke(id: string) {
    await api(`/me/sessions/${id}/`, { method: "DELETE" });
    await load();
  }
  async function logoutAll() {
    await api("/me/sessions/", { method: "DELETE" });
    router.replace("/auth/login");
    router.refresh();
  }
  return (
    <>
      <header className="page-header">
        <div>
          <span className="eyebrow">SECURITY</span>
          <h1>امنیت و نشست‌ها</h1>
        </div>
        <button className="danger-button" onClick={logoutAll}>
          خروج از همه دستگاه‌ها
        </button>
      </header>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>دستگاه</th>
              <th>وضعیت</th>
              <th>MFA</th>
              <th>آخرین فعالیت</th>
              <th />
            </tr>
          </thead>
          <tbody>
            {sessions.map((session) => (
              <tr key={session.id}>
                <td>
                  <strong>{session.device.name}</strong>
                  <small>{session.device.platform}</small>
                </td>
                <td>
                  <span
                    className={`status-badge ${session.revoked_at ? "muted" : ""}`}
                  >
                    {session.revoked_at
                      ? "باطل"
                      : session.current
                        ? "نشست فعلی"
                        : "فعال"}
                  </span>
                </td>
                <td>{session.mfa_verified_at ? "تأییدشده" : "—"}</td>
                <td dir="ltr">
                  {new Date(session.last_seen_at).toLocaleString("fa-IR")}
                </td>
                <td>
                  <button
                    className="text-button"
                    disabled={!!session.revoked_at}
                    onClick={() => revoke(session.id)}
                  >
                    ابطال
                  </button>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </>
  );
}
