# StudentMarket — Texnik topshiriq (TZ)
**Versiya:** 1.0 • 07.12.2026 • Tasdiqlash uchun loyiha

## 1. Maqsad va qamrov
O‘zbekiston yoshlari uchun ikkilamchi mahsulotlar marketplace platformasi: sotish, xarid, almashtirish, ijara va bepul berish. Web sayt va Telegram bot yagona backend orqali ishlaydi. Minimal yosh — 16. Interfeys UZ/RU/EN, Light/Dark/System rejimlarida ishlaydi. 16–17 yoshdagi foydalanuvchilar uchun xavfsiz bitim va vasiy ishtiroki qoidalari joriy etiladi; huquqiy talablar ishga tushirishdan oldin tekshiriladi.

## 2. Rollar va ruxsatlar
| Amal | Client | Seller | Admin |
|---|---|---|---|
| Katalog, qidiruv | Ha | Ha | Ha |
| Savatcha, xarid, taklif | Ha | Ha | Yo‘q |
| Chat, shikoyat, sevimlilar | Ha | Ha | Moderatsiya doirasida |
| E’lon yaratish/tahrirlash | Yo‘q | Faqat o‘ziniki | Moderatsiya |
| Sotuv buyurtmalari | Yo‘q | Faqat o‘ziniki | Nizolar doirasida |
| Seller statistikasi | Yo‘q | Faqat o‘ziniki | Umumiy statistika |
| Kategoriya, bloklash, arizalar | Yo‘q | Yo‘q | Ha |
| Audit log | Yo‘q | Yo‘q | Vakolat doirasida |

Default role: client. SellerApplication orqali ariza, admin tasdiqlashi va RoleChangeHistory yozuvi. Admin ochiq registratsiya orqali yaratilmaydi. Har bir API endpoint serverda role va obyekt egasini tekshiradi. Bloklangan akkaunt bitim va xabar yubora olmaydi. Admin shaxsiy chatlarni ommaviy ko‘rmaydi; shikoyatga tegishli minimal dalil audit bilan ochiladi.

## 3. Registratsiya va autentifikatsiya
1. Ism, familiya, username, tug‘ilgan sana, email, parol va parol tasdig‘i; foydalanish shartlari va maxfiylik siyosatiga rozilik.
2. Server kalendar bo‘yicha yoshni hisoblaydi; 16 yoshga to‘lmagan yoki kelajakdagi sana rad etiladi. Tug‘ilgan sana ommaga chiqmaydi. Yoshni mustaqil tasdiqlash siyosati ishga tushirishdan oldin belgilanadi.
3. Unique username/email; Django password validators; parol faqat hash shaklida. Akkaunt pending holatida yaratiladi.
4. Backend kriptografik tasodifiy bir martalik token yaratadi, hashini saqlaydi. Telegram deep link orqali bot ochiladi. Token 5 daqiqa amal qiladi, registratsiya sessiyasiga bog‘lanadi.
5. Bot foydalanuvchidan bog‘lashni tasdiqlashni so‘raydi; himoyalangan ichki API tokenni atomar ishlatadi, Telegram ID unique bo‘ladi. Web sessiyada yakuniy tasdiqdan keyin akkaunt faollashadi. Token qayta ishlatilmaydi; urinishlar cheklanadi.
6. Login: email yoki username + parol. Telegram login keyingi bosqichda. Email tiklash uchun avval email tasdiqlanishi kerak. JWT access/refresh rotation, HttpOnly Secure cookie va CSRF himoyasi; logout va sessiyani bekor qilish.

Telegram tasdiqlashi yosh yoki shaxsni huquqiy tasdiqlamaydi. Telegramdan foydalana olmaydigan mos yoshdagi shaxslar uchun muqobil tekshiruv siyosati alohida belgilanadi.

