"use client";

import { useEffect, useState } from "react";
import Link from "next/link";

import { api } from "@/services/api";

export default function VerifyTelegramPage() {
  const [link, setLink] = useState("");
  const [verified, setVerified] = useState(false);
  const [userId, setUserId] = useState("");

  useEffect(() => {
    setLink(sessionStorage.getItem("tg_deep_link") || "");
    setUserId(sessionStorage.getItem("pending_user_id") || "");
  }, []);

  useEffect(() => {
    if (!userId) return;
    const id = setInterval(async () => {
      try {
        const { data } = await api.get("/auth/verification/status/", {
          params: { user_id: userId },
        });
        if (data.is_active) {
          setVerified(true);
          clearInterval(id);
        }
      } catch {
        /* keep polling */
      }
    }, 3000);
    return () => clearInterval(id);
  }, [userId]);

  return (
    <div className="mx-auto flex min-h-[70vh] max-w-lg flex-col justify-center px-4 py-10">
      <h1 className="font-display text-4xl font-extrabold">Telegram tasdiqlash</h1>
      <p className="mt-3 text-ink/70 dark:text-paper/70">
        Botga o‘ting va bog‘lashni tasdiqlang. Token 5 daqiqa amal qiladi.
      </p>
      <div className="bento mt-6 space-y-4 bg-paper p-6 dark:bg-ink">
        {link ? (
          <a
            href={link}
            target="_blank"
            rel="noreferrer"
            className="block rounded-xl bg-purple px-4 py-3 text-center font-bold text-ink"
          >
            Telegram botni ochish
          </a>
        ) : (
          <p className="text-sm">Deep link topilmadi. Qayta ro‘yxatdan o‘ting.</p>
        )}
        <p className="text-sm font-semibold">
          Holat: {verified ? "Tasdiqlandi ✓" : "Kutilmoqda..."}
        </p>
        {verified && (
          <Link
            href="/login"
            className="block rounded-xl bg-lime py-3 text-center font-bold text-ink shadow-brutal-sm"
          >
            Kirish sahifasiga
          </Link>
        )}
      </div>
    </div>
  );
}
