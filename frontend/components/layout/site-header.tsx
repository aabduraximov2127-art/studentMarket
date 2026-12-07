"use client";

import Link from "next/link";
import { useTranslations } from "next-intl";
import { useTheme } from "next-themes";

import { useLocaleStore } from "@/stores/locale-store";

export function SiteHeader() {
  const t = useTranslations("nav");
  const brand = useTranslations();
  const { theme, setTheme } = useTheme();
  const { locale, setLocale } = useLocaleStore();

  return (
    <header className="sticky top-0 z-40 border-b-3 border-ink/10 bg-paper/80 backdrop-blur dark:border-paper/10 dark:bg-ink/80">
      <div className="mx-auto flex h-16 max-w-6xl items-center justify-between gap-4 px-4 md:px-8">
        <Link href="/" className="font-display text-xl font-extrabold tracking-tight">
          {brand("brand")}
        </Link>
        <nav className="hidden items-center gap-5 text-sm font-semibold md:flex">
          <Link href="/catalog">{t("catalog")}</Link>
          <Link href="/free">{t("free")}</Link>
          <Link href="/exchange">{t("exchange")}</Link>
          <Link href="/wanted">{t("wanted")}</Link>
          <Link href="/cart">{t("cart")}</Link>
        </nav>
        <div className="flex items-center gap-2">
          <select
            aria-label="Language"
            className="rounded-lg border-2 border-ink bg-transparent px-2 py-1 text-xs font-bold dark:border-paper"
            value={locale}
            onChange={(e) => setLocale(e.target.value as "uz" | "ru" | "en")}
          >
            <option value="uz">UZ</option>
            <option value="ru">RU</option>
            <option value="en">EN</option>
          </select>
          <button
            type="button"
            className="rounded-lg border-2 border-ink px-2 py-1 text-xs font-bold dark:border-paper"
            onClick={() =>
              setTheme(theme === "dark" ? "light" : theme === "light" ? "system" : "dark")
            }
          >
            Theme
          </button>
          <Link
            href="/login"
            className="rounded-lg bg-ink px-3 py-1.5 text-xs font-bold text-paper dark:bg-paper dark:text-ink"
          >
            {t("login")}
          </Link>
        </div>
      </div>
    </header>
  );
}
