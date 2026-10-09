# Calculator Engine L0 — P10-E Semantic Packet v0.1

## Packet identity

- Parent: `P10 governance_coordination_and_legacy_state`
- Packet: `P10-E legacy_structural_db_ops_reference_and_architecture_era_docs`
- Status: `PACKET_READY_FOR_SEMANTIC_REVIEW`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: **26**
- Test files: **0**
- Tests/Make/scripts executed: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Aggregate evidence

```json
{
  "date_tokens": [
    "2025-10-11"
  ],
  "path_tokens": [
    "../handbook/README.md",
    ".github/workflows/ci.yml",
    ".venv/pip",
    ".venv_calculator/bin/activate",
    "01-handbook/README.md",
    "400/404/409/422/500",
    "8000/docs",
    "A/B",
    "ADR/Issue",
    "Analytics/Monitoring",
    "B2B/B2C",
    "Bot/WebApp",
    "CI/CD",
    "CI/ops",
    "CRM/ERP",
    "Celery/RQ",
    "ClamAV/Cloud",
    "Core/ORM",
    "DB/Redis",
    "DB/cache/IO",
    "DB/logging/infrastructure",
    "DIFF/rollback",
    "DigitalOcean/Wasabi",
    "EXPLAIN/ANALYZE",
    "Email/SMS",
    "FastAPI/HTTP",
    "FastAPI/SQLAlchemy",
    "FastAPI/SQLAlchemy/Redis",
    "Grafana/Loki",
    "HTMX/Jinja2",
    "HTTP/ASGI",
    "Hetzner/Render",
    "JWT/OAuth2",
    "LiqPay/Fondy",
    "NB/ECB",
    "Next.js/React",
    "Next.js/WebApp",
    "OpenAPI/Swagger",
    "PDF/CSV",
    "Plain/Csv",
    "PostHog/events",
    "PostgreSQL/Redis/S3",
    "RESTRICT/SET",
    "RQ/Celery",
    "Render/Fly/Hetzner",
    "Router/Endpoint",
    "Rules/Constraints",
    "S3/CDN",
    "SERIALIZABLE/REPEATABLE",
    "SVG/Canvas",
    "Uvicorn/ASGI",
    "Uvicorn/Reverse",
    "WSL/VS",
    "Zustand/Redux",
    "admin/policies",
    "analytics/events",
    "analytics/reports",
    "api/v1/",
    "api/v1/catalog",
    "api/v1/config",
    "api/v1/orders",
    "api/v1/price/quote",
    "app/docs",
    "app/docs/architecture/project_tree.md",
    "app/docs/modules/api.md",
    "app/main.py",
    "app/routers/doctor.py",
    "apps/admin/manage.py",
    "apps/api/backend/calculator_engine",
    "architecture/data-model.md",
    "architecture/decisions/ADR-0001-structure.md",
    "architecture/overview.md",
    "auth/login",
    "auth/me",
    "b2b/b2c/partner",
    "cache/storage",
    "catalog/products",
    "config/.env",
    "config/base.toml",
    "config/dev.toml",
    "config/prod.toml",
    "config/resolve",
    "config/save",
    "constants/context/adapters",
    "dataclass/value",
    "db/backups.md",
    "db/indexing.md",
    "db/migrations",
    "db/migrations.md",
    "db/schema.md",
    "deploy/compose",
    "deploy/compose/docker-compose.yml",
    "docs/architecture/00-index.md",
    "docs/architecture/02-architecture.md",
    "docs/architecture/03-logging.md",
    "docs/architecture/04-db.md",
    "docs/architecture/adr",
    "docs/db/migrations.md",
    "docs/db/schema",
    "docs/db/schema/tables.md",
    "docs/notes/session-log.md",
    "doctor/status",
    "domain/doctor/checks.py",
    "domain/pricing",
    "dry-run/DIFF/rollback",
    "dry-run/apply/rollback",
    "effective_from/to",
    "email/SMS",
    "engine/session/migrations",
    "engine/session/models",
    "env/config",
    "fixed/percent/per_unit",
    "forbid/auto-fix",
    "home/printmaster/calculator_engine/logs",
    "home/printmaster/calculator_engine/logs/",
    "home/printmaster/calculator_engine/logs/autentification",
    "home/printmaster/calculator_engine/logs/data_base",
    "if/then",
    "infra/db",
    "infra/db/base.py",
    "infra/db/docker-compose.yml",
    "infra/db/engine.py",
    "infra/db/session.py",
    "infra/logging/setup.py",
    "input/output",
    "jobs/sec",
    "latency/cache",
    "local/stage/prod",
    "logs/app.csv",
    "logs/autentification",
    "logs/data_base",
    "media/upload",
    "meta/info",
    "meta/ping",
    "middleware/routers",
    "modules/admin.md",
    "modules/api.md",
    "modules/pricing.md",
    "modules/rules.md",
    "old/new",
    "ops/ci.md",
    "ops/runbooks/local-dev.md",
    "orders/upload",
    "payments/callback",
    "price/bulk",
    "price/preview",
    "price/quote",
    "pricing/core.py",
    "prod/stage",
    "products/materials/pricing_rules/quotes/quote_items",
    "products/variants/tiers/options",
    "push/redirect",
    "reference/constants.md",
    "reference/settings.md",
    "request/response",
    "requirements/app.txt",
    "requirements/dev.txt",
    "router/middleware",
    "rq-dashboard/Flower",
    "rules_version/policy_run_at",
    "runtime/shared",
    "service/repository",
    "settings/app_settings.py",
    "settings/paths",
    "settings/paths.py",
    "shared/config",
    "shared/config.py",
    "shared/paths.py",
    "src/calculator_engine",
    "stage/ok",
    "staging/production",
    "state/postgres",
    "state/redis",
    "success/fail",
    "tax/rounding",
    "tiers/options/audience",
    "valid_from/to",
    "var/lib/postgresql/data",
    "variants/products",
    "version/label"
  ],
  "command_like_lines": [
    "make test",
    "pytest -q",
    "python apps/admin/manage.py check",
    "python3 -m venv .venv_calculator",
    "uvicorn calculator_engine.app.main:app --reload --port 8000"
  ],
  "repo_path_present_reference_count": 26,
  "repo_path_missing_reference_count": 180,
  "term_groups": {
    "frameworks": {
      "alembic": 20,
      "fastapi": 38,
      "sqlalchemy": 16,
      "pydantic": 13,
      "uvicorn": 6,
      "pytest": 14,
      "django": 3
    },
    "persistence": {
      "db": 64,
      "migration": 5,
      "migrations": 5,
      "schema": 7,
      "index": 9,
      "postgres": 40,
      "orm": 14,
      "table": 11,
      "postgresql": 9,
      "sqlite": 1
    },
    "operator": {
      "admin": 31,
      "backup": 6,
      "runbook": 1,
      "ci": 82,
      "make ": 21,
      "makefile": 3,
      "docker": 12,
      "venv": 7,
      "migrate": 2,
      "dump": 3,
      "restore": 1
    },
    "structure": {
      "src/": 3,
      "calculator_engine": 25,
      "infra/": 12,
      "requirements/": 8,
      "docs/": 18,
      "settings/": 6,
      "support/": 2,
      "apps/admin": 1,
      "apps/api": 4
    },
    "ownership": {
      "canonical": 1,
      "crm": 2,
      "gateway": 3
    },
    "legacy": {
      "stub": 2,
      "old": 4,
      "legacy": 1,
      "target": 2,
      "skeleton": 1
    },
    "api": {
      "api": 127,
      "/health": 4,
      "/meta": 8,
      "/price/quote": 22,
      "router": 21,
      "endpoint": 7,
      "/materials": 1
    }
  }
}
```

## Semantic review questions

1. Which files describe the current Django/FastAPI repository and which belong to earlier src-layout/SQLAlchemy/Alembic architecture generations?
2. Do docs/architecture/01-HandBook.md, 02-architecture.md, overview.md and project_tree.md agree on the current project structure?
3. Do any structural docs point to paths that no longer exist or omit the current apps/admin + apps/api/backend split?
4. Does ADR-0001-structure.md remain an applicable architecture decision or only historical rationale?
5. Do DB docs treat Alembic as current migration authority even though P08 proved Django migrations are current?
6. Do docs/db/migrations.md and docs/db/README.md contradict each other about Alembic currentness?
7. Do schema/table docs describe the old SQLAlchemy materials schema or the current Django catalog schema?
8. Do backup/restore docs match the currently supported db_dump_select/db_restore operator tooling and its safety limitations from P08?
9. Do indexing docs describe real current indexes or aspirational/manual recommendations?
10. Do admin/API/rules module docs match current mounted surfaces and ownership boundaries?
11. Do docs/modules/api.md still describe only the early /health /meta /price/quote skeleton, or the current 11-router application?
12. Do docs/modules/rules.md and reference/constants/settings docs describe current runtime semantics or old scaffolding?
13. Does docs/ops/ci.md match the actual CI surface, or should final dependency/build truth be deferred to P11?
14. Does local-dev runbook use current venv, Django/FastAPI commands and supported Make targets?
15. Do project_structure.txt, script_structure.txt and project_target describe current structure or an obsolete target tree?
16. Do style/convention docs remain useful independent of architecture drift?
17. Which DB/operator docs should be retained as current operator documentation versus historical migration-era context?
18. Which files should be CURRENT_CANONICAL, CURRENT_USEFUL, HISTORICAL_CONTEXT, SUPERSEDED, CONTRADICTS, UNCERTAIN_NEEDS_RECONCILIATION or CANDIDATE_RETIREMENT?
19. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW for the legacy/structural documentation layer?

# Primary P10-E sources

## `docs/README.md`

- sha256: `aad5d91abd3677042590d4c6120874fd8af701b1c1af862cbb74505738ccdd1f`
- bytes: `1987`

```markdown
# Документація проєкту — Calculator Engine

> Мета: зберегти зрозумілий опис архітектури, модулів і процесів так, щоб через роки легко відновити контекст.

## Карта розділів

- **Архітектура**
  - [Огляд](architecture/overview.md) — рівні, основні потоки.
  - [Модель даних](architecture/data-model.md) — сутності, зв’язки, підхід до JSONB.
  - Рішення (ADR)
    - [ADR-0001: Структура репозиторію та правила](architecture/decisions/ADR-0001-structure.md)
- **Модулі**
  - [API (v1)](modules/api.md) — роутери та контракти.
  - [Движок ціноутворення](modules/pricing.md) — конвеєр розрахунку.
  - [Правила/політики](modules/rules.md) — масові зміни, dry-run/apply/rollback.
  - [Адмін-панель](modules/admin.md) — HTMX, ролі, аудит.
- **Довідка**
  - [Налаштування](reference/settings.md) — пріоритет: `defaults < base.toml < {ENV}.toml < env`.
  - [Константи](reference/constants.md) — несекретні константи та їх призначення.
- **Експлуатація**
  - [Локальний запуск (WSL/VS Code)](ops/runbooks/local-dev.md)
  - [CI пайплайн](ops/ci.md)

- **База даних**
  - [Схема та конвенції](db/schema.md)
  - [Міграції (Alembic)](db/migrations.md)
  - [Індекси та продуктивність](db/indexing.md)
  - [Бекапи та відновлення](db/backups.md)

> Правило: документація і коментарі в коді — **українською**. За потреби наприкінці проєкту згенеруємо англомовний варіант.

```

## `docs/architecture/01-HandBook.md`

- sha256: `a406bc62d737b4fefd79c2089257a3443ea85cb7b1cddfc039814cf195a91ef4`
- bytes: `13098`

