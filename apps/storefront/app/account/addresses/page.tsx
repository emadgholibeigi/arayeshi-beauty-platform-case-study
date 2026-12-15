"use client";

import { FormEvent, useCallback, useEffect, useState } from "react";
import { api, Problem } from "../../../lib/api";

type Address = {
  id: string;
  label: string;
  city: string;
  country_code: string;
  is_default: boolean;
  private: { line: string; recipient: string };
};

export default function AddressesPage() {
  const [items, setItems] = useState<Address[]>([]);
  const [message, setMessage] = useState("");
  const load = useCallback(
    () =>
      api<Address[]>("/me/addresses/")
        .then(setItems)
        .catch(() => setMessage("دریافت نشانی‌ها ممکن نشد.")),
    [],
  );
  useEffect(() => {
    void load();
  }, [load]);
  async function add(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formElement = event.currentTarget;
    const data = Object.fromEntries(new FormData(formElement));
    try {
      await api("/me/addresses/", {
        method: "POST",
        body: JSON.stringify({
          ...data,
          country_code: "IR",
          is_default: items.length === 0,
        }),
      });
      formElement.reset();
      await load();
      setMessage("نشانی افزوده شد.");
    } catch (error) {
      setMessage((error as Problem).message);
    }
  }
  async function remove(id: string) {
    await api(`/me/addresses/${id}/`, { method: "DELETE" });
    await load();
  }
  return (
    <>
      <header className="page-header">
        <div>
          <span className="eyebrow">DELIVERY</span>
          <h1>نشانی‌های من</h1>
        </div>
      </header>
      <div className="address-grid">
        {items.map((item) => (
          <article key={item.id}>
            <div>
              <strong>{item.label}</strong>
              {item.is_default && <span className="status-badge">پیش‌فرض</span>}
            </div>
            <p>
              {item.private.recipient} · {item.city}
            </p>
            <small>{item.private.line}</small>
            <button className="danger-button" onClick={() => remove(item.id)}>
              حذف
            </button>
          </article>
        ))}
      </div>
      <form className="panel-form compact" onSubmit={add}>
        <h2>افزودن نشانی</h2>
        <div className="form-row">
          <label>
            عنوان
            <input name="label" required />
          </label>
          <label>
            تحویل‌گیرنده
            <input name="recipient" required />
          </label>
        </div>
        <div className="form-row">
          <label>
            شماره تماس
            <input name="phone" dir="ltr" required />
          </label>
          <label>
            شهر
            <input name="city" required />
          </label>
        </div>
        <label>
          نشانی کامل
          <textarea name="line" required />
        </label>
        <div className="form-row">
          <label>
            استان / کد منطقه
            <input name="region_code" />
          </label>
          <label>
            کد پستی
            <input name="postal_code" inputMode="numeric" />
          </label>
        </div>
        <button>ثبت نشانی</button>
        <p role="status">{message}</p>
      </form>
    </>
  );
}
