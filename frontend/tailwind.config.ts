import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: "class",
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        lime: "#C9FA45",
        purple: "#A78BFA",
        ink: "#101010",
        paper: "#F4F2ED",
        coral: "#FF7959",
      },
      fontFamily: {
        display: ["var(--font-display)", "system-ui", "sans-serif"],
        body: ["var(--font-body)", "system-ui", "sans-serif"],
      },
      borderRadius: {
        card: "1.25rem",
      },
      boxShadow: {
        brutal: "4px 4px 0 0 #101010",
        "brutal-sm": "2px 2px 0 0 #101010",
      },
    },
  },
  plugins: [],
};

export default config;
