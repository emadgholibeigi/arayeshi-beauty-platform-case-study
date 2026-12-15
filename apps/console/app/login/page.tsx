"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

const API =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000/api/v1";

async function post<T>(path: string, payload: unknown): Promise<T> {
  const response = await fetch(`${API}${path}`, {
    method: "POST",
    credentials: "include",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  if (!response.ok) {
    const problem = await response.json().catch(() => ({}));
    throw new Error(problem.message ?? "درخواست انجام نشد.");
  }
  return response.json() as Promise<T>;
}

export default function ConsoleLogin() {
  const router = useRouter();
  const [identifier, setIdentifier] = useState("");
  const [challenge, setChallenge] = useState("");
  const [preauth, setPreauth] = useState("");
  const [method, setMethod] = useState("");
  const [secret, setSecret] = useState("");
  const [step, setStep] = useState<"id" | "otp" | "mfa">("id");
  const [message, setMessage] = useState("");
  async function requestOtp(event: FormEvent) {
    event.preventDefault();
    try {
      const result = await post<{ challenge_id: string }>(
        "/auth/otp/request/",
        { identifier, purpose: "login" },
      );
      setChallenge(result.challenge_id);
      setStep("otp");
    } catch (error) {
      setMessage((error as Error).message);
    }
  }
  async function verifyOtp(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const code = new FormData(event.currentTarget).get("code");
    try {
      const result = await post<{
        mfa_required: boolean;
        mfa_enrollment_required: boolean;
        preauth_token?: string;
      }>("/auth/otp/verify/", {
        challenge_id: challenge,
        code,
        client_type: "web",
        device: {
          fingerprint: navigator.userAgent,
          name: "کنسول وب",
          platform: "web",
          app_version: "phase-1",
        },
      });
      if (result.mfa_required) {
        setPreauth(result.preauth_token ?? "");
        setStep("mfa");
        if (result.mfa_enrollment_required) {
          const enrollment = await post<{ method_id: string; secret: string }>(
            "/auth/mfa/totp/enroll/",
            { preauth_token: result.preauth_token },
          );
          setMethod(enrollment.method_id);
          setSecret(enrollment.secret);
        }
      } else {
        router.replace("/workspace");
        router.refresh();
      }
    } catch (error) {
      setMessage((error as Error).message);
    }
  }
  async function verifyMfa(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const code = new FormData(event.currentTarget).get("code");
    try {
      await post("/auth/mfa/verify/", {
        preauth_token: preauth,
        method_id: method || undefined,
        code,
        client_type: "web",
      });
      router.replace("/workspace");
      router.refresh();
    } catch (error) {
      setMessage((error as Error).message);
    }
  }
  return (
    <main className="login-page">
      <section className="login-copy">
        <div className="mark">آ</div>
        <span className="eyebrow">OPERATIONS IDENTITY</span>
        <h1>ورود امن به مرکز عملیات</h1>
        <p>هر اقدام حساس با MFA، دامنه دسترسی و رویداد ممیزی کنترل می‌شود.</p>
      </section>
      <section className="login-card">
        {step === "id" && (
          <form onSubmit={requestOtp}>
            <h2>شناسه سازمانی</h2>
            <label>
              ایمیل یا موبایل
              <input
                value={identifier}
                onChange={(event) => setIdentifier(event.target.value)}
                required
              />
            </label>
            <button>ارسال کد</button>
          </form>
        )}
        {step === "otp" && (
          <form onSubmit={verifyOtp}>
            <h2>کد یک‌بارمصرف</h2>
            <label>
              کد شش‌رقمی
              <input
                name="code"
                inputMode="numeric"
                pattern="[0-9]{6}"
                required
              />
            </label>
            <button>ادامه</button>
          </form>
        )}
        {step === "mfa" && (
          <form onSubmit={verifyMfa}>
            <h2>تأیید دومرحله‌ای</h2>
            {secret && (
              <div className="notice">
                <small>کلید Authenticator</small>
                <code dir="ltr">{secret}</code>
              </div>
            )}
            <label>
              کد Authenticator یا بازیابی
              <input name="code" required />
            </label>
            <button>ورود به فضای کاری</button>
          </form>
        )}
        <p role="status">{message}</p>
      </section>
    </main>
  );
}