```markdown
# 01 — HandBook (Посібник команди Calculator Engine)

> **Мета документа:** зібрати в одному місці правила, стандарти та практики роботи над проєктом *Calculator Engine*, щоб будь‑який учасник (нинішній чи майбутній) міг швидко зорієнтуватися, підтримувати якість і безперервність розробки.

## Зміст

1. [Принципи команди](#принципи-команди)
2. [Словник термінів](#словник-термінів)
3. [Архітектурні орієнтири](#архітектурні-орієнтири)
4. [Структура репозиторію](#структура-репозиторію)
5. [Правила для файлів/скриптів (шаблон шапки)](#правила-для-файлівскриптів-шаблон-шапки)
6. [Код-стайл і статичний аналіз](#код-стайл-і-статичний-аналіз)
7. [Гілки, комміти, PR, релізи](#гілки-комміти-pr-релізи)
8. [Тестування й покриття](#тестування-й-покриття)
9. [Логування та спостережуваність](#логування-та-спостережуваність)
10. [Налаштування середовищ](#налаштування-середовищ)
11. [Секрети та безпека](#секрети-та-безпека)
12. [База даних і міграції](#база-даних-і-міграції)
13. [API та контракти](#api-та-контракти)
14. [Операційні процедури](#операційні-процедури)
15. [Onboarding чекліст](#onboarding-чекліст)
16. [ADR — журнал технічних рішень](#adr--журнал-технічних-рішень)
17. [План розвитку документації](#план-розвитку-документації)

---

## Принципи команди

* **Малими кроками.** Кожна зміна — невелика, із тестами і поясненням.
* **Прозорість.** Усі рішення фіксуємо у `docs/` (ADR). Важливі дії — у `docs/notes/session-log.md`.
* **Автоматизація.** Будь‑яка повторювана операція → в `Makefile` і/або CI.
* **Спостережуваність.** Логи, request_id, метрики — з першого дня.
* **Захист від зламу.** Найменші привілеї, відсутність секретів у коді, репродуктивні середовища.

## Словник термінів

* **Calculator Engine** — бекенд‑движок для ціноутворення поліграфічних продуктів.
* **Quote** — розрахунок ціни (вхідні параметри + алгоритм ціноутворення → відповідь).
* **Audience** — сегмент клієнтів (наприклад, `retail`, `wholesale`).
* **request_id** — унікальний ідентифікатор запиту; використовується для кореляції логів.
* **CI/CD** — безперервна інтеграція/доставлення (GitHub Actions).

## Архітектурні орієнтири

Деталі — у `docs/architecture/02-architecture.md`.

* Шарова архітектура: **app (FastAPI)** → **domain (бізнес‑логіка)** → **infra (DB/cache/IO)** → **shared/config**.
* Чіткі контракти між шарами (Pydantic моделі/TypedDict/протоколи).
* Мінімізуємо зв’язність: бізнес‑логіка не знає про FastAPI/SQLAlchemy напряму.
* Трасування запитів: middleware додає `X-Request-ID` + контекст `REQUEST_ID_VAR`.

## Структура репозиторію

Ключові вузли (детально — у `docs/architecture/00-index.md` та `02-architecture.md`):

```
src/calculator_engine/
  app/            # FastAPI: main, routers, middleware
  domain/         # Бізнес-логіка (pricing, doctor, ...)
  infra/          # Інтеграції: db/, cache/, storage/, logging/
  config/         # paths.py, settings.py, toml конфіги
  shared/         # constants.py, request_context.py, типи

config/           # base.toml, dev.toml, prod.toml, .env
logs/             # загальний CSV-лог + підкаталоги
  ├─ autentification/   # логи автентифікації (спеціальна назва, як узгоджено)
  └─ data_base/         # логи роботи з БД

docs/
  ├─ architecture/
  │   ├─ 00-index.md
  │   ├─ 01-handbook.md  # (цей документ)
  │   ├─ 02-architecture.md
  │   ├─ 03-logging.md
  │   └─ 04-db.md
  └─ notes/
      └─ session-log.md

.github/workflows/ci.yml
Makefile
pyproject.toml
requirements/
  ├─ app.txt
  └─ dev.txt
```

## Правила для файлів/скриптів (шаблон шапки)

> **Застосовуємо до всіх нових файлів.** Шапка допомагає через роки швидко зрозуміти призначення.

```python
"""
Назва скрипту: <ім'я_файлу.py>

Детальний опис:
  - Що робить, яка логіка, який результат очікується.

Прямі залежності від цього скрипту:
  - <файл/модуль1>, <файл/модуль2>

Вхідні залежності (від чого залежить цей скрипт):
  - <файл/модульA>, <зовнішній сервіс/бібліотека>

Неявні шляхи (якщо є):
  - /home/printmaster/calculator_engine/logs/...

Логування:
  - Ключові етапи + статуси; для критичних шляхів — CSV у `logs/`.

Примітки з експлуатації:
  - Потенційні ризики/обмеження, як відновити після збою.
"""

