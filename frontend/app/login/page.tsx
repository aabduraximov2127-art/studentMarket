"use client";

import { FormEvent, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";

import { api } from "@/services/api";
import { useAuthStore } from "@/stores/auth-store";

export default function LoginPage() {
  const router = useRouter();
  const setSession = useAuthStore((s) => s.setSession);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    setError("");
    const fd = new FormData(e.currentTarget);
    try {
      const { data } = await api.post("/auth/login/", {
        login: fd.get("login"),
        password: fd.get("password"),
      });
      setSession({ access: data.access, refresh: data.refresh, user: data.user });
      router.push("/");
    } catch {
      setError("Login muvaffaqiyatsiz. Email/username va parolni tekshiring.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="mx-auto flex min-h-[70vh] max-w-md flex-col justify-center px-4 py-10">
      <h1 className="font-display text-4xl font-extrabold">Kirish</h1>
      <form onSubmit={onSubmit} className="bento mt-6 space-y-4 bg-paper p-6 dark:bg-ink">
        <input
          name="login"
          required
          placeholder="Email yoki username"
          className="w-full rounded-xl border-3 border-ink bg-transparent px-3 py-2 dark:border-paper"
        />
        <input
          name="password"
          type="password"
          required
          placeholder="Parol"
          className="w-full rounded-xl border-3 border-ink bg-transparent px-3 py-2 dark:border-paper"
        />
        {error && <p className="text-sm font-semibold text-coral">{error}</p>}
        <button
          type="submit"
          disabled={loading}
          className="w-full rounded-xl bg-lime py-3 font-bold text-ink shadow-brutal-sm disabled:opacity-60"
        >
          {loading ? "..." : "Kirish"}
        </button>
      </form>
      <p className="mt-4 text-sm">
        Akkount yo‘qmi?{" "}
        <Link href="/register" className="font-bold underline">
          Ro‘yxatdan o‘tish
        </Link>
      </p>
    </div>
  );
}
