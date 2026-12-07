import { getRequestConfig } from "next-intl/server";
import { cookies } from "next/headers";

export const locales = ["uz", "ru", "en"] as const;
export type Locale = (typeof locales)[number];
export const defaultLocale: Locale = "uz";

export default getRequestConfig(async () => {
  const store = await cookies();
  const raw = store.get("locale")?.value;
  const locale = (locales.includes(raw as Locale) ? raw : defaultLocale) as Locale;
  return {
    locale,
    messages: (await import(`../messages/${locale}.json`)).default,
  };
});
