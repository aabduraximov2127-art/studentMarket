"""Bot talks only to Django internal API — never to DB."""
import os

import httpx

API_BASE = os.getenv("NEXT_PUBLIC_API_URL", "http://localhost:8000/api/v1").rstrip("/")
# Prefer dedicated backend URL for bot
BACKEND_API = os.getenv("BACKEND_API_URL", API_BASE)
INTERNAL_TOKEN = os.getenv("INTERNAL_API_TOKEN", "")


async def verify_telegram_token(*, token: str, telegram_id: int) -> dict:
    url = f"{BACKEND_API}/internal/telegram/verify/"
    headers = {"X-Internal-Token": INTERNAL_TOKEN}
    async with httpx.AsyncClient(timeout=15.0) as client:
        resp = await client.post(
            url,
            json={"token": token, "telegram_id": telegram_id},
            headers=headers,
        )
        try:
            data = resp.json()
        except Exception:
            return {"ok": False, "message": f"HTTP {resp.status_code}"}
        if resp.status_code >= 400:
            return {
                "ok": False,
                "message": data.get("message") or data.get("detail") or "error",
            }
        return data