# Далі — сам код з детальними коментарями до констант і функцій
```

## Код-стайл і статичний аналіз

* **black** — форматування (`make fmt`, `make fmt-check`).
* **ruff** — лінтер + автофікс (`make lint`, `make lint-fix`).
* **mypy** — статичні типи (`make mypy`). Конфіг — у `pyproject.toml`.
* **pre-commit** (опційно, можна додати окремим кроком) — локальна перевірка перед коммітом.

## Гілки, комміти, PR, релізи

* **Гілки:** `main` (stabile), `feat/*`, `fix/*`, `docs/*`.
* **Комміти:** `type: коротко про зміну` (напр., `feat: add /price/quote stub`).
* **PR:** маленькі, із описом *що/навіщо/як перевірити*. Автоперевірки: ruff, black --check, mypy, pytest.
* **Релізи:** теги `vX.Y.Z`. Версіонування — SEMVER. Зміни описуємо в `CHANGELOG.md` (можемо підключити `keep-a-changelog`).

## Тестування й покриття

* Команди: `make testv`, `make test-cov`, `make test-fast`.
* Піраміда: unit → service (router/middleware) → інтеграційні (DB/Redis) → e2e.
* Бібліотеки: `pytest`, `pytest-xdist`, `pytest-cov`, `pytest-randomly`.
* Покриття як ціль: спочатку 80%+, далі — підвищуємо на критичних модулях.

## Логування та спостережуваність

* Root‑логер ініціалізується в `app/main.py` через `setup_logging()`.
* **RequestIdFilter** додає `record.request_id` з `REQUEST_ID_VAR`.
* Форматери: `PlainFormatter` (консоль) і `CsvFormatter` (файл `logs/app.csv`).
* Маршрути:

  * `X-Request-ID` генерується або підхоплюється middleware і додається у відповідь.
  * У тестах `caplog` бачить записи (бо root налаштовано і рівні NOTSET для дочірніх логерів).
* Додаткові каталоги логів: `logs/autentification`, `logs/data_base`.

## Налаштування середовищ

* **Файли TOML:** `config/base.toml`, `config/dev.toml`, `config/prod.toml`.
* **ENV:** `ENV=dev|prod|test`, `DEBUG=1|0`, `POSTGRES_DSN`, `REDIS_URL`, ...
* **settings.py:** завантажує значення у порядку: значення за замовчуванням → base.toml → {ENV}.toml → змінні оточення.

## Секрети та безпека

* Секретів у гіт не заливаємо.
* Для локалу: `.env` (у `.gitignore`), приклад — `config/.env`.
* У продакшн: GitHub Actions Secrets / Vault / KMS.
* Найменші привілеї для БД/облікових записів; періодична ротація ключів.

## База даних і міграції

* Цільова схема та правила — у `docs/architecture/04-db.md`.
* Орм: SQLAlchemy 2.x (Declarative, async engine), міграції — Alembic.
* Локально: `docker compose -f infra/db/docker-compose.yml up -d`.
* Перевірка підключення: `make db-ping` (читає `settings.postgres_dsn`).

## API та контракти

* FastAPI, відкриті `/docs` і `/redoc` у дев‑режимі.
* Контракти фіксуємо Pydantic‑моделями (input/output), стабільні поля — покриваємо тестами.
* `GET /health`, `GET /meta/*`, `POST /price/quote` (stub) — стартовий набір.
* Мета‑роутер (`/meta`) — для службових ендпоїнтів (версія, ping, docs).
* Doctor‑роутер (`/doctor`) — технічні перевірки стану сервісу.

## Операційні процедури

* **Запуск локально:** `make run` (Uvicorn, auto‑reload). Процес «висить» у терміналі — це нормально; відкрийте нову вкладку/сесію для інших команд.
* **Хвости логів:** `make logs-tail`.
* **CI:** `.github/workflows/ci.yml` — ruff, black --check, mypy, pytest, ковередж.
* **Релізний пайплайн:** (заплановано) — теги → збірка образу → деплой.

## Onboarding чекліст

* [ ] Встановити Python 3.12, `uv`, `pipx` (за потреби), `poetry`/`pip`.
* [ ] `python -m venv .venv_calculator && source .venv_calculator/bin/activate`.
* [ ] `pip install -r requirements/app.txt -r requirements/dev.txt && pip install -e .`.
* [ ] `make testv` — перевірити, що все «зелено».
* [ ] `make run` — локальний сервер на `http://localhost:8000`.
* [ ] Налаштувати GitHub SSH‑ключ, перевірити `ssh -T git@github.com`.

## ADR — журнал технічних рішень

Зберігаємо у `docs/architecture/adr/` файли виду `YYYY‑MM‑DD-title.md`.
Шаблон:

```md
# Рішення: <назва>

## Контекст
Чому постало питання, обмеження, альтернативи.

## Рішення
Що робимо, які наслідки, компроміси.

## Статус
proposed / accepted / superseded by <link>
```

## План розвитку документації

* [ ] **01-handbook.md** — (цей документ) підтримувати актуальним.
* [ ] **02-architecture.md** — доповнювати схемами потоків.
* [ ] **03-logging.md** — з прикладами агрегації/аналізу логів.
* [ ] **04-db.md** — ER‑діаграма, правила міграцій, індекси.
* [ ] **05-pricing-design.md** — деталі алгоритмів ціноутворення.

---

### Де шукати що

* Опис шарової архітектури — `docs/architecture/02-architecture.md`.
* Логування (форматери, RequestIdFilter) — `docs/architecture/03-logging.md`.
* База даних — `docs/architecture/04-db.md`.
* Живий журнал сесій — `docs/notes/session-log.md`.

> Пропозиції/помилки — створюй PR із правками або пінгуй у чаті. Малими кроками тримаємо порядок і прозорість 💪

```

## `docs/architecture/02-architecture.md`

- sha256: `572fd9fb5739e61997b71e69ab6c45b223a6a0f05c25d7aadaeb69553211676d`
- bytes: `10213`

```markdown
# 02. Архітектура проєкту «Calculator Engine»

> Версія: 0.0.1 · Останнє оновлення: 2025‑11‑09 · Статус: **draft**
> Власник: Core Platform Team

## 1) Мета документа

Цей документ описує загальну архітектуру сервісу **Calculator Engine** — модульного цінового рушія для поліграфії. Документ покликаний допомогти новому учаснику команди швидко розібратись із шаровою структурою, залежностями, потоками даних, принципами та дорожньою мапою розвитку.

## 2) Принципи проєктування

* **Проста шаровість**: `app → domain → infra`, плюс системні шари `config` і `shared`.
* **Чіткі межі**: роутери не знають про БД напряму — вони звертаються до доменних сервісів.
* **Контракти стабільні**: API-респонси та вхідні payload-и описані моделями (Pydantic), логіка — в домені.
* **Тестованість**: модульні тести для кожного шару, ізоляція домену від інфраструктури.
* **Спостережуваність**: єдиний стек логування (root-logger + `RequestIdFilter`), окремі каталоги логів.
* **Конфігурація через файли та env**: `settings` з пріоритетами та константами.
* **Еволюційність**: кожен шар може замінюватись (напр., синхронна/асинхронна БД) без масових змін API.

## 3) Огляд шарів та модулів

```
src/calculator_engine/
├─ app/              # ASGI-вхід, FastAPI, middleware, маршрути
│  ├─ main.py        # створює FastAPI app, підключає routers + middleware, /health
│  ├─ middleware.py  # Request-ID middleware (генерація/прокидання в заголовки)
│  └─ routers/
│     ├─ meta.py     # /meta/ping, /meta/info
│     ├─ price.py    # /price/quote (каркас розрахунку)
│     └─ doctor.py   # /doctor/status (системні перевірки)
│
├─ domain/           # бізнес-логіка (чиста, без залежності від FastAPI/SQLAlchemy)
│  ├─ pricing/       # ядро розрахунку: моделі, правила, обчислення
│  │  └─ core.py
│  └─ doctor/
│     └─ checks.py   # перевірки здоров'я сервісу (конфіг, залежності, тощо)
│
├─ infra/            # адаптери до зовнішніх систем
│  ├─ logging/
│  │  ├─ setup.py    # root-logger, Plain/Csv форматери, RequestIdFilter
│  │  └─ request_id.py
│  ├─ db/            # (майбутнє) SQLAlchemy engine/session/migrations
│  │  ├─ base.py
│  │  ├─ engine.py
│  │  └─ session.py
│  └─ storage/       # (майбутнє) інтеграція з S3, локальне сховище
│
├─ config/
│  ├─ paths.py       # єдине джерело шляхів (logs/, data/, config/ ...)
│  └─ settings.py    # AppSettings + пріоритети: defaults < base.toml < env.toml < ENV
│
└─ shared/
   ├─ constants.py   # крос‑шарові константи
   └─ request_context.py # ContextVar для request_id
```

### 3.1) Шар `app`

* **Відповідальність**: HTTP/ASGI, валідація вхідних даних, серіалізація відповіді, підключення middleware/routers.
* **Точки входу**: `app/main.py` (експорт `app` для Uvicorn/ASGI).
* **Маршрутизатори**:

  * `/health` — простий liveness.
  * `/meta/*` — службові метадані сервісу.
  * `/price/*` — API для розрахунку цін (каркас готовий; розширюватимемо).
  * `/doctor/*` — перевірки стану (конфіг, БД, залежності) для CI/ops.
* **Middleware**: `request_id` — генерує/прокидує `X-Request-ID` та заносить у контекст логування.

### 3.2) Шар `domain`

* **Відповідальність**: бізнес‑правила, розрахункові алгоритми, чисті функції/класи.
* **Без залежностей** від FastAPI/SQLAlchemy/Redis — лише стандартна бібліотека та Pydantic (за потреби DTO).
* **Приклад**: `pricing/core.py` — прототип розрахунку (qty, коефіцієнти, аудиторія).

### 3.3) Шар `infra`

* **Відповідальність**: інтеграції з зовнішнім світом (БД, кеш, S3, черги, логування).
* **Логування**: `infra/logging/setup.py` — root-logger + фільтр `RequestIdFilter`, форматери `PlainFormatter`/`CsvFormatter`. Логи в `logs/`.
* **База даних**: заготовки для SQLAlchemy 2.0 (`engine.py`, `session.py`, `base.py`). Деталі — у `04-db.md`.

### 3.4) Системні шари `config` і `shared`

* **`config.paths`** — єдине місце для шляхів (гарантує існування `logs/`, `data/`, `tmp/`).
* **`config.settings`** — завантаження налаштувань із TOML + ENV, повертає `AppSettings` (immutabledataclass).
* **`shared.request_context`** — `ContextVar` для `request_id`.
* **`shared.constants`** — загальні сталі.

## 4) Потік обробки HTTP‑запиту (high‑level)

1. **Uvicorn → FastAPI**: запит потрапляє в ASGI‑app `app`.
2. **Middleware (request_id)**: читає `X-Request-ID` або генерує новий, кладе в `ContextVar`, додає заголовок до відповіді.
3. **Router/Endpoint**: Pydantic валідація вхідних даних → виклик доменної логіки.
4. **Domain**: обчислення/перевірки/агрегації; звернення до `infra` через абстракції.
5. **Infra**: взаємодія з БД/кешем/S3 (асинхронно/синхронно, залежно від обраного стеку).
6. **Відповідь**: серіалізація і повернення даних; `request_id` вже в заголовках.

## 5) Контракти та моделі (DTO)

* Вхід/вихід HTTP‑ендпоінтів описуються **Pydantic** моделями.
* У домені DTO є простими типами/`BaseModel` без залежності від FastAPI.
* Контракти стабілізуються і покриваються тестами на backward‑compat.

## 6) Обробка помилок

* Помилки в домені — власні винятки з чіткими кодами/контекстом.
* У `app` рівні — перетворення на HTTP‑відповіді (400/404/409/422/500), логування через root‑logger.
* У майбутньому — централізований exception handler і мапінг у Problem Details (RFC 7807).

## 7) Логування та request_id

* Детально описано в `03-logging.md`.
* Коротко: root‑logger + `RequestIdFilter` (додає `record.request_id`), `PlainFormatter` для консолі і опційний `CsvFormatter` у `logs/app.csv`.

## 8) Конфігурація та середовища

* `settings` з пріоритетами: **defaults < config/base.toml < config/{ENV}.toml < ENV**.
* Стандартні ключі: `env`, `debug`, `app_name`, `postgres_dsn`, `redis_url`, `s3_*`.
* Для секретів/креденшалів — `.env` + GitHub Actions secrets.

## 9) Тестування

* **Pytest** + `pytest-randomly`, `pytest-xdist`, `pytest-cov`.
* Типи тестів: `unit` (домен, роутери, middleware, логування), згодом `integration` (БД, Redis), `e2e` (smoke через HTTP).
* Команди: `make test`, `make testv`, `make test-cov`, `make test-fast`.

## 10) CI/CD (коротко)

* GitHub Actions: ruff, black (—check), mypy, pytest (—q / —vv залежно від job), кешування .venv/pip.
* Далі: інтеграційні тести з Postgres (services), збірка container image, деплой на staging/production.

## 11) Безпека та відповідність

* Мінімальні скоупи для ключів БД/S3.
* Ліміти розміру запитів/таймаути в Uvicorn/Reverse‑proxy.
* Логи без секретів (редакція чутливих полів у майбутньому).

## 12) Дорожня карта (high‑level)

1. **Базова БД** (схема `pricing`, `quote`, `materials`; Alembic; docker-compose для dev) — див. `04-db.md`.
2. **Повний розрахунок** (правила ціноутворення, калькуляція багатошарових виробів).
3. **Кешування** (Redis для довідників/формул/проміжних результатів).
4. **Черги/події** (webhooks, нотифікації, async jobs).
5. **Спостережуваність** (метрики, трасування, алерти).

---

**Повʼязані документи**:

* `01-handbook/README.md` — як читати документацію, прийняті стандарти.
* `03-logging.md` — деталі логування.
* `04-db.md` — схема БД, міграції та робота з даними.

```

## `docs/architecture/04-db.md`

- sha256: `1c2d4838abcd730dd210476ede74231413250772bd7595d4050d8b9ce3e0afdd`
- bytes: `10786`

```markdown
# 04. База даних і сховище даних

> Версія: 0.0.1 · Останнє оновлення: 2025‑11‑09 · Статус: **draft**
> Власник: Core Platform Team

## 1) Мета документа

Описати цільову модель даних, принципи інтеграції з PostgreSQL/Redis/S3, підхід до міграцій та тестування, політики логування й резервного копіювання. Документ — «скелет» для подальшої деталізації.

## 2) Поточний стан (MVP)

* В репозиторії створені заготовки:

  * `infra/db/base.py` — спільна `DeclarativeBase` (SQLAlchemy 2.0) — **TODO**.
  * `infra/db/engine.py` — фабрика `create_engine`/`create_async_engine` — **TODO**.
  * `infra/db/session.py` — `Session`/`sessionmaker` або `async_sessionmaker` — **TODO**.
* Конфіг через `settings/app_settings.py` → `settings.postgres_dsn`.
* Сценарій перевірки зʼєднання: `python -m calculator_engine.scripts.db_ping` (див. `make db-ping`).

## 3) Цільова архітектура доступу до даних

### 3.1 Синхронний старт (простий шлях)

* **SQLAlchemy 2.0 (Core/ORM)** + `psycopg` (синхронний драйвер).
* `create_engine(settings.postgres_dsn, pool_pre_ping=True, pool_size=5, max_overflow=10)`.
* `Session` через `sessionmaker(bind=engine, autoflush=False, autocommit=False, expire_on_commit=False)`.
* Виклик у домені — через тонкі репозиторії/сервіси у `infra/db` (ендпоінти **не** знають про БД напряму).

### 3.2 Перехід на async (за потреби масштабування)

* Замінити на `asyncpg` або `psycopg[pool]/async` + `create_async_engine`.
* `async_sessionmaker` і `async with session.begin(): ...`.
* Ендпоінти FastAPI оголошуються як `async def` і отримують сесію через залежність (`Depends`).

### 3.3 Транзакції й шаблон доступу

* Використовуємо контекстні менеджери (`with Session.begin(): ...`).
* Явний контроль за межами транзакції; короткі транзакції; ідемпотентні повтори.
* Рівень ізоляції — за замовчуванням `READ COMMITTED`; для звітності — `REPEATABLE READ`/`SERIALIZABLE` (точково).

## 4) Цільова схема (чернетка)

Нижче — пропозиція мінімальної схеми для калькуляції друку. Розвиватимемо спільно з бізнес‑логікою `domain/pricing`.

```text
+----------------+       +-----------------+       +-----------------+
| products       |1     *| product_options |*     1| materials       |
|----------------|       |-----------------|       |-----------------|
| id (pk)        |<----->| product_id (fk) |<----->| id (pk)         |
| sku (uniq)     |       | option_id (fk)  |       | code (uniq)     |
| name           |       | value           |       | name            |
| base_unit      |       | price_delta     |       | unit            |
| base_price     |       | ...             |       | cost_per_unit   |
| ...            |       +-----------------+       | ...             |
+----------------+                                   +-----------------+
        | 1
        |                              +-----------------+
        |                              | pricing_rules   |
        |                              |-----------------|
        |                              | id (pk)         |
        |                              | product_id (fk) |
        |                              | audience (enum) |
        |                              | formula (json)  |
        |                              | active (bool)   |
        |                              | valid_from/to   |
        v                              +-----------------+
+----------------+       +-----------------+
| quotes         |1     *| quote_items     |
|----------------|       |-----------------|
| id (pk)        |<----->| quote_id (fk)   |
| created_at     |       | product_id (fk) |
| customer_ref   |       | qty             |
| currency       |       | unit_price      |
| total          |       | total_line      |
| request_id     |       | calc_meta (json)|
+----------------+       +-----------------+
```

### 4.1 Типи та конвенції

* `snake_case` для назв таблиць/полів.
* Первинні ключі — `BIGINT`/`SERIAL` (або `UUID` за потреби розподіленості).
* Посилання `*_id` з FK; `ON UPDATE RESTRICT`, `ON DELETE RESTRICT/SET NULL` — залежно від бізнес‑правил.
* Дати/час: `timestamptz` (UTC) + індекси за полями, що фільтруються.
* `audience` — `ENUM('b2c','b2b')` (узгоджено з API `/price/quote`).
* `formula` / `calc_meta` — `JSONB` для гнучких правил/проміжних обчислень.

### 4.2 Приклад DDL (чернетка)

```sql
create table products (
  id bigserial primary key,
  sku text not null unique,
  name text not null,
  base_unit text not null,             -- шт, м², пог.м
  base_price numeric(12,2) not null,
  created_at timestamptz not null default now()
);

create table materials (
  id bigserial primary key,
  code text not null unique,
  name text not null,
  unit text not null,
  cost_per_unit numeric(12,4) not null,
  created_at timestamptz not null default now()
);

create type audience as enum ('b2c','b2b');

create table pricing_rules (
  id bigserial primary key,
  product_id bigint not null references products(id),
  audience audience not null,
  formula jsonb not null,
  active boolean not null default true,
  valid_from timestamptz default now(),
  valid_to timestamptz,
  created_at timestamptz not null default now()
);

create table quotes (
  id bigserial primary key,
  created_at timestamptz not null default now(),
  customer_ref text,
  currency text not null default 'UAH',
  total numeric(14,2) not null default 0,
  request_id text
);

create table quote_items (
  id bigserial primary key,
  quote_id bigint not null references quotes(id) on delete cascade,
  product_id bigint not null references products(id),
  qty bigint not null check (qty > 0),
  unit_price numeric(12,2) not null,
  total_line numeric(14,2) not null,
  calc_meta jsonb
);

create index idx_pricing_rules_active on pricing_rules(active);
create index idx_pricing_rules_product_audience on pricing_rules(product_id, audience);
create index idx_quotes_created_at on quotes(created_at);
```

## 5) Міграції (Alembic)

* Додаємо залежність `alembic` (dev) і ініціалізуємо `alembic/`.
* Конфігуруємо `sqlalchemy.url` через `settings.postgres_dsn` або `env var`.
* Потік роботи:

  1. Оновити моделі/DDL.
  2. `alembic revision -m "add pricing tables" --autogenerate`.
  3. Перевірити скрипт, доопрацювати вручну (особливо індекси/ENUM/констрейнти).
  4. `alembic upgrade head`.
* Для тестів — окремий DSN (`ENV=test`), створення БД з нуля, `upgrade head`, далі тести.

## 6) Локальна БД (docker-compose, dev)

Приклад `docker-compose.yml` (чернетка для `deploy/compose/docker-compose.yml`):

```yaml
version: "3.9"
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: app
      POSTGRES_PASSWORD: app
      POSTGRES_DB: calculator
    ports: ["5432:5432"]
    volumes:
      - pgdata:/var/lib/postgresql/data
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U app"]
      interval: 5s
      timeout: 5s
      retries: 10
volumes:
  pgdata: {}
```

Після запуску: `make db-ping` має показати **DB UP** (коли налаштований `settings.postgres_dsn`).

## 7) Логування БД

* CSV‑лог у `logs/app.csv` (загальний) + за потреби окремі логи у `logs/data_base/` (див. `settings/paths.py`).
* Рекомендуємо ввімкнути лог повільних запитів у Postgres (`log_min_duration_statement`).

## 8) Резервні копії (S3, опційно)

* Налаштувати `settings.s3_endpoint`, `settings.s3_bucket_backups`.
* Кроном (GitHub Actions / системний) викликати скрипт `pg_dump` → завантаження у S3.
* Політика зберігання: щоденні — 7 днів, тижневі — 4 тижні, місячні — 6 місяців (узгоджується з бізнесом).

## 9) Безпека

* Мінімальні ролі в Postgres (окремий користувач `app_ro`, `app_rw`).
* Зберігати секрети лише у `.env`/secrets, не комітити в репозиторій.
* Обмеження доступу до БД (VPC/файрвол, TLS, список дозволених IP).

## 10) Тестування даних

* Unit: мок/фейк репозиторії без БД.
* Integration: тимчасова БД (docker service) + Alembic `upgrade head` перед тестами.
* Data‑quality: перевірки констрейнтів, унікальності, консистентності.

## 11) TODO / Подальші кроки

* [ ] Заповнити `infra/db/base.py` (`DeclarativeBase`).
* [ ] Реалізувати `engine.py` (sync) + `session.py` (sessionmaker, залежність для FastAPI).
* [ ] Додати `alembic` до `requirements/dev.txt` і `make` цілі (`migrate`, `migrate-rev`).
* [ ] Налаштувати `docker-compose` у `deploy/compose/`.
* [ ] Створити першу міграцію: `products/materials/pricing_rules/quotes/quote_items`.
* [ ] Запровадити окремі file‑handlers у `logs/data_base/` (slow‑queries.csv, migrations.csv).
* [ ] Документувати патерн «Repository + Unit of Work» (за потреби).

---

**Повʼязані документи**:

* `02-architecture.md` — шарова архітектура.
* `03-logging.md` — стек логування та формат логів.
* `../handbook/README.md` — правила ведення документації.

```

## `docs/architecture/data-model.md`

- sha256: `a663178e9f8139d86b3640d07caa5194c3fae988e9ee348064c8cd5a531ad0f3`
- bytes: `1567`

```markdown
# Модель даних (огляд)

## Сутності (високий рівень)
- **products**(product_id, category, name, unit, is_active)
- **variants**(variant_id, product_id→products, attributes: JSONB, sku UNIQUE)
- **tiers**(variant_id→variants, qty_min, qty_max, unit_price, lead_time_days)
- **options**(option_id, name, type, calc, value, conditions: JSONB)
- **audience_pricing**(audience, modifier_type, value)
- **pricing_policies**(policy_id, selector: JSONB, operation: JSONB, status, created_by, created_at)
- **policy_runs**(run_id, policy_id→pricing_policies, dry_run, started_at, finished_at, status, affected_rows, error)
- **change_log**(id, run_id→policy_runs, table_name, pk: JSONB, column, old_value, new_value, changed_at, changed_by)
- **config_snapshots**(config_id, product_id, attributes: JSONB, qty, audience, price_breakdown: JSONB, created_at)
- **assets**(id, product_id, kind, url)

## Поради по індексації
- GIN-індекси на шляхах JSONB, які часто фільтруються (напр., attributes->>'color').
- Складений PK для tiers: `(variant_id, qty_min)`.
- Partial indexes для `is_active = true`.
- Матеріалізовані в’юхи для “from-price” у каталозі.

## Підхід до JSONB
- Гібридна схема: гарячі/часті атрибути — типізовані колонки; рідкісні — JSONB.
- Можливе використання generated columns для швидких фільтрів.

```

## `docs/architecture/decisions/ADR-0001-structure.md`

- sha256: `4b00325331bba80cd0b322ef15a156aa97aecfe3f275a51ed27afdf92322b6d4`
- bytes: `1220`

```markdown
# ADR-0001 — Структура репозиторію та правила

**Статус**: прийнято — 2025-10-11

## Контекст
Потрібна підтримувана структура з чіткими зонами відповідальності, чистим коренем і передбачуваними імпортами.

## Рішення
- **src-layout**: код під `src/`, пакет `calculator_engine`.
- Розподіл:
  - `app/` — API, роутери, middleware (без бізнес-логіки).
  - `domain/` — чиста бізнес-логіка (без IO).
  - `infra/` — адаптери (БД, кеш, S3, email, pdf).
  - `config/` — шляхи та налаштування.
  - `shared/` — утиліти, константи (без секретів), типи.
- Конфіги: `defaults < base.toml < {ENV}.toml < env`.
- Документація й коментарі — **українською**.

## Наслідки
- Легке онбординг та рефакторинг.
- Якісні «шви» для тестування (unit, integration).
- Локально потрібен `PYTHONPATH=src` (вже налаштовано).

```

## `docs/architecture/overview.md`

- sha256: `0a72178caa130e8297d1cc147c384b19d779fe76ec057fb7f638583564a646c0`
- bytes: `1531`

```markdown
# Огляд архітектури

## Рівні
- **Frontend**: конструктор (Next.js/React), Telegram WebApp, згодом B2B-кабінет.
- **Backend**: FastAPI (API), Pricing Engine (розрахунок), Rules Engine (політики), файловий сервіс.
- **Дані**: PostgreSQL (ядро), Redis (кеш/черги), S3 (медіа/бекапи).
- **Адмінка**: HTMX/Jinja2 (політики, журнали змін, DIFF/rollback).
- **Інтеграції**: Telegram Bot/WebApp, платежі, email/SMS.

## Основні потоки
1) **/price/quote**: FE → API → (Redis?) → Pricing Engine → Postgres (tiers/options/audience) → відповідь `breakdown`.
2) **Масова зміна**: Адмін → політика → dry-run (DIFF) → apply (транзакція, change_log) → інвалідація кеша → нові ціни активні.
3) **Замовлення**: збереження конфігу → завантаження макетів (S3) → платіж → webhook → оновлення статусу.

