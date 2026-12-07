"use client";

import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";

import { api } from "@/services/api";

export default function RegisterPage() {
  const router = useRouter();
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    setError("");
    const fd = new FormData(e.currentTarget);
    try {
      const { data } = await api.post("/auth/register/", {
        username: fd.get("username"),
        email: fd.get("email"),
        first_name: fd.get("first_name"),
        last_name: fd.get("last_name"),
        birth_date: fd.get("birth_date"),
        password: fd.get("password"),
        password_confirm: fd.get("password_confirm"),
        accept_terms: true,
      });
      sessionStorage.setItem("pending_user_id", data.user_id);
      sessionStorage.setItem("tg_deep_link", data.telegram_deep_link);
      router.push("/verify-telegram");
    } catch (err: unknown) {
      const ax = err as { response?: { data?: { message?: string; field_errors?: Record<string, string[]> } } };
      const fe = ax.response?.data?.field_errors;
      const first = fe ? Object.values(fe)[0]?.[0] : ax.response?.data?.message;
      setError(first || "Ro‘yxatdan o‘tishda xato.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto flex min-h-[70vh] max-w-lg flex-col justify-center px-4 py-10">
      <h1 className="font-display text-4xl font-extrabold">Ro‘yxatdan o‘tish</h1>
      <p className="mt-2 text-sm font-medium text-ink/70 dark:text-paper/70">
        Minimal yosh — 16. Keyin Telegram orqali tasdiqlash.
      </p>
      <form onSubmit={onSubmit} className="bento mt-6 grid gap-3 bg-paper p-6 dark:bg-ink sm:grid-cols-2">
        <input name="first_name" required placeholder="Ism" className="field" />
        <input name="last_name" required placeholder="Familiya" className="field" />
        <input name="username" required placeholder="Username" className="field sm:col-span-2" />
        <input name="email" type="email" required placeholder="Email" className="field sm:col-span-2" />
        <input name="birth_date" type="date" required className="field sm:col-span-2" />
        <input name="password" type="password" required placeholder="Parol" className="field" />
        <input
          name="password_confirm"
          type="password"
          required
          placeholder="Parol tasdig‘i"
          className="field"
        />
        {error && <p className="sm:col-span-2 text-sm font-semibold text-coral">{error}</p>}
        <button
          type="submit"
          disabled={loading}
          className="sm:col-span-2 rounded-xl bg-lime py-3 font-bold text-ink shadow-brutal-sm disabled:opacity-60"
        >
          {loading ? "..." : "Davom etish"}
        </button>
      </form>
      <p className="mt-4 text-sm">
        Allaqachon akkount bormi?{" "}
        <Link href="/login" className="font-bold underline">
          Kirish
        </Link>
      </p>
      <style jsx>{`
        .field {
          width: 100%;
          border-radius: 0.75rem;
          border: 3px solid #101010;
          background: transparent;
          padding: 0.5rem 0.75rem;
        }
        :global(.dark) .field {
          border-color: #f4f2ed;
        }
      `}</style>
    </div>
  );
}
