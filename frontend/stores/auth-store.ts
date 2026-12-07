"use client";

import { create } from "zustand";
import { persist } from "zustand/middleware";

type AuthUser = {
  id: string;
  username: string;
  email: string;
  role: string;
} | null;

type AuthState = {
  access: string | null;
  refresh: string | null;
  user: AuthUser;
  setSession: (payload: {
    access: string;
    refresh: string;
    user: NonNullable<AuthUser>;
  }) => void;
  clear: () => void;
};

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      access: null,
      refresh: null,
      user: null,
      setSession: ({ access, refresh, user }) => set({ access, refresh, user }),
      clear: () => set({ access: null, refresh: null, user: null }),
    }),
    { name: "sm-auth" }
  )
);
