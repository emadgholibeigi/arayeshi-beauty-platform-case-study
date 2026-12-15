"use client";

import { FormEvent, useEffect, useState } from "react";
import { api, Problem } from "../../../lib/api";

type Me = { profile: null | Record<string, string | boolean | object> };

export default function ProfilePage() {
  const [profile, setProfile] = useState<
    Record<string, string | boolean | object>
  >({});
  const [message, setMessage] = useState("در حال دریافت…");
  useEffect(() => {
    api<Me>("/me/")
      .then((data) => {
        setProfile(data.profile ?? {});
        setMessage("");
      })
      .catch(() => setMessage("دریافت پروفایل ممکن نشد."));
  }, []);
  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const form = new FormData(event.currentTarget);
    setMessage("در حال ذخیره…");
    try {
      const result = await api<Record<string, string>>("/me/", {
        method: "PATCH",
        body: JSON.stringify({
          display_name: form.get("display_name"),
          locale: form.get("locale"),
          timezone: form.get("timezone"),
          display_currency: form.get("display_currency"),
          calendar: form.get("calendar"),
        }),
      });
      setProfile(result);
      setMessage("تغییرات ذخیره شد.");
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }
  return (
    <>
      <header className="page-header">
        <div>
          <span className="eyebrow">PROFILE</span>
          <h1>پروفایل و ترجیحات</h1>
        </div>
      </header>
      <form className="panel-form" onSubmit={save}>
        <label>
          نام نمایشی
          <input
            name="display_name"
            defaultValue={String(profile.display_name ?? "")}
          />
        </label>
        <div className="form-row">
          <label>
            زبان
            <select
              name="locale"
              defaultValue={String(profile.locale ?? "fa-IR")}
            >
              <option value="fa-IR">فارسی</option>
              <option value="en-US">English</option>
            </select>
          </label>
          <label>
            منطقه زمانی
            <input
              name="timezone"
              dir="ltr"
              defaultValue={String(profile.timezone ?? "Asia/Tehran")}
            />
          </label>
        </div>
        <div className="form-row">
          <label>
            ارز نمایشی
            <select
              name="display_currency"
              defaultValue={String(profile.display_currency ?? "IRR")}
            >
              <option>IRR</option>
              <option>USD</option>
              <option>EUR</option>
            </select>
          </label>
          <label>
            تقویم
            <select
              name="calendar"
              defaultValue={String(profile.calendar ?? "gregorian")}
            >
              <option value="gregorian">میلادی</option>
              <option value="persian">شمسی</option>
            </select>
          </label>
        </div>
        <button>ذخیره تغییرات</button>
        <p role="status">{message}</p>
      </form>
    </>
  );
}
