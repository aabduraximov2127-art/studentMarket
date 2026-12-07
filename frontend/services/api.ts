import axios from "axios";

export const api = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000/api/v1",
  withCredentials: true,
  headers: { "Content-Type": "application/json" },
});

api.interceptors.request.use((config) => {
  if (typeof window !== "undefined") {
    try {
      const raw = localStorage.getItem("sm-auth");
      if (raw) {
        const parsed = JSON.parse(raw);
        const access = parsed?.state?.access;
        if (access) {
          config.headers.Authorization = `Bearer ${access}`;
        }
      }
    } catch {
      /* ignore */
    }
  }
  return config;
});
