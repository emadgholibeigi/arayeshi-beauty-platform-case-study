"use client";

import { FormEvent, useState } from "react";
import { useRouter } from "next/navigation";

import { api, Problem } from "../lib/api";

type OtpAccepted = { challenge_id: string; expires_in: number };
type LoginResult = {
  mfa_required: boolean;
  mfa_enrollment_required?: boolean;
  preauth_token?: string;
};
type Enrollment = {
  method_id: string;
  secret: string;
  provisioning_uri: string;
};

function fingerprint(): string {
  return [
    navigator.userAgent,
    navigator.language,
    screen.width,
    screen.height,
  ].join("|");
}

export function AuthFlow({
  destination = "/account",
}: {
  destination?: string;
}) {
  const router = useRouter();
  const [step, setStep] = useState<"identity" | "otp" | "mfa">("identity");
  const [identifier, setIdentifier] = useState("");
  const [challenge, setChallenge] = useState("");
  const [preauth, setPreauth] = useState("");
  const [enrollment, setEnrollment] = useState<Enrollment | null>(null);
  const [busy, setBusy] = useState(false);
  const [message, setMessage] = useState("");

  async function submitIdentity(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setBusy(true);
    setMessage("");
    try {
      const result = await api<OtpAccepted>("/auth/otp/request/", {
        method: "POST",
        body: JSON.stringify({ identifier, purpose: "login" }),
      });
      setChallenge(result.challenge_id);
      setStep("otp");
      setMessage(`کد تا ${Math.ceil(result.expires_in / 60)} دقیقه معتبر است.`);
    } catch (error) {
      setMessage((error as Problem).message);
    } finally {
      setBusy(false);
    }
  }

  async function submitOtp(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setMessage("");
    try {
      const result = await api<LoginResult>("/auth/otp/verify/", {
        method: "POST",
        body: JSON.stringify({
          challenge_id: challenge,
          code: data.get("code"),
          client_type: "web",
          device: {
            fingerprint: fingerprint(),
            name: "مرورگر وب",
            platform: "web",
            app_version: "phase-1",
          },
        }),
      });
      if (result.mfa_required) {
        setPreauth(result.preauth_token ?? "");
        setStep("mfa");
        if (result.mfa_enrollment_required)
          await startEnrollment(result.preauth_token ?? "");
      } else {
        router.replace(destination);
        router.refresh();
      }
    } catch (error) {
      setMessage((error as Problem).message);
    } finally {
      setBusy(false);
    }
  }

  async function startEnrollment(token = preauth) {
    try {
      const result = await api<Enrollment>("/auth/mfa/totp/enroll/", {
        method: "POST",
        body: JSON.stringify({ preauth_token: token }),
      });
      setEnrollment(result);
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }

  async function submitMfa(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const data = new FormData(event.currentTarget);
    setBusy(true);
    setMessage("");
    try {
      const result = await api<{ recovery_codes?: string[] }>(
        "/auth/mfa/verify/",
        {
          method: "POST",
          body: JSON.stringify({
            preauth_token: preauth,
            method_id: enrollment?.method_id,
            code: data.get("code"),
            client_type: "web",
          }),
        },
      );
      if (result.recovery_codes) {
        sessionStorage.setItem(
          "newRecoveryCodes",
          JSON.stringify(result.recovery_codes),
        );
      }
      router.replace(destination);
      router.refresh();
    } catch (error) {
      setMessage((error as Problem).message);
    } finally {
      setBusy(false);
    }
  }

  return (
    <div className="auth-card">
      <div className="stepper" aria-label="مراحل ورود">
        <span className={step === "identity" ? "current" : "done"}>۱</span>
        <i />
        <span
          className={step === "otp" ? "current" : step === "mfa" ? "done" : ""}
        >
          ۲
        </span>
        <i />
        <span className={step === "mfa" ? "current" : ""}>۳</span>
      </div>
      {step === "identity" && (
        <form onSubmit={submitIdentity}>
          <label htmlFor="identifier">شماره موبایل یا ایمیل</label>
          <input
            id="identifier"
            inputMode="email"
            autoComplete="username"
            value={identifier}
            onChange={(event) => setIdentifier(event.target.value)}
            placeholder="name@example.com یا +989..."
            required
          />
          <button disabled={busy}>
            {busy ? "در حال ارسال…" : "دریافت کد یک‌بارمصرف"}
          </button>
        </form>
      )}
      {step === "otp" && (
        <form onSubmit={submitOtp}>
          <button
            className="text-button"
            type="button"
            onClick={() => setStep("identity")}
          >
            تغییر نشانی
          </button>
          <label htmlFor="otp">کد شش‌رقمی</label>
          <input
            id="otp"
            name="code"
            inputMode="numeric"
            autoComplete="one-time-code"
            pattern="[0-9]{6}"
            maxLength={6}
            required
          />
          <button disabled={busy}>{busy ? "در حال بررسی…" : "ورود امن"}</button>
        </form>
      )}
      {step === "mfa" && (
        <form onSubmit={submitMfa}>
          <h2>تأیید دومرحله‌ای</h2>
          {enrollment && (
            <div className="notice" role="status">
              <strong>کلید راه‌اندازی Authenticator</strong>
              <code dir="ltr">{enrollment.secret}</code>
              <small>این کلید را در برنامه Authenticator ذخیره کنید.</small>
            </div>
          )}
          <label htmlFor="mfa">کد Authenticator یا Recovery Code</label>
          <input
            id="mfa"
            name="code"
            inputMode="numeric"
            autoComplete="one-time-code"
            required
          />
          <button disabled={busy}>
            {busy ? "در حال تأیید…" : "تأیید و ورود"}
          </button>
        </form>
      )}
      {message && (
        <p className="form-message" role="status">
          {message}
        </p>
      )}
      <p className="privacy-note">
        اطلاعات هویتی رمزگذاری می‌شود و پاسخ سامانه وجود حساب را افشا نمی‌کند.
      </p>
    </div>
  );
}