## 4. Funksional talablar
- FR-01 Katalog: kategoriya, ichki kategoriya, teg, holat, narx, hudud va bitim turi bo‘yicha filtr; qidiruv, saralash, pagination.
- FR-02 E’lon: seller nom, tavsif, narx, holat, miqdor, rasmlar va bitim turini kiritadi. Holatlar draft/pending/active/rejected/reserved/sold/archived. Moderatsiyadan keyin nashr. Faqat egasi tahrirlaydi.
- FR-03 Savatcha: mahsulot qo‘shish, miqdor, o‘chirish; narx va mavjudlik serverda qayta tekshiriladi. Har seller uchun alohida Order yaratiladi; OrderItem narx snapshotini saqlaydi. Atomar rezerv va idempotency takroriy buyurtmani oldini oladi.
- FR-04 Buyurtma: pending → accepted → fulfilled → completed; cancelled/disputed muqobil holatlar. Har o‘zgarish tarixga yoziladi. Xaridor tasdiqlashi va nizo mexanizmi mavjud.
- FR-05 Exchange: o‘z mahsuloti bilan taklif, accept/reject/cancel; ikkala tomon tasdiqlashi, atomar rezerv va yakunlash.
- FR-06 Rental: kunlik narx, band sanalar, boshlanish/tugash, qaytarish holati; bir davrga ikki buyurtma taqiqlanadi. Keyingi reliz.
- FR-07 Offers: narx taklifi va qarshi taklif, muddati; WantedProduct va WantedOffer orqali qidirilayotgan buyumlar.
- FR-08 Free Zone: price=0, bepul berish, rezerv va yakunlash; xavfsizlik qoidalari boshqa bitimlar bilan bir xil.
- FR-09 Chat: faqat bitimga bog‘liq suhbat, a’zolik tekshiruvi, read status, fayl cheklovlari, report/block. Voyaga yetmaganlar uchun begona kattalar bilan erkin shaxsiy chat yo‘q; nazoratli bitim aloqa oqimi.
- FR-10 Reviews: yakunlangan bitimdan keyin bir ishtirokchiga bitta baho (1–5), javob va report.
- FR-11 Payments: litsenziyalangan provayder, webhook imzo tekshiruvi, idempotency, refund; karta rekvizitlari saqlanmaydi. Keyingi reliz, huquqiy tekshiruvdan so‘ng.
- FR-12 Notifications: web va Telegram, tilga mos xabarlar; foydalanuvchi sozlamalari, takroriy xabarlarni oldini olish.
- FR-13 Moderatsiya: e’lon, user, xabar va review shikoyatlari; taqiqlangan mahsulotlar, cheklov, apellyatsiya va audit.

## 5. Database — 52 model (11 Django app)
Quyidagi fieldlar asosiy sxema; barcha zarur modellarda UUID PK, created_at, updated_at. FK — ForeignKey; O2O — OneToOne. Pul Decimal, UZS; vaqt UTC. Tarix yozuvlari o‘zgarmas bo‘ladi.

