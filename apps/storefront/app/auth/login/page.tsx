import Link from "next/link";

import { AuthFlow } from "../../../components/auth-flow";

export default function LoginPage() {
  return (
    <main className="auth-page">
      <Link className="brand" href="/">
        آرایشی
      </Link>
      <section>
        <div className="auth-intro">
          <span className="eyebrow">SECURE IDENTITY</span>
          <h1>یک قدم تا تجربه شخصی شما</h1>
          <p>
            بدون رمز عبور وارد شوید؛ نشست‌ها، رضایت‌ها و اطلاعات حساس همیشه در
            اختیار خودتان است.
          </p>
        </div>
        <AuthFlow />
      </section>
    </main>
  );
}
