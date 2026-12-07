"use client";

import Link from "next/link";
import { motion } from "framer-motion";
import { useTranslations } from "next-intl";

export default function HomePage() {
  const t = useTranslations();

  return (
    <section className="mx-auto flex min-h-[calc(100vh-4.5rem)] max-w-6xl flex-col justify-center px-4 py-10 md:px-8">
      <motion.p
        initial={{ opacity: 0, y: 12 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.45 }}
        className="font-display text-5xl font-extrabold tracking-tight md:text-7xl lg:text-8xl"
      >
        {t("brand")}
      </motion.p>

      <motion.p
        initial={{ opacity: 0, y: 16 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.08 }}
        className="mt-4 max-w-xl text-lg text-ink/80 dark:text-paper/80 md:text-xl"
      >
        {t("tagline")}
      </motion.p>

      <motion.p
        initial={{ opacity: 0 }}
        animate={{ opacity: 1 }}
        transition={{ delay: 0.2 }}
        className="mt-3 text-sm font-medium uppercase tracking-wide text-ink/60 dark:text-paper/60"
      >
        {t("home.hint")}
      </motion.p>

      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5, delay: 0.16 }}
        className="mt-8 flex flex-wrap gap-3"
      >
        <Link
          href="/catalog"
          className="rounded-card bg-lime px-6 py-3 text-base font-bold text-ink shadow-brutal transition hover:-translate-y-0.5"
        >
          {t("home.ctaCatalog")}
        </Link>
        <Link
          href="/register"
          className="rounded-card border-3 border-ink bg-paper px-6 py-3 text-base font-bold text-ink shadow-brutal transition hover:-translate-y-0.5 dark:border-paper dark:bg-ink dark:text-paper dark:shadow-[4px_4px_0_0_#F4F2ED]"
        >
          {t("home.ctaSell")}
        </Link>
      </motion.div>

      <motion.div
        initial={{ opacity: 0, scale: 0.96 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.55, delay: 0.22 }}
        className="bento mt-12 grid aspect-[16/7] max-w-4xl place-items-center bg-gradient-to-br from-lime via-purple/40 to-coral p-8"
      >
        <span className="font-display text-center text-2xl font-bold md:text-4xl">
          Gen Z · Neo-Brutalism · UZ/RU/EN
        </span>
      </motion.div>
    </section>
  );
}