| App / model | Asosiy fieldlar va bog‘lanishlar |
|---|---|
| accounts.User | username, email, password, first_name, last_name, birth_date, role, is_active |
| UserProfile | user O2O, avatar, bio, region |
| UserSettings | user O2O, language, theme, privacy |
| UserVerification | user FK, telegram_id, token_hash, expires_at, verified_at, attempts, consent_metadata |
| UserSession | user FK, refresh_jti, expires_at, revoked_at |
| BlockedUser | blocker FK, blocked FK |
| SellerApplication | user FK, status, reason, reviewed_by FK |
| SellerProfile | user O2O, display_name, rating |
| RoleChangeHistory | user FK, old_role, new_role, actor FK, reason |
| products.Category | name_uz, name_ru, name_en, slug |
| SubCategory | category FK, name_uz, name_ru, name_en, slug |
| Product | seller FK, category FK, subcategory FK, title, slug, description, price, condition, listing_type, quantity, region, is_negotiable, status |
| ProductImage | product FK, image, position |
| ProductAttribute | product FK, key, value |
| ProductView | product FK, viewer FK nullable, viewed_at |
| ProductPriceHistory | product FK, old_price, new_price |
| Favorite | user FK, product FK |
| RecentlyViewed | user FK, product FK, last_viewed_at |
| Tag | name, slug, products M2M |
| orders.Cart | user O2O |
| CartItem | cart FK, product FK, quantity |
| Order | buyer FK, seller FK, status, total, idempotency_key |
| OrderItem | order FK, product FK, title_snapshot, unit_price, quantity |
| OrderStatusHistory | order FK, old_status, new_status, actor FK |
| OrderDispute | order FK, opened_by FK, reason, status, resolution |
| exchange.ExchangeOffer | sender FK, receiver FK, status, expires_at |
| ExchangeItem | offer FK, product FK, side, quantity |
| ExchangeHistory | offer FK, status, actor FK |
| rental.RentalListing | product O2O, daily_price, min_days, max_days |
| RentalOrder | listing FK, renter FK, start_date, end_date, total, status |
| RentalAvailability | listing FK, start_date, end_date, status |
| RentalReturn | rental_order O2O, returned_at, condition, notes |
| offers.PriceOffer | product FK, buyer FK, amount, status, parent_offer FK nullable |
| WantedProduct | user FK, title, description, category FK, budget, status |
| WantedOffer | wanted FK, seller FK, product FK, amount, status |
| chat.Conversation | product FK nullable, order FK nullable, status |
| ConversationMember | conversation FK, user FK |
| Message | conversation FK, sender FK, body, created_at |
| MessageAttachment | message FK, file, mime_type |
| MessageRead | message FK, user FK, read_at |
| reviews.Review | order FK, author FK, target FK, rating, body |
| ReviewReply | review FK, author FK, body |
| payments.Payment | order FK, provider, amount, status, external_id |
| Transaction | payment FK, event_id, type, amount, status |
| Refund | payment FK, amount, reason, status |
| notifications.Notification | user FK, type, payload, read_at |
| NotificationSettings | user O2O, web_enabled, telegram_enabled, event_preferences |
| moderation.Report | reporter FK, target_type, target_id, reason, status |
| ModerationAction | report FK, actor FK, action, reason |
| UserRestriction | user FK, type, reason, expires_at |
| AuditLog | actor FK nullable, action, target_type, target_id, metadata |
| ProhibitedItem | category FK nullable, rule, is_active |

Constraints: unique (user, product) Favorite/RecentlyViewed; unique (cart, product), (conversation, user), (message, user), (blocker, blocked), (order, author) Review. Price va quantity manfiy emas; order quantity > 0; rating 1–5; subcategory categoryga mos; seller o‘z mahsulotini xarid qilmaydi. Faol Telegram ID unique. Product status/category/price, Order buyer/seller/status, Message conversation/created_at indekslari. Rental overlap PostgreSQL exclusion constraint bilan. Moliyaviy tarixni hard-delete qilmaslik; maxfiylik va saqlash muddatlari siyosat asosida.

## 6. API kontrakti
Base: /api/v1/. JSON, OpenAPI/Swagger. Xatolar: code, message, field_errors; 400 validation, 401 unauthenticated, 403 forbidden, 404 not found, 409 conflict, 429 rate limit. List: count, next, previous, results.

| Method va endpoint | Vazifa |
|---|---|
| POST /auth/register/, /auth/login/, /auth/refresh/, /auth/logout/ | Auth |
| POST /auth/telegram/start/, /auth/telegram/confirm/ | Bog‘lash |
| GET /auth/verification/status/ | O‘z tasdiqlash holati |
| POST /internal/telegram/verify/ | Faqat bot service |
| GET/PATCH /me/, /me/settings/ | Profil va sozlamalar |
| POST /seller/applications/ | Seller arizasi |
| GET /categories/, /products/ | Katalog |
| POST /products/ | Seller e’lon yaratadi |
| GET/PATCH/DELETE /products/{id}/ | Detail / egasi boshqaruvi |
| POST/DELETE /favorites/{product_id}/ | Sevimlilar |
| GET /cart/; POST /cart/items/ | Savatcha |
| PATCH/DELETE /cart/items/{id}/ | Savatcha elementi |
| POST /orders/; GET /orders/ | Buyurtma yaratish/ro‘yxat |
| POST /orders/{id}/transition/ | Ruxsat etilgan status o‘zgarishi |
| POST /orders/{id}/disputes/ | Nizo |
| GET/POST /exchange/, /offers/, /wanted/, /rentals/ | Takliflar va ijara |
| POST /exchange/{id}/transition/ | Almashinuv holati |
| GET/POST /conversations/; GET/POST /conversations/{id}/messages/ | Chat |
| WS /ws/conversations/{id}/ | Real-time, a’zolik tekshiruvi |
| POST /reviews/, /reports/ | Sharh va shikoyat |
| GET /notifications/; POST /notifications/{id}/read/ | Xabarlar |
| POST /payments/webhook/{provider}/ | Imzolangan webhook |
| GET /admin/reports/, /admin/seller-applications/ | Admin navbati |
| POST /admin/reports/{id}/resolve/, /admin/seller-applications/{id}/decision/ | Auditli qaror |

