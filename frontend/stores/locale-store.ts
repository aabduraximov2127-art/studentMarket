"use client";

import { create } from "zustand";
import { persist } from "zustand/middleware";

type Locale = "uz" | "ru" | "en";

type LocaleState = {
  locale: Locale;
  setLocale: (locale: Locale) => void;
};

export const useLocaleStore = create<LocaleState>()(
  persist(
    (set) => ({
      locale: "uz",
      setLocale: (locale) => {
        document.cookie = `locale=${locale};path=/;max-age=31536000`;
        set({ locale });
        window.location.reload();
      },
    }),
    { name: "sm-locale" }
  )
);