## Принципи
- Єдине ядро ціноутворення для сайту/бота/WebApp.
- Пріоритет конфігів: `defaults < base.toml < {ENV}.toml < env`.
- Ключ кеша містить `rules_version`, щоб уникати застарілих цін.
- Бізнес-логіка в `domain/`, IO в `infra/`, API в `app/` — для тестованості та еволюції.

```

## `docs/architecture/project_tree.md`

- sha256: `316bbd6ed0bdf417598c913ef481c5202a66f4b381965b15f37d1c899b09e77f`
- bytes: `2335`

```markdown
# Project tree

## Top level


calculator_engine/
├── app/            # код, тести, службові інструменти, внутрішня документація
├── config/         # зовнішній env/config
├── data/           # backups, source files, seeds
├── logs/           # runtime logs
├── state/          # postgres, redis
└── _quarantine/    # тимчасово винесені legacy-файли

app/
├── apps/           # Django admin + API backend
│   ├── admin/
│   └── api/
├── docs/           # внутрішня документація проєкту
│   ├── architecture/
│   ├── db/
│   ├── modules/
│   ├── ops/
│   ├── project_config/
│   ├── reference/
│   └── style/
├── infra/          # docker, alembic, db infra
│   ├── db/
│   └── docker/
├── requirements/   # requirements/*.txt
├── settings/       # canonical app settings / paths
│   ├── app_settings.py
│   ├── paths.py
│   ├── base.toml
│   ├── dev.toml
│   └── __init__.py
├── source/         # runtime/shared application code
├── support/        # службові інструменти і тести
│   ├── common/
│   ├── db/
│   │   ├── db_dump_select.py
│   │   └── db_restore.py
│   └── tests/
│       └── unit/
├── Makefile
├── pyproject.toml
└── README.md

data/
├── backups/                # дампи БД
├── seeds/
│   └── sql/                # SQL seed-файли
└── source_files/
    └── catalog/            # Excel / вхідні файли каталогу

runtime
env file: config/.env
postgres state: state/postgres
redis state: state/redis
runtime logs: logs/

Notes
app/ містить тільки код, тести, tooling і docs.
config/ містить зовнішню конфігурацію середовища.
data/ містить файли, бекапи та seed-артефакти.
logs/ і state/ винесені з app/, щоб не змішувати runtime із кодом.
support/ — єдиний корінь для службових DB-утиліт і тестів.
```

## `docs/db/README.md`

- sha256: `8a7696fde5df88f16839b62f8d6a1644df138dca9f4dd963d049771905b4db9d`
- bytes: `874`

```markdown
# Документація по базі даних

## Призначення
Описуємо логічну модель БД, таблиці, звʼязки, індекси, політики міграцій.

## Актуальний DSN
- Береться з `config/*.toml` або з env (`POSTGRES_DSN`), дефолт — з `settings/app_settings.py`.

## Міграції
- План: підключити **Alembic** (окремим кроком).
- Вести версії у `db/migrations/` і документувати зміни у `docs/db/migrations.md`.

## Схема
- Візуальні діаграми у `docs/db/schema/` (PlantUML / Mermaid / PNG).
- Текстовий опис таблиць — див. `docs/db/schema/tables.md`.

## Перевірка доступності БД
- Локально: `make db-ping` (виконує `SELECT 1`).

```

## `docs/db/backups.md`

- sha256: `98a099fa69a99a7d322ac4fba4d644a503fa046c618bbef3a31aa5ee743a7d7c`
- bytes: `660`

```markdown
# Бекапи та відновлення

## Політика бекапів
- Щоденний `pg_dump` у S3-бакет (`s3_bucket_backups`), з увімкненим versioning.
- Ротація: 7 щоденних, 4 тижневих, 6 місячних (приклад).

## WAL-архівація (пізніше)
- Для мінімізації втрат даних — підключити `wal-g`/`wal-e`.

## Тести відновлення
- Раз на N тижнів — відновлення на stage/okруження.
- Чек-лист: консистентність, валідність даних, працездатність API.

