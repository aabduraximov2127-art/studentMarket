# StudentMarket Architecture

```
Web (Next.js) ──HTTPS REST/WS──► Django (DRF + Channels)
Telegram Bot ──Internal API────► Django
                                      │
                      PostgreSQL ◄────┤
                      Redis ◄─────────┤ (cache, Channels, Celery, FSM)
                      Media (S3/Cloudinary)
Celery worker ── notifications & background jobs
```

Bot never talks to PostgreSQL directly.

## Apps (11)

accounts · products · orders · exchange · rental · offers · chat · reviews · payments · notifications · moderation

## Phases

See README / TZ §11.
