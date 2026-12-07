import type { Metadata } from "next";
import { Space_Grotesk, Syne } from "next/font/google";
import { NextIntlClientProvider } from "next-intl";
import { getLocale, getMessages } from "next-intl/server";

import { ThemeProvider } from "@/components/providers/theme-provider";
import { QueryProvider } from "@/components/providers/query-provider";
import { SiteHeader } from "@/components/layout/site-header";

import "./globals.css";

const display = Syne({
  subsets: ["latin"],
  variable: "--font-display",
  weight: ["700", "800"],
});

const body = Space_Grotesk({
  subsets: ["latin"],
  variable: "--font-body",
  weight: ["400", "500", "600", "700"],
});

export const metadata: Metadata = {
  title: "StudentMarket",
  description: "Youth secondary marketplace — sell, buy, exchange, rent, free",
};

export default async function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  const locale = await getLocale();
  const messages = await getMessages();

  return (
    <html lang={locale} suppressHydrationWarning>
      <body className={`${display.variable} ${body.variable} min-h-screen antialiased`}>
        <ThemeProvider>
          <NextIntlClientProvider messages={messages}>
            <QueryProvider>
              <div className="relative min-h-screen overflow-x-hidden">
                <div
                  aria-hidden
                  className="pointer-events-none absolute inset-0 -z-10 opacity-40"
                  style={{
                    backgroundImage:
                      "radial-gradient(circle at 12% 18%, #C9FA4588, transparent 42%), radial-gradient(circle at 88% 12%, #A78BFA66, transparent 38%), radial-gradient(circle at 70% 78%, #FF795944, transparent 40%)",
                  }}
                />
                <SiteHeader />
                <main>{children}</main>
              </div>
            </QueryProvider>
          </NextIntlClientProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