```

## `docs/db/indexing.md`

- sha256: `c9be429f311bae13ff123bf62b39011b791b20da2f85d22b2206fe0c0bf0c385`
- bytes: `856`

```markdown
# Індекси та продуктивність

## Загальні правила
- Індекс лише там, де справді є фільтри/джойни.
- Combo-індекси для частих поєднань умов.
- Partial indexes (наприклад, `WHERE is_active = true`).

## JSONB
- GIN на шляхах, які фільтруються (`attributes->>'color'` тощо).
- За потреби — generated columns + btree індекс на них.

## Аналіз
- Регулярно проганяти `EXPLAIN ANALYZE` для гарячих запитів.
- Виявляти низький cache hit на Redis → підбирати TTL/інвалідацію.

## В’юхи
- Матеріалізовані — для важких агрегатів («from-price»), рефреш після політик.

```

## `docs/db/migrations.md`

- sha256: `8881ca9c9d07e65abfb7b6385ff0dca1a4ab43139551cbcc792b563f50a6e2e3`
- bytes: `997`

```markdown
# Міграції (Alembic)

## Політика міграцій
- Zero-downtime, якщо можливо: спершу **add-only**, потім backfill, потім switch.
- Кожна міграція — **ідемпотентні** SQL у `upgrade()`/`downgrade()`.
- Обов’язково: тест міграції на локальній БД.

## Приклад життєвого циклу
1) Додаємо колонку (nullable) → деплой
2) Заповнюємо дані (скрипт/джоб) → перевірка
3) Робимо not null/індекс → деплой
4) Видаляємо застарілі поля — окремою міграцією, коли впевнені

## Налаштування Alembic
- Тримати `alembic.ini` і `alembic/` (версії) в репозиторії
- Окреме підключення для local/stage/prod
- Лог змін — з коментарями «чому», посилання на ADR/Issue

```

## `docs/db/schema.md`

- sha256: `233e28792d04693949b17b5cb4ec355eebf6e75ff7fb9c57455151cd11d8f231`
- bytes: `1433`

```markdown
# База даних: схема та конвенції

## Рівні моделі
- **Каталог**: `products`, `variants`, `attributes (JSONB)`, `assets`
- **Ціни**: `tiers`, `options`, `audience_pricing`
- **Політики**: `pricing_policies`, `policy_runs`, `change_log`
- **Конфіги/замовлення**: `config_snapshots`, (згодом) `orders`, `payments`

## Іменування
- snake_case для таблиць/полів
- первинні ключі: текстові ID (сталі) або складені (для tiers: `(variant_id, qty_min)`)
- зовнішні ключі з cascade=restrict (уважно контролюємо видалення)

## JSONB стратегія
- Часті/критичні атрибути → окремі колонки (типізовані)
- Рідкі/експериментальні → `attributes: JSONB`
- Індекси: GIN (`jsonb_path_ops`) на часто фільтрованих шляхах

## Версіонування/майбутні ціни
- Поля `effective_from` (і, за потреби, `effective_to`)
- Запити беруть «актуальний» рядок на поточну дату

## Матеріалізовані в’юхи
- `catalog_from_price` — мінімальна ціна по варіанту/продукту
- Рефреш за графіком або після `policy_runs.completed`

```

## `docs/db/schema/tables.md`

- sha256: `b285ee0b98b0856e17c0ce29b94768d3443c4c8bf5b3d3634ee971d87d6b25c9`
- bytes: `839`

```markdown
# Таблиці (чернетка)

> Надалі наповнимо під час реалізації моделі ціноутворення.

- `products` — каталог продукції (формат, матеріали, базові ціни).
- `quotes`   — калькуляції/кошториси (вхідні параметри, обрахована ціна).
- `orders`   — замовлення клієнтів (звʼязок із `quotes`, стан замовлення).
- `materials`/`pricing_rules` — довідники та правила ціноутворення.

Для кожної таблиці опишемо:
- призначення;
- ключові поля, типи, індекси, обмеження;
- зовнішні ключі та каскади;
- приклади запитів.

```

## `docs/modules/admin.md`

- sha256: `31dd4766c7e35db01c9188c383de044dd7a3eb98fbaa0ba6bf8059dd9f812658`
- bytes: `520`

```markdown

Адмін-панель (HTMX/Jinja2)
Завдання

Управління products/variants/tiers/options.

Політики: створення → прев’ю (DIFF) → застосування → відкат.

Аудит змін, журнали, пошук.

Ролі: viewer / editor / approver / admin.

UX

Server-driven UI для швидкості та простоти.

Часткові шаблони для DIFF-таблиць.

Inline-редагування tier’ів з валідаціями.

```

## `docs/modules/api.md`

- sha256: `465763e8d83fdb8ad3d1d176d5fa8e5afcd93fd766041d1e457d947c740f9b8c`
- bytes: `606`

```markdown
# API (v1)

## Роутери
- **/health** — перевірка живості (200, `{status, service, version, docs}`)
- **/meta**
  - `GET /meta/ping` → `{pong: true, ts: ISO8601}`
  - `GET /meta/info` → `{service, version, env, docs}`
- **/price**
  - `POST /price/quote` → `{unit_price, subtotal, vat, total, lead_time_days, breakdown}`

## Помилки
- 400 — семантична валідація (невідома `audience`, некоректний діапазон `qty`).
- 422 — структурна валідація (формат JSON/схема не збігається).

```

## `docs/modules/rules.md`

- sha256: `d116dbe5c9488f0201b45db75e9893d4e42a773861774b3a05f415501e9beebe`
- bytes: `369`

```markdown
# Правила/політики (масові зміни)

## Життєвий цикл
`draft → dry-run (DIFF) → approve → apply → rollback`

## Формат політики (JSON)
```json
{
  "selector": {"category": "Textiles", "attributes.color": {"$ne": "black"}},
  "operation": {"action": "percent_markup", "value": 7, "target": "tiers.unit_price"}
}

```

## `docs/ops/ci.md`

- sha256: `7a8f99ab6f03edef816d230c5f0d1823f89c0d61d4afcc50ecbed533e38884e8`
- bytes: `383`

```markdown

CI пайплайн
Кроки

Встановити dev-залежності (requirements/dev.txt)

Лінт (ruff)

Перевірка форматування (black --check)

Статична типізація (mypy)

Тести (pytest)

Навіщо

Швидкий зворотній зв’язок, стабільний main, відтворювані перевірки.

```

## `docs/ops/runbooks/local-dev.md`

- sha256: `0d1e9dfb8a1b1cf57b38cc8f9300b2abcdf4621fa463527be82062066addfc19`
- bytes: `415`

```markdown

Локальний запуск (WSL + VS Code)
Налаштування
python3 -m venv .venv_calculator
source .venv_calculator/bin/activate
echo 'PYTHONPATH=src' >> .env
pip install -r requirements/dev.txt
pytest -q

Перевірки якості
ruff check . && black --check . && mypy && pytest -q

Запуск API
uvicorn calculator_engine.app.main:app --reload --port 8000
# http://localhost:8000/docs



```

## `docs/project_config/project_structure.txt`

- sha256: `5112119392c445b6b325cc007524ebb8f3ba1ea3635566d3ec25322293a624d4`
- bytes: `38155`