## 7. UI/UX va sahifalar
Gen Z + Neo-Brutalism: katta tipografiya, Bento Grid, yumaloq kartalar, kreativ ikonalar, hover va micro-animation. Palitra: lime #C9FA45, purple #A78BFA, dark #101010, light #F4F2ED, coral #FF7959. Palitra taklif, yakuniy maket tasdiqlanadi. Mobile-first; 360/768/1440 px tekshiruv; klaviatura navigatsiyasi, fokus, kontrast, reduced-motion. Skeleton, empty, error, loading holatlari. Tema va til sahifa yangilanganda saqlanadi.

Sahifalar: Home, Catalog, Product Detail, Register, Login, Telegram Verification, Cart, Checkout, Orders, Favorites, Exchange, Wanted, Free Zone, Rental, Chat, Notifications, Profile, Settings, Seller Application, Seller Dashboard, Admin Dashboard, Help/Rules/Privacy. Client dashboard: xaridlar, takliflar. Seller dashboard: e’lonlar, sotuvlar, statistikalar. Admin dashboard: arizalar, shikoyatlar, kategoriyalar, audit. UZ default; next-intl + Django i18n + bot lug‘atlari. Foydalanuvchi yozgan tavsif avtomatik tarjima qilinishi majburiy emas.

## 8. Texnologiyalar va arxitektura
Backend: Python, Django, DRF, SimpleJWT, Django Channels, Daphne, Celery, Redis, PostgreSQL. Frontend: Next.js, TypeScript, Tailwind CSS, shadcn/ui, Framer Motion, Axios, Zustand, TanStack Query, next-intl. Bot: Aiogram 3, HTTPX, Redis FSM, webhook. Media: Cloudinary yoki S3-compatible storage. Infra: Docker Compose, Nginx, HTTPS, GitHub Actions. Test: pytest, pytest-django, Playwright. API: drf-spectacular/OpenAPI.

Web → HTTPS REST/WS → Django → PostgreSQL/Redis/Media. Telegram bot → himoyalangan ichki API → Django. Celery worker bildirishnoma va fon vazifalarini bajaradi. Bot DBga bevosita ulanmaydi. Versiyalar o‘zaro mos, qo‘llab-quvvatlanadigan relizlardan tanlanib lock qilinadi.

Repo: backend/config, backend/apps/{11 app}, backend/core, backend/tests; frontend/app, components, services, hooks, stores, types, messages; telegram_bot/handlers, keyboards, services, middlewares, locales; infrastructure/nginx; docs; .github/workflows; .env.example; docker-compose.yml; README.md.

## 9. Telegram bot
/start — deep link tasdiqlash; /verify — bog‘lash holati; /profile — minimal profil; /orders — o‘z buyurtmalari; /products — seller e’lonlari; /notifications — xabarlar; /settings — til va xabar sozlamalari; /help — yordam. Bot orqali yangi buyurtma, narx taklifi, status va xavfsizlik xabarlari. Maxfiy ma’lumot xabarda yuborilmaydi; bot token va service credential server secret sifatida saqlanadi. Webhook secret tekshiriladi.

