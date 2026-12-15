"use client";

import Link from "next/link";
import { useEffect, useId, useRef, useState } from "react";

import { API_BASE } from "../lib/api";

type Suggestion = {
  type: string;
  id: string;
  text: string;
  subtitle: string;
  url: string;
  image: string;
  sponsored: boolean;
};

export function SearchBox({ initialValue = "" }: { initialValue?: string }) {
  const [value, setValue] = useState(initialValue);
  const [items, setItems] = useState<Suggestion[]>([]);
  const [open, setOpen] = useState(false);
  const [busy, setBusy] = useState(false);
  const listId = useId();
  const request = useRef<AbortController | null>(null);

  useEffect(() => {
    if (value.trim().length < 2) return;
    const timer = window.setTimeout(async () => {
      request.current?.abort();
      request.current = new AbortController();
      setBusy(true);
      try {
        const response = await fetch(
          `${API_BASE}/discovery/autocomplete/?q=${encodeURIComponent(value)}`,
          { signal: request.current.signal, credentials: "include" },
        );
        const data = response.ok
          ? ((await response.json()) as Suggestion[])
          : [];
        setItems(data);
        setOpen(data.length > 0);
      } catch {
        setItems([]);
      } finally {
        setBusy(false);
      }
    }, 180);
    return () => window.clearTimeout(timer);
  }, [value]);

  return (
    <form action="/search" className="smart-search" role="search">
      <div className="search-input-wrap">
        <label className="sr-only" htmlFor="global-search">
          جست‌وجوی محصول، برند، دسته، ترکیب یا بارکد
        </label>
        <input
          id="global-search"
          name="q"
          value={value}
          onChange={(event) => {
            const next = event.target.value;
            setValue(next);
            if (next.trim().length < 2) {
              setItems([]);
              setOpen(false);
            }
          }}
          onFocus={() => setOpen(items.length > 0)}
          onKeyDown={(event) => {
            if (event.key === "Escape") setOpen(false);
          }}
          autoComplete="off"
          role="combobox"
          aria-autocomplete="list"
          aria-controls={listId}
          aria-expanded={open}
          aria-haspopup="listbox"
          placeholder="نام فارسی/لاتین، برند، INCI یا بارکد…"
        />
        {busy && <span className="search-busy" aria-label="در حال جست‌وجو" />}
        {open && (
          <ul className="autocomplete" id={listId} role="listbox">
            {items.map((item) => (
              <li
                key={`${item.type}-${item.id}`}
                role="option"
                aria-selected="false"
              >
                <Link href={item.url} onClick={() => setOpen(false)}>
                  {item.image ? (
                    // eslint-disable-next-line @next/next/no-img-element
                    <img src={item.image} alt="" />
                  ) : (
                    <span className="suggestion-icon" aria-hidden="true">
                      {item.type.slice(0, 1).toUpperCase()}
                    </span>
                  )}
                  <span>
                    <strong>{item.text}</strong>
                    <small>{item.subtitle}</small>
                  </span>
                  <em>{item.type}</em>
                  {item.sponsored && <b>اسپانسر</b>}
                </Link>
              </li>
            ))}
          </ul>
        )}
      </div>
      <button type="submit">پیدا کن</button>
    </form>
  );
}