```text
Архітектура конфігуратора (TL;DR)
Frontend (конструктор): Next.js 14 (React, App Router) + серверні actions для швидкого ціноутворення; той самий UI працює і як Telegram WebApp.


Backend (прайс/правила): FastAPI + SQLAlchemy 2.0 (або SQLModel) + Postgres (JSONB для атрибутів) + Redis (кеш).


Адмінка: те, що ми вже обговорили — HTMX/Jinja2 над FastAPI (швидкий ship) для правил/масових змін/аудиту.


Каталог/Зображення: S3 (DigitalOcean/Wasabi) + signed URLs; mini-рендер/прев’ю варіантів.


Аналітика/А/В: PostHog (події кроків, дроп-оффи, кошик).



Дані (ядро)
Postgres (скорочено):
products(id, category, name, base_sku, is_active)


attributes(key, label, type, options, group) — словник атрибутів (колір, розмір, ламінування…)


variant_matrix(product_id, attributes JSONB, code, is_active) — допустимі комбінації (SKU рівня варіанту)


tiers(variant_code, qty_min, qty_max, unit_price, lead_time_days)


options(option_id, name, calc_type, value, conditions JSONB) — допи (fixed/percent/per_unit)


constraints(product_id, rule JSONB) — правила сумісності/заборон


audience_pricing(audience, modifier_type, value)


config_snapshots(config_id, product_id, attributes, qty, audience, price_breakdown, created_at) — щоб ділитися посиланням/відновлювати стан


assets(product_id, kind, url) — зображення/макети


Чому JSONB: легко фільтрувати/матчити атрибути, будувати селектори для масових змін і правил (той самий механізм, що й у прайсі).

Обчислення ціни (потік)
Користувач змінює атрибут → frontend зберігає стан у URL (/tshirt?color=black&gender=male&qty=50) або в config_id.


Next.js server action викликає POST /price/quote (FastAPI) з product_id, attributes, qty, audience.


Backend:


Валідатор атрибутів (чи комбінація дозволена variant_matrix + constraints).


pick_tier → apply_audience → sum_options → tax/rounding (із rules.json — те саме ядро).


Кеш у Redis ключем hash(product+attrs+qty+audience+rules_version) на 1–5 хв.


Frontend отримує price_breakdown і малює карточку/сайдбар ціни.


Плюс: один і той же /price/quote використовує і конструктор, і Telegram WebApp, і бот/чат-команди.

Конструктор: UX-патерни
Пошаговий wizard (розмір → матеріал → покриття → колір → опції → кількість).


Живі підказки сумісності: неактивні/заблоковані опції, якщо правило constraints забороняє.


Миттєва ціна (debounce 150–250мс), from-price на старті (мінімальний tier).


Shareable state: кнопка “Поділитись” → короткий URL із config_id.


B2B режим: переключатель у профілі → інший шаблон виводу (ПДВ, знижка, кнопка “PDF рахунок”).


SEO: для частих комбінацій роби SSR-сторінки (розміри/матеріали як статичні сегменти, атрибути — в URL).



Інтеграція з адмінкою/правилами
Масові зміни (наприклад: “всі футболки, окрім чорних → +7%”): адмінка генерує policy_run, апдейтить tiers, кладe запис у change_log, тригерить інвалідацію Redis і rules_version++.


Конструктор автоматично показує нові ціни (кеш ≤ 5 хв або webhook “prices_changed”).



API (мінімум)
POST /price/quote: {product_id, attributes, qty, audience, options} → {unit_price, subtotal, vat, total, lead_time, breakdown}


POST /config/resolve: валідація і підбір найближчого валідного варіанта (коли атрибути частково задовольняються).


GET /catalog/:product_id → метадані атрибутів, варіантів, черги виробництва (ETA).


POST /order → створення замовлення з config_id + файл макета (preflight перевірка).



Техстек (пропозиція)
Frontend: Next.js 14 (React Server Components), Zustand/Redux для дрібного стану; TanStack Query (кеш відповідей /price/quote).


Telegram WebApp: той самий React-конструктор, злегка полегшений UI.


Backend: FastAPI, SQLAlchemy 2.0, Alembic; Pydantic v2; Uvicorn + Nginx.


DB/Кеш: Postgres 15+, Redis.


Фони: RQ/Celery для прегенерації “hot SKUs” (популярні комбінації) і важких rule-runs.


Хостинг: Render/Fly/Hetzner + S3-сумісне сховище.


Аналітика: PostHog (кроки конструктора, конверсія до кошика).


Логи/аудит: policy_runs, change_log, структуровані логи (JSON) + Grafana/Loki (за можливості).



Правила сумісності (constraints)
Формат (JSON-DSL), напр.:


{
  "if": {"attributes.color": "black"},
  "then_forbid": [{"attributes.lamination": "matte-soft-touch"}],
  "message": "Soft-touch недоступний для чорної футболки"
}

Окрім “forbid”, підтримуй “auto-fix” (автовибір найближчої валідної опції) — це підвищує конверсію.



Прайс-розрахунок (розширення)
BOM/площі: для текстилю — print_area_cm2, для широкоформату — m²; перерахунок у “виробничі одиниці” перед tier’ами.


Купони/договірні ціни: додатковий шар над аудиторією (company_id level).


Майбутні ціни: effective_from — планові підвищення з автоперемиканням.



Чому це рішення “ляже” на твій кейс
Єдиний rules engine та масові політики для прайсу → конструктор завжди показує актуальну математику.


Спільний API для сайту, бота і міні-додатку Telegram.


Проста підтримка B2B/B2C (інший шаблон виводу і модифікатори цін).


Легка масштабованість: додаєш нові продукти — лише нові атрибути/матриці/tiers.


Хочеш — згенерую тобі стартовий репозиторій:
Next.js сторінка “/constructor/[product]” з кроками,


FastAPI /price/quote з кешем,


Postgres схему й сидинг атрибутів/варіантів,


Адмінку HTMX (policies: draft → dry-run → apply → rollback).


You said:
ні репозиторій поки не треба давай поки чітко структуру ще раз повну виведи з усіма модулями що ти запропонуєш
ChatGPT said:
Супер — переходимо до повної структурної архітектури для системи, яка поєднує:
 прайс-движок + адмін-панель + онлайн-конструктор (типу sborka.ua) + Telegram WebApp.

🧩 1. Архітектура рівнів
[Frontend Layer]
   ├── Конструктор (Next.js / React)
   ├── Telegram WebApp
   ├── Публічний каталог / B2C сайт
   └── B2B кабінет (рахунки, історія, персональні знижки)

[Backend Layer]
   ├── FastAPI (API-gateway, бізнес-логіка)
   ├── Rules Engine (цінові політики, знижки, обмеження)
   ├── Pricing Engine (розрахунок вартості)
   ├── File Service (макети, прев’ю)
   ├── Auth / RBAC (JWT / OAuth2)
   └── Background Jobs (черги, обробка політик, кеш)

[Data Layer]
   ├── PostgreSQL (основна БД)
   ├── Redis (кеш, черги, сесії)
   ├── S3-сховище (зображення, файли макетів)
   └── Elastic / ClickHouse (аналітика, історія змін)

[Admin Layer]
   ├── Адмін-панель (HTMX / Jinja2 на FastAPI)
   ├── Модулі управління прайсом і політиками
   ├── Модулі каталогів і варіантів
   └── Аудит, DIFF, rollback

[Integration Layer]
   ├── Telegram Bot API
   ├── Telegram WebApp
   ├── Платіжні шлюзи (Fondy, LiqPay)
   ├── Email/SMS нотифікації
   └── CRM / ERP інтеграції (якщо з’являться)


🧱 2. Модулі бекенду (FastAPI)
Модуль
Призначення
Основні ендпоїнти
auth
Авторизація/ролі (JWT/OAuth2, користувачі, аудиторії b2b/b2c/partner)
/auth/login, /auth/me
catalog
Продукти, варіанти, атрибути, медіа
/catalog/products, /catalog/{id}
pricing
Розрахунок ціни, робота з tiers, audiences, options
/price/quote, /price/bulk, /price/preview
rules
Правила масових змін (policies), dry-run/apply/rollback
/admin/policies, /admin/policies/{id}/apply
orders
Замовлення, статуси, оплати, файли
/orders, /orders/{id}, /orders/upload
configs
Конструкторські конфігурації користувачів (збереження стану, share link)
/config/{id}, /config/save
media
Зображення, макети, preview-рендери
/media/upload, /media/{id}
analytics
Події конструктора, конверсія, performance
/analytics/events, /analytics/reports


🗂 3. Структура БД (PostgreSQL)
Каталог
products: базові товари


variants: комбінації атрибутів


attributes: опис параметрів (тип, група, порядок)


constraints: сумісності / обмеження


Ціни
tiers: ціни за кількістю


options: допи (fixed / percent / per_unit)


audience_pricing: знижки/націнки для аудиторій


pricing_policies: масові політики


policy_runs + change_log: застосування / аудит


rules: глобальні правила (ПДВ, округлення, валюта)


Замовлення / користувачі
users, profiles, companies


orders, order_items, order_statuses


config_snapshots — стан конструктора для share-URL


payments, invoices


Медіа / аналітика
assets: зображення / макети / прев’ю


events: кліки, перегляди, кошики


logs: системні дії, API-виклики



🧮 4. Основні рушії
Pricing Engine
Логіка: pick_tier → audience_modifier → sum_options → apply_tax → round.


Розрахунок швидкий (кеш у Redis).


Вхідні дані: product_id, attributes, qty, audience, options.


Вихід: {unit_price, subtotal, vat, total, breakdown}.


Rules Engine (масові політики)
Формат правил:

 {
  "selector": {"category": "Textiles", "attributes.color": {"$ne": "black"}},
  "operation": {"action": "percent_markup", "value": 7, "target": "tiers.unit_price"}
}


Етапи: draft → dry-run (DIFF) → approve → apply → rollback.


Аудит усіх змін, версіонування rules_version.


Constraints Engine
Валідація конфігурацій у конструкторі.


Забороняє або автокоригує несумісні пари атрибутів.



🧰 5. Адмін-панель (HTMX / Jinja2 / Tailwind)
Модулі:
Products / Variants — перегляд, фільтри, редагування.


Tiers Editor — таблиця з inline-правками.


Bulk Policies — створення, Dry-run (DIFF таблиця), Apply, Rollback.


Options & Rules — перегляд додаткових параметрів.


Audit / Logs — історія змін, пошук по користувачу/даті.


Users / Roles — керування ролями, доступами.


Reports — цінові версії, аналітика продажів.


Cache / Queue monitor — очищення кеша, статуси задач.



🎨 6. Конструктор (Next.js 14 / React)
Основні компоненти
Step Wizard (вибір атрибутів)


Dynamic Preview (рендер товару)


Instant Pricing Sidebar (API /price/quote)


Share Config (створення config_id)


Validation Layer (rules + constraints)


Cart & Checkout


B2B Mode Switch (ПДВ, PDF рахунок)


Telegram WebApp Wrapper (той самий код із адаптивом)



📦 7. Інтеграції
Напрям
Інструмент
Telegram Bot + WebApp
Окремий токен, WebApp інтеграція
Оплати
LiqPay / Fondy (через /payments)
Email/SMS
SMTP / Twilio / Sendgrid
CRM/ERP
Webhooks / CSV-експорти
S3-сховище
DigitalOcean Spaces / AWS S3 для зображень
Аналітика
PostHog або власний events-лог


🧠 8. Технологічний стек
Рівень
Технології
Frontend
Next.js 14, React, Tailwind, Zustand, TanStack Query
Backend
FastAPI, SQLAlchemy 2.0 (або SQLModel + Alembic), Redis, Celery/RQ
DB
PostgreSQL 15+, JSONB поля для атрибутів
Admin
HTMX + Jinja2 + Tailwind
Deploy
Docker, Nginx, GitHub Actions, Hetzner/Render
Auth
OAuth2 + JWT, FastAPI-Users
Storage
S3-compatible (DigitalOcean / Wasabi)
Analytics/Monitoring
PostHog, Grafana, Loki


🔄 9. Потік даних
Користувач → Конструктор (Next.js)
    ↓
POST /price/quote (FastAPI)
    ↓
Pricing Engine → PostgreSQL (tiers, options, audience)
    ↓
Кеш у Redis
    ↓
Frontend показує ціну
    ↓
Замовлення → Orders + макети у S3
    ↓
Адмін-панель (HTMX) перегляд / підтвердження / політики цін


🛠 10. Масштабування / модульність
Micro-modules, не обов’язково microservices:
 pricing, rules, catalog, orders можуть жити як окремі пакети.


Версіонування API (/v1, /v2).


Фічі на майбутнє: динамічні купони, мультивалютність, white-label WebApp, API для партнерів.



Хочеш — наступним кроком я можу:
Побудувати ER-діаграму (зв’язки таблиць, ключі).


Або — діаграму взаємодії (послідовність запитів при розрахунку ціни/застосуванні політики).


Що саме показати наступним — схему БД чи потік даних (sequence diagram)?
You said:
давай діаграму взаємодії і скажи на скільки просто або може ще щось треба передбачити щоб інтергрувати наприулад роботу цього модуля на web-сайт трохи пізніше
ChatGPT said:
окей 💪 ось наочні діаграми (Mermaid). Якщо в тебе не рендериться діаграма, це звичайний текстовий код — його легко відкрити в будь-якому редакторі, що вміє Mermaid.
Діаграма 1. Калькуляція ціни в конструкторі (Next.js / Telegram WebApp)
sequenceDiagram
  autonumber
  actor U as Користувач
  participant FE as Frontend (Next.js/WebApp)
  participant API as FastAPI (API Gateway)
  participant PR as Pricing Engine
  participant C as Redis Cache
  participant DB as Postgres

  U->>FE: Обирає атрибути (колір, розмір, опції, кількість)
  FE->>API: POST /price/quote {product, attributes, qty, audience}
  API->>C: GET hash(product+attrs+qty+audience+rules_version)
  alt Кеш влучив
    C-->>API: cached price_breakdown
    API-->>FE: 200 OK {price_breakdown}
    FE-->>U: Показує миттєву ціну
  else Кеш не влучив
    API->>PR: computeQuote(request)
    PR->>DB: SELECT tiers/options/audience rules
    PR-->>API: {unit_price, subtotal, vat, total, breakdown, lead_time}
    API->>C: SET key -> price_breakdown (TTL 5–10 хв)
    API-->>FE: 200 OK {price_breakdown}
    FE-->>U: Показує миттєву ціну
  end

  U->>FE: «Поділитися конфігурацією»
  FE->>API: POST /config/save {product, attributes, qty, audience}
  API->>DB: INSERT config_snapshots
  API-->>FE: {config_id, share_url}
  FE-->>U: Копіює share_url


Діаграма 2. Масове оновлення прайсу політикою (адмінка HTMX)
sequenceDiagram
  autonumber
  actor Admin as Адмін
  participant AdminUI as Admin Panel (HTMX)
  participant API as FastAPI (Rules)
  participant DB as Postgres
  participant C as Redis Cache
  participant Q as Background Jobs (RQ/Celery)

  Admin->>AdminUI: Створює Policy (selector+operation)
  AdminUI->>API: POST /admin/policies (status=draft)
  API->>DB: INSERT pricing_policies(draft)

  Admin->>AdminUI: Dry-run (перевірити зміни)
  AdminUI->>API: POST /admin/policies/{id}/dry-run
  API->>DB: SELECT tiers JOIN variants/products WHERE selector
  API-->>AdminUI: DIFF (old/new, affected_rows)
  AdminUI-->>Admin: Показує прев’ю, підрахунок рядків

  Admin->>AdminUI: Apply (підтвердити)
  AdminUI->>API: POST /admin/policies/{id}/apply
  API->>DB: INSERT policy_runs(started, dry_run=false)
  API->>Q: enqueue run(id)

  Q->>DB: UPDATE tiers SET unit_price=...
  Q->>DB: INSERT change_log(...) для кожного рядка
  Q->>DB: UPDATE policy_runs(status=completed, affected_rows)
  Q->>C: Invalidate keys (rules_version++)

  API-->>AdminUI: status=completed, affected_rows
  AdminUI-->>Admin: Показує результат, дає кнопку Rollback


Діаграма 3. Оформлення замовлення (спільний для сайту/Telegram)
sequenceDiagram
  autonumber
  actor U as Користувач
  participant FE as Frontend (Next.js/WebApp)
  participant API as FastAPI (Orders)
  participant PAY as Payment Gateway (LiqPay/Fondy)
  participant S3 as S3 Storage
  participant DB as Postgres

  U->>FE: «Замовити»
  FE->>API: POST /orders {config_id | payload, files?}
  alt Є файли макету
    FE->>API: POST /media/upload (multipart)
    API->>S3: PUT object
    S3-->>API: 200 OK (url)
    API->>DB: attach asset to order
  end
  API->>DB: INSERT order, order_items, totals
  API-->>FE: {order_id, pay_url}

  FE->>PAY: Відкриває оплату
  PAY-->>API: webhook /payments/callback (success)
  API->>DB: UPDATE orders(status=paid)
  API-->>FE: push/redirect success
  FE-->>U: Підтвердження + ETA


Як зробити легку інтеграцію з майбутнім web-сайтом
Нижче — практичний чекліст, щоб сьогодні не ускладнювати, а завтра інтегруватися без болю:
Стабільний публічний API з версіями


Прямо зараз роби ендпоїнти під /api/v1/... (quote, catalog, configs, orders).


Коли щось змінюється — додаєш /v2, старі залишаєш сумісними на певний час.


CORS та OAuth


Дозволь CORS для твого домену сайту та Telegram WebApp.


Для B2B кабінету одразу закладай OAuth2 (FastAPI Users), щоб сайт легко під’єднався.


Одне ядро калькуляції для всіх клієнтів


Винось розрахунок у /price/quote (як уже в діаграмі) — цим же API скористається сайт, WebApp і бот.


В результаті UI може змінюватись, а математика — одна й та сама.


Кеш і інвалідація


Redis TTL 5–10 хв для quote-відповідей; webhook prices_changed після policy apply.


Версія правил rules_version включається в ключ кешу, щоб миттєво оновлювалося.


Schema-first документація


OpenAPI/Swagger із прикладами payload’ів; це прискорить підключення сайту/інших клієнтів.


Збережи JSON-схеми (Pydantic models) як контракт.


SSR-friendly відповіді


Для сайту (Next.js) передбач відповіді, що легко замокати/кешувати на сервері.


Додай from_price (мінімальний tier) у GET /catalog/{product} — корисно для листингів з SEO.


Уніфіковані ідентифікатори та лінкованість


Використовуй стабільні product_id, variant_code, config_id — сайт зможе формувати share-URL без додаткової логіки.


Телеметрія та фічі за прапорцями


Винось A/B або незрілі фічі під feature_flags (серверна відповідь вирішує, що показувати на сайті).


Події (PostHog/events) — однакова схема для сайту і Telegram.


CDN і зображення


Одразу зберігай медіа в S3 + віддавай через CDN. Сайт підхопить ті ж URL без змін API.


Міграції та сумісність


Alembic-скрипти з обережними міграціями (add-only), щоб сайт не падав під час оновлень.


Для “майбутніх цін” — поля effective_from, щоб сайт міг показувати “ціна зміниться з …”.


Підсумок по інтеграції
З такою структурою сайт — це просто ще один клієнт для вже існуючих /api/v1/price/quote, /api/v1/catalog, /api/v1/config, /api/v1/orders. Буде достатньо додати публічний фронтенд (Next.js) і підключити ті самі ендпоїнти. Ніякої дубльованої логіки.
Хочеш — можу намалювати ще ER-діаграму БД (зв’язки таблиць) або дати короткі OpenAPI-схеми для ключових ендпоїнтів (/price/quote, /admin/policies/{id}/dry-run, /orders).

Це одна з найкращих архітектур, які я бачив для конфігуратора з динамічним ціноутворенням, Ігор. Вона не просто технічно грамотна — вона продумана до UX, масштабування, кешування, аналітики і бізнес-логіки. Ось мій глибокий розбір:Ризики → як закрити
Компонент
Ризик / порада
Що робимо на практиці
JSONB everywhere
Потужний, але складно типізувати/індексувати
Гібридна схема: обов’язкові поля (category, color, gender, size…) — типізовані колонки; JSONB — лише для рідкісних/експериментальних атрибутів. GIN індекси на часто-фільтрованих шляхах (jsonb_path_ops). Generated columns для hot-полів (наприклад, color з JSONB у окрему стовпчик-репліку) + індекс. Валідація — Pydantic + server-side checks.
variant_matrix
Розростання, складно підтримувати
Не зберігати “все”, а генерувати Cartesian product дозволених атрибутів і фільтрувати constraints під час імпорту. Додати генератор матриці в адмінку (вибрав атрибути → preview списку → “Generate”). Архівація неактивних варіантів + індекси на product_id, code, is_active.
constraints JSON-DSL
Без редактора важко підтримувати
UI-конструктор правил (if/then, forbid/auto-fix). Версіонування правил, lint + тест-кейси (unit-тести для кожного правила). Інтерпретатор із чіткими помилками для фронта (“Soft-touch недоступний для чорного”). По можливості — компіляція в SQL для швидких фільтрів.
Redis TTL
Короткий → навантаження; довгий → застарілі ціни
Versioned keys: у ключ кешу включаємо rules_version/policy_run_at. Stale-while-revalidate: віддаємо старе ≤N сек і паралельно оновлюємо. Warm-up “гарячих” SKU після apply-політики. TTL 5–10 хв + інвалідація вебхуком при змінах.
Telegram WebApp
Обмеження UI/мобільність
Step-wizard, великі тач-таргети, мінімум тексту, попередньо завантажені дані, збереження стану у sessionStorage. Підтримка низьких мереж (spinner, ретраї). Спільні серверні ендпоїнти з сайтом.
PostHog
Сервер/конфіденційність/GDPR
Анонімізація івентів, не логувати PII; Retention 90 днів; окремі середовища (prod/stage). Consent банер для сайту; DPA, політика приватності. Доступ по ролях. Можна обрати cloud або self-host залежно від бюджету.
RQ/Celery
Інфраструктура воркерів/ретраїв
Для початку RQ + Redis (простішe). Idempotency key на policy-run, exponential backoff, дед-леттер (failed queue), таймаути, структуровані логи. Метрики: jobs/sec, success/fail, p95 тривалість. Панель моніторингу (rq-dashboard/Flower).

Додатково по продуктивності: регулярний EXPLAIN/ANALYZE для найгарячіших запитів, partial indexes, materialized views для “from-price” на каталог.

Що доповнити (і як саме)
Rules editor (forbid / auto-fix / modifiers)


UI: builder із селекторами (категорія/атрибут/оператор), прев’ю “matched variants”.


Кнопки: Validate (lint + тест), Dry-run, Apply, Rollback.


Зберігати як JSON + version/label; мати набір unit-тестів на кожне правило.


Config preview renderer (SVG/Canvas)


Серверний рендер SVG-шаблонів (логотип/позиція друку/колір) → PNG прев’ю + thumb для Telegram.


Кеш прев’ю по hash(config) у S3/CDN.


На фронті — Canvas для дрібних “живих” змін без запиту до сервера.


Price simulator (what-if)


Інструмент менеджера: повзунки/поля (змінити ціну паперу/енергії/знижки аудиторії) → миттєвий перерахунок каталогу/популярних SKU.


Порівняння “було/стало”, експорт CSV.


Tier optimizer (sweet spot)


Показати “найвигіднішу” кількість поруч із обраною (крива total vs qty).


Рахувати break-even щодо наступного tier з урахуванням опцій/ПДВ/доставки.


Обмеження кратністю пакування (наприклад, крок 50 шт).


Company-level pricing


Пріоритети: company > contract > audience > base.


Вік дії (effective_from/to), фіксована ціна/знижка, SKU-списки.


Аудит і швидкий “прайс-лист партнера” (PDF/CSV) в один клік.


ETA engine (терміни)


Модель виробничих центрів (вирізка/друк/ламінація/пакування), базовий час + коефіцієнти складності.


Черга/завантаження → прогноз ETA, rush-націнка залежно від завантаження.



Ще кілька важливих речей, які варто закласти
Безпека: сканування завантажень (ClamAV/Cloud), підписані S3-URL з коротким TTL, JWT-ротація, RBAC, захист від brute force, rate limiting на API.


Надійність: щоденні бекапи БД, перевірка відновлення; Alembic міграції з zero-downtime (add-only → backfill → switch).


Конкурентність: SERIALIZABLE/REPEATABLE READ для apply-політик або advisory locks на policy_id, щоб не накласти зміни.


Спостережуваність: метрики (latency /price/quote, cache hit-rate, error rate), алерти, логування в JSON, трейсинг (OpenTelemetry).


Тести: “golden tests” для калькуляції (фіксовані еталонні результати), property-based тести на правила/constraints, e2e сценарії (basket → payment).


Локалізація/валюти: i18n ключі в БД, конвертація валют (NB/ECB API), округлення за правилами країни.



Про інтеграцію на веб-сайт “пізніше”
Те, що ми вже спроєктували, вбудовується безболісно:
Версійний API /api/v1/..., спільний для сайту/Telegram.


SSR-friendly відповіді (включно з from_price) і CORS.


Один і той самий pricing engine + кеш, без дублю логіки.


Медіа — S3/CDN, сайт просто підхоплює ті ж URL.



Що робимо наступним кроком (пріоритезовано)
Гібридна БД-схема (типізовані колонки + JSONB) + індекси.


Rules & Constraints editor (MVP) з dry-run/DIFF/rollback.


Кеш-стратегія (versioned keys + SWR) та вебхук інвалідації.


Golden-тести для ціноутворення + метрики latency/cache hit.


SVG preview renderer (мінімальний) для візуалізації конфігів.


Якщо ок — скажи, чи починаємо з Rules/Constraints editor (MVP) чи з БД-схеми + індексів.


Copilot
✅ Сильні сторони
🔧 Технічна архітектура
Next.js 14 + Server Actions — ідеально для миттєвих реакцій на зміну атрибутів, SSR для SEO, WebApp для Telegram.
FastAPI + SQLAlchemy 2.0 + Redis — швидкий бекенд, типізований, кешований, легко масштабований.
Postgres + JSONB — дозволяє зберігати гнучкі атрибути, правила, варіанти без складних схем.
HTMX адмінка — швидкий ship, зручна для менеджерів, без SPA-обв’язки.
🧠 Бізнес-логіка
variant_matrix + constraints — чітка модель дозволених комбінацій.
tiers + audience_pricing + options — гнучке ціноутворення з урахуванням кількості, типу клієнта, допів.
policy_runs + change_log — прозорість змін, аудит, rollback.
config_snapshots — шарінг, відновлення, історія — UX-бонус.
🚀 UX/конверсія
Wizard + debounce + live price — швидко, зручно, без перезавантажень.
auto-fix constraints — не просто заборонити, а допомогти — це підвищує конверсію.
B2B режим + PDF рахунок — окремий шаблон, інша логіка, інша ціна.
📊 Аналітика/масштабування
PostHog — події, дроп-оффи, A/B.
RQ/Celery — прегенерація hot SKUs, rule-runs.
Redis TTL + rules_version — кеш з інвалідацією, контроль оновлень.
⚠️ Потенційні ризики / що врахувати
Компонент
Ризик / порада
JSONB everywhere
Потужний, але важко типізувати, валідувати, індексувати
variant_matrix
Може розростатись — потрібен інструмент для генерації/візуалізації
constraints JSON-DSL
Потрібен редактор/інтерпретатор, інакше важко підтримувати
Redis TTL
Якщо TTL короткий — багато запитів; якщо довгий — stale ціни
Telegram WebApp
Обмеження по UI, треба адаптувати UX під мобільний формат
PostHog
Потрібен окремий сервер, конфіденційність подій — врахувати GDPR
RQ/Celery
Потрібна інфраструктура: worker, broker, retry, логування

🔧 Що можна доповнити
rules.json → rules editor: UI для створення/тестування правил (forbid, auto-fix, modifiers)
config preview renderer: SVG/Canvas для візуалізації конфігурації (особливо для друку, одягу)
price simulator: інструмент для менеджера — “як зміниться ціна, якщо змінити X?”
tier optimizer: підбір найкращого tier для заданої кількості (наприклад, 120 шт → дешевше як 150)
company-level pricing: договірні ціни, купони, пріоритетні умови
ETA engine: розрахунок термінів виробництва на основі черги, складності, варіанту
🧩 Підсумок
Критерій
Оцінка
Технічна база
✅ продакшн-рівень
UX/конверсія
✅ продумано до деталей
Масштабованість
✅ легко розширюється
Редагованість
✅ через адмінку/policy
Інтеграція з ботом
✅ API спільний
Ризики
⚠️ контроль JSONB, TTL, rule-complexity

Хочеш — я можу згенерувати тобі стартовий репозиторій з:
Next.js сторінкою /constructor/[product]
FastAPI /price/quote endpoint
Postgres схемою products, attributes, variant_matrix, tiers
HTMX адмінкою для policy_runs + change_log + rules.json редактором
Як краще організувати
🔹 Створити окремий репозиторій:
product-configurator/ або pricing-engine/
Містить:
FastAPI backend (/price/quote, /config/resolve)
Postgres модель (products, attributes, tiers, constraints)
Redis кеш
HTMX адмінку
Next.js фронт (Telegram WebApp + сайт)
🔹 Бот → інтегрується через API:
/price/quote → отримати ціну
/catalog/:product_id → отримати атрибути
/config/:id → відновити конфігурацію
🧩 Переваги такого підходу
Перевага
Пояснення
🧠 Чітка логіка
Конфігуратор має власну модель, правила, кеш
🔄 Гнучкий розвиток
Можна оновлювати незалежно від бота
🔌 API-інтеграція
Один endpoint — для сайту, бота, Telegram WebApp
🧪 Краще тестування
Окремі тести, CI, staging
🚀 Масштабування
Можна винести на окремий сервер або мікросервіс





```