## 10. Xavfsizlik va sifat
HTTPS, CSRF, XSS himoyasi, ORM parametrizatsiyasi, CORS allowlist, rate limiting, admin MFA, object-level permissions. Upload MIME/size tekshiruvi, EXIF olib tashlash, zararli fayl tekshiruvi. Telefon, aniq manzil, tug‘ilgan sana ommaga chiqmaydi. 16–17 yosh uchun vasiy roziligi va nazoratli topshirish; begona shaxs bilan yolg‘iz uchrashuvni rag‘batlantirmaslik. Alohida GuardianConsent modeli yo‘q: zarur rozilik yozuvi UserVerification ichida versiya va vaqt bilan yuritiladi; huquqiy audit talabi aniqlansa sxema qayta ko‘riladi. Taqiqlangan buyumlar, firibgarlik, report/block va apellyatsiya. Maxfiylik siyosati, ma’lumotni eksport/o‘chirish va retention qoidalari.

Taklif etilgan sifat maqsadlari: katalog API p95 ≤ 500 ms (100 parallel foydalanuvchi, staging test); 99.5% oylik mavjudlik; kunlik backup, RPO 24 soat, RTO 4 soat; strukturali log, health check, error monitoring. Secretlar Gitga kiritilmaydi. Staging va production ajratiladi.

## 11. Ishlab chiqish rejasi
| Bosqich | Natija |
|---|---|
| 1. Foundation | Repo, Docker, DB, auth, 16+, Telegram, roles, i18n/theme |
| 2. Marketplace | Katalog, seller ariza, e’lon, rasm, filtr, favorite |
| 3. Transactions | Cart, Order/OrderItem, taklif, exchange, Free Zone, Wanted |
| 4. Trust | Chat cheklovlari, review, report, audit, notification |
| 5. MVP release | Test, staging, backup, monitoring, huquqiy tekshiruv |
| 6. Keyingi reliz | Rental, payment, kengaytirilgan analytics; AI alohida tasdiq bilan |

Git: feature branch, pull request, code review, CI test/lint/migration check; main protected. Har bosqich demo va acceptance bilan tugaydi. Muddat jamoa hajmi aniqlangach belgilanadi.

## 12. Qabul qilish mezonlari
- AT-01: 16 yoshga to‘lmagan sana, kelajakdagi sana va API orqali bypass rad etiladi; 16 yosh chegarasi test qilinadi.
- AT-02: expired/reused token, boshqa sessiya va bog‘langan Telegram ID rad etiladi; to‘g‘ri tasdiq bir marta ishlaydi.
- AT-03: client e’lon yarata olmaydi; seller boshqa seller e’lonini tahrirlay olmaydi; admin roli registratsiyada berilmaydi.
- AT-04: ikki xaridor oxirgi mahsulotni bir vaqtda buyurtma qilsa faqat biri muvaffaqiyatli; OrderItem narxi o‘zgarmaydi.
- AT-05: ruxsatsiz status o‘tishi rad etiladi, ruxsatli o‘tish tarixga yoziladi.
- AT-06: almashish ikkala tomon tasdiqlamaguncha yakunlanmaydi; bepul e’lon narxi nol.
- AT-07: chatga begona user kira olmaydi; block/report ishlaydi; admin kirishi auditlanadi.
- AT-08: uch til va uch tema barcha asosiy sahifalarda, qayta kirishda saqlanadi; mobil layout buzilmaydi.
- AT-09: rental overlap va takroriy payment webhook rad etiladi (keyingi reliz).
- AT-10: backup restore, CI, Swagger, README va deployment yo‘riqnomasi tekshiriladi.

## 13. Ochiq qarorlar
Seller arizasini admin tasdiqlashi, sellerning client huquqlarini saqlashi, palitra, 5 daqiqalik token, JWT strategiyasi va sifat maqsadlari — taklif etilgan qarorlar. OrderItem saqlangan, GuardianConsent alohida model olib tashlangan. To‘lov provayderi, yetkazib berish, komissiya, yoshni mustaqil tekshirish, vasiy roziligi jarayoni va hosting budjeti hali tasdiqlanmagan. AI, premium, do‘kon, promokod, Mini App MVPga kiritilmagan. Ushbu TZ kod yozishni boshlash uchun asos, lekin huquqiy va mahsulot qarorlari tasdiqlanmaguncha production ishga tushirilmaydi.
