# StudentMarket

O‘zbekiston yoshlari uchun ikkilamchi mahsulotlar marketplace: sotish, xarid, almashtirish, ijara va bepul berish.

Web (Next.js) + Telegram bot (Aiogram 3) → yagona Django backend.

## Stack

| Qatlam | Texnologiya |
|---|---|
| Backend | Django, DRF, SimpleJWT, Channels, Celery, Redis, PostgreSQL |
| Frontend | Next.js, TypeScript, Tailwind, shadcn/ui, Framer Motion, Zustand, TanStack Query, next-intl |
| Bot | Aiogram 3, HTTPX, Redis FSM |
| Infra | Docker Compose, Nginx, GitHub Actions |

## Repo struktura

```
backend/          Django API (11 app)
frontend/         Next.js web
telegram_bot/     Aiogram bot
infrastructure/   Nginx va deploy
docs/             Hujjatlar
.github/workflows CI
```

## Tezkor start

1. `.env.example` ni `.env` ga nusxalang va qiymatlarni to‘ldiring.
2. Docker bilan:

```bash
docker compose up --build
```

3. Yoki lokal:

```bash
# Backend
cd backend
python -m venv .venv
.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

# Frontend
cd frontend
npm install
npm run dev

# Bot
cd telegram_bot
pip install -r requirements.txt
python main.py
```

- API: http://localhost:8000/api/v1/
- Swagger: http://localhost:8000/api/docs/
- Web: http://localhost:3000

## Bosqichlar (TZ)

1. **Foundation** — repo, Docker, DB, auth, 16+, Telegram, roles, i18n/theme
2. **Marketplace** — katalog, seller ariza, e’lon, filtr, favorite
3. **Transactions** — cart, order, exchange, Free Zone, Wanted
4. **Trust** — chat, review, report, audit, notification
5. **MVP release** — test, staging, monitoring
6. **Keyingi reliz** — rental, payment, analytics

## Xavfsizlik

- Minimal yosh: 16
- Secretlar Gitga kiritilmaydi
- JWT HttpOnly cookie + CSRF
- Object-level permissions har endpointda

## Litsenziya

Private / team project.
