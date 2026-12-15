import "@arayeshi/design-tokens/tokens.css";
import "./styles.css";

import type { Metadata } from "next";
import type { ReactNode } from "react";

export const metadata: Metadata = {
  metadataBase: new URL(process.env.SITE_URL ?? "http://localhost:3000"),
  title: "آرایشی | مرجع هوشمند زیبایی",
  description: "هویت امن و تجربه شخصی پلتفرم جامع محصولات آرایشی و بهداشتی",
  alternates: { canonical: "/", languages: { "fa-IR": "/" } },
  openGraph: {
    title: "آرایشی | مرجع هوشمند زیبایی",
    description: "محصولات زیبایی را با منبع، نسخه و مقایسه شفاف بشناسید.",
    locale: "fa_IR",
    type: "website",
  },
};

export default function RootLayout({
  children,
}: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="fa" dir="rtl">
      <body>{children}</body>
    </html>
  );
}