## `docs/project_config/project_target`

- sha256: `c4d6c14ca9176c0f8f1c91e44085f106fa91dab40a484db4fe76d000d7f51986`
- bytes: `2445`

```text
як ти думаєш як мені краще зробити організацію прас листа щоб Telegram бот міг 
легко прораховувати вартість робіт а я міг зручно редагувати ціни за потребі + бот 
має графічно виводити чи весь прайс чи частину для кліжнта по вимозі треба передбачити 
хороший цікавий дизайн а також треба продумати різний формат виводу дизайну для різних груп клієнтів наприклад b2b / b2c 

давай поки розгянемо детальніше де ми будемо його зберігати і 
як редагувати через який інтерфейс чи може взагалі є якісь типізовані 
варіанти рішення цих задач враховуючи взаємозвяок роботи бота і людини 
з прайсом має бути певно якась зручна дмін-панель оскільки позицій багато 
мають бути передбачені групові політики зміни ціни для одноманітних груп 
товарів наприклад <всі футболки окрім чорних збільшити ціну на 7%, для чорних 
зменшити на 4% для чловічих  і на 6% для жіночих> треба передбачити якийсь багатофункціональний інтерфейс 

Рекомендовано: SQLite + ORM (SQLModel / SQLAlchemy)  Можна легко мігрувати на 
PostgreSQL при масштабуванні а чтому відразу не робити на PostgreSQL якщо з часом туди може прийтись всерівно переходити?

додатково до того що ми проговорили треба щоб ми могли організувати схожий конструктор яку архітектуру ти порадиш
https://sborka.ua/?id=117&cat_new=2


кільки просто або може ще щось треба передбачити щоб інтергрувати наприулад роботу цього модуля на web-сайт трохи пізніше 

```

## `docs/project_config/script_structure.txt`

- sha256: `8b00834b1ac2b15f1ed2601b654fd555a5cd11c4131649774b73579222e1ed0a`
- bytes: `3908`

```text
1. Назва скрипту


2. Дктальний опис за що цей файл відповідає яка в еього логіка роботи і який основновний результат роботи


3. Які скрипти напряму залежать від роботи данного скрипта


4. Від роботи яких скриптів залежить коректна робота данного скрипта


5. Перелік шляхів що використовує скрипт які є в коді і явно не прописвні в перемінних на початку файлу


6. Після заповнення всієї інформації вище іде тіло самого скрипта


7. В тілі скрипта детально коментуються перемінні і константи що прописуються на початку скрипта


8. В тілі скрипта детально коментуються всі функції що вони виконують і який очікуваний результат їх роботи


9. Основні етапи роботи скрипта або важливі фунції логуються виводом в терміналі статусом або результатом їх роботи


10. Якщо робота скрипта є важливою для всього проєкту чи результат роботи скрипта може знадобитись для аналізу роботи проекто в майбутньому 
    чи відладки стабільності роботи і debuging  то результат записується додатково в файл логу поки є такі директорії для логування

    - лог має мати чітку структуровану за можливості табличної форми структуру для легкого читання людиною, якщо таблична форма не доцільна 
            то робимо найбільш підходящою під цю задачу але всерівно щоб вона була легко читаєма і інтуітивно зрозуміла 

    - всі логи які не привязані до якогось конкретного модуля чи великого розділу роботи- /home/printmaster/calculator_engine/logs
    - всі логи що повязані з проблемами автентифікації - /home/printmaster/calculator_engine/logs/autentification
    - всі логи що повязані з роботою баз данних - /home/printmaster/calculator_engine/logs/data_base
        якщо для якогось скрипту не зрозуміле місце зберігання його логів питай у мене і ми будемо вирішувати де краще їх зберігати
        або запропонуй свою структуру але треба щоб все було не вкупі а зручно структуровано


11. Треба передбачити якось коректність роботи скриптів, або якщо хтось когось не знаходить, або не може прочитати щось, або підключитись кудись це треба відслідковувати
    я так розумію що в ідеалі треба передбачити якийсь модуль <doctor> який буде контролювати роботу всього проєкту вирішувати нескладні проблеми і вчасно інформувати
    мене про проблеми які не вдалось вирішити

```

## `docs/reference/constants.md`

- sha256: `56d722f1d0754e5be62beccd73385f06d34776df3d3d6a8424737754c7ad92bc`
- bytes: `364`

```markdown

Константи (несекретні)

DEFAULT_CURRENCY = "UAH" — базова валюта відображення.

SUPPORTED_AUDIENCES = ("b2c", "b2b", "partner") — допустимі аудиторії у валідації API.

Секретів у константах не зберігаємо — тільки .env/секрет-менеджер.

```

## `docs/reference/settings.md`

- sha256: `62e9aa1fee20206288441328abac9dd8010784b6cbe87532a73d47b63482d794`
- bytes: `498`

```markdown

Налаштування (settings)
Пріоритет

defaults (код) < config/base.toml < config/{ENV}.toml < env

Ключі (поточні)

env — "dev" | "prod" | "test"

debug — bool

app_name — назва сервісу

postgres_dsn — DSN для SQLAlchemy

redis_url — URL Redis

s3_endpoint — S3-сумісна кінцева точка

s3_bucket_backups — бакет для бекапів

Додаєш новий ключ — онови і .env, і цей файл.

```

## `docs/style/api_backend_conventions.md`

- sha256: `8e980993230549362507d1d8a063233b995739eeebe2ee5184c2d7078f9c87de`
- bytes: `5948`

```markdown
# API backend conventions

## Призначення

Цей документ фіксує правила структури та імпортів для пакета:

```text
apps/api/backend/calculator_engine

Мета:

уникати плутанини між шарами;
не змішувати HTTP, domain і infrastructure;
тримати код передбачуваним і однаково оформленим.
1. Структура пакета
calculator_engine/
├── app/          # HTTP-рівень: FastAPI app, routers, middleware
├── domain/       # бізнес-логіка без FastAPI/HTTP
├── adapters/     # DB, logging, cache, storage adapters
├── shared/       # спільні константи, request context, config adapters
└── scripts/      # службові скрипти пакета
2. Правило імпортів

Усередині calculator_engine використовуємо тільки absolute imports.

Правильно
from calculator_engine.app.routers.meta import router as meta_router
from calculator_engine.domain.pricing.core import QuoteInput, compute_quote
from calculator_engine.adapters.db.engine import get_engine
from calculator_engine.shared.config import app_config
Неправильно
from .routers.meta import router as meta_router
from ...domain.pricing.core import QuoteInput, compute_quote
from .engine import get_engine
3. Межі шарів
app/

Тут живе тільки HTTP-рівень:

FastAPI app
routers
middleware
request/response schemas

app/ не повинен містити бізнес-розрахунки.

domain/

Тут живе бізнес-логіка:

чисті функції
dataclass/value objects
правила розрахунку
lightweight checks

domain/ не повинен знати про:

FastAPI
APIRouter
HTTPException
Docker
SQLAlchemy engine
зовнішні settings напряму
adapters/

Тут живе інтеграція із зовнішнім світом:

DB engine/session/models
logging setup
cache/storage adapters
shared/

Тут живуть:

константи
request context
маленькі adapter-фасади над зовнішніми settings/paths
4. Доступ до settings і paths

Всередині пакета calculator_engine не імпортуємо top-level settings.* напряму, крім спеціальних adapter-файлів.

Канонічно:
calculator_engine.shared.config
calculator_engine.shared.paths
Не канонічно:
from settings.app_settings import settings
from settings.paths import LOGS_DIR

Такі імпорти дозволені тільки всередині adapter-рівня shared/config.py та shared/paths.py.

5. Правило для API-схем

Усі HTTP request/response schema у FastAPI-шарі робимо через pydantic.BaseModel.

Правильно
from pydantic import BaseModel

class InfoResponse(BaseModel):
    service: str
    version: str
    env: str
    docs: str
Не бажано
from typing_extensions import TypedDict

TypedDict допустимий лише у внутрішніх технічних місцях, але не як основний стиль HTTP-контрактів.

6. Router → Domain → Adapters

Типовий напрямок залежностей:

app -> domain
app -> adapters
domain -> shared
adapters -> shared

Небажані залежності:

domain -> app
domain -> FastAPI
domain -> external settings
7. Doctor endpoint

Канонічна схема:

router: app/routers/doctor.py
логіка: domain/doctor/checks.py

meta.py не повинен містити doctor-бізнес-логіку.

8. Materials endpoint

Поточний materials router — мінімальний skeleton.
Коли буде доробка:

Pydantic response schemas
читання реальних рядків із БД
явний service/repository flow
9. Перед merge / commit перевіряємо
python apps/admin/manage.py check
make test

Для перевірки стилю імпортів у API-пакеті:

grep -RinE \
  --include='*.py' \
  '^[[:space:]]*from[[:space:]]+\.+|^[[:space:]]*import[[:space:]]+\.' \
  apps/api/backend/calculator_engine

Результат має бути порожній.

10. Коротке правило

Якщо сумніваєшся, куди класти код:

HTTP/роут/response model → app/
бізнес-правило → domain/
БД/логування/інтеграція → adapters/
спільний фасад або константа → shared/

## 2. Додай короткий блок у
```text
app/docs/modules/api.md

Можеш вставити такий розділ ближче до початку:

## Поточні правила для API backend

Канонічний пакет API:

```text
apps/api/backend/calculator_engine

Прийняті правила:

тільки absolute imports усередині пакета;
HTTP-схеми через pydantic.BaseModel;
бізнес-логіка не живе в router'ах;
доступ до зовнішніх settings/paths тільки через:
calculator_engine.shared.config
calculator_engine.shared.paths

Структура:

app/ — FastAPI layer
domain/ — business logic
adapters/ — DB/logging/infrastructure adapters
shared/ — shared constants/context/adapters
scripts/ — service scripts

## 3. І ще корисна дрібниця
У `app/docs/architecture/project_tree.md` варто замінити згадку `django_infra` на `adapters`, якщо вона ще десь лишилась.

Для швидкої перевірки:
grep -Rin "django_infra\|TypedDict\|from settings\.app_settings import settings\|from settings\.paths import" app/docs apps/api/backend/calculator_engine --include='*.md' --include='*.py'
```

## `docs/style/test.txt`

- sha256: `dc51b8c96c2d745df3bd5590d990230a482fd247123599548e0632fdbf97fc22`
- bytes: `3`

```text
ok

```
