# Calculator Engine L0 — P11 Semantic Packet v0.1

## Packet identity

- Packet: `P11 runtime_configuration_build_and_dependency_substrate`
- Status: `PACKET_READY_FOR_SEMANTIC_REVIEW`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: **20**
- Test files: **0**
- Tests/package installs/app imports/Make/Docker commands: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Dependency inventory

```json
{
  "requirements_by_file": {
    "requirements/admin.txt": [
      "Django>=5.0",
      "psycopg[binary]>=3.1",
      "python-dotenv>=1.0",
      "django-import-export>=4.0"
    ],
    "requirements/app.txt": [
      "fastapi>=0.115.0",
      "uvicorn[standard]>=0.30.0",
      "SQLAlchemy>=2.0",
      "pydantic>=2.7",
      "pydantic-settings>=2.4",
      "psycopg[binary]>=3.1",
      "redis>=5.0",
      "python-dotenv>=1.0"
    ],
    "requirements/dev.txt": [
      "-r app.txt",
      "pytest>=8.0.0",
      "black>=24.0.0",
      "ruff>=0.5.0",
      "httpx>=0.27.0",
      "mypy>=1.10.0       # Static type checker for Python; helps catch bugs pre-runtime.",
      "pydantic>=2.7      # already in app.txt via -r, but listed here to keep plugin compatibility clear",
      "alembic>=1.14.0"
    ]
  },
  "normalized_requirement_names_by_file": {
    "requirements/admin.txt": [
      "django",
      "django-import-export",
      "psycopg",
      "python-dotenv"
    ],
    "requirements/app.txt": [
      "fastapi",
      "psycopg",
      "pydantic",
      "pydantic-settings",
      "python-dotenv",
      "redis",
      "sqlalchemy",
      "uvicorn"
    ],
    "requirements/dev.txt": [
      "-r app.txt",
      "alembic",
      "black",
      "httpx",
      "mypy",
      "pydantic",
      "pytest",
      "ruff"
    ]
  },
  "normalized_requirement_name_union": [
    "-r app.txt",
    "alembic",
    "black",
    "django",
    "django-import-export",
    "fastapi",
    "httpx",
    "mypy",
    "psycopg",
    "pydantic",
    "pydantic-settings",
    "pytest",
    "python-dotenv",
    "redis",
    "ruff",
    "sqlalchemy",
    "uvicorn"
  ]
}
```

## Semantic review questions

1. Does the actual CI workflow match docs/ops/ci.md, including ruff/black/mypy/pytest behavior and Python version?
2. Does CI execute only current checks, or does it still depend on stale src-layout/SQLAlchemy/Alembic assumptions?
3. Which package __init__.py files are true runtime surfaces versus inert scaffolding?
4. Does shared/config.py duplicate or conflict with settings/app_settings.py and settings TOML files?
5. Does shared/paths.py duplicate or conflict with settings/paths.py?
6. Do constants.py audience/currency declarations merely declare names, or do they imply unsupported runtime pricing behavior?
7. Which database configuration path is current: Django DATABASES, SQLAlchemy DSN, both, or residual compatibility only?
8. Are Alembic/SQLAlchemy dependencies still required by any current runtime path, or only retained legacy substrate?
9. Do requirements/admin.txt, app.txt and dev.txt cleanly separate runtime/admin/dev dependencies?
10. Do pyproject.toml and requirements files agree on Python version, lint/format/type/test tooling and package metadata?
11. Does docker-compose.yml represent current supported runtime composition or an older development substrate?
12. Do Redis/S3 settings remain operational dependencies, optional future configuration, or dead residue?
13. Do Telegram and Library HTTP integration settings exist in the canonical settings surface, and are they consistent with P09 direct-transport findings?
14. Does settings precedence match the old docs/reference/settings.md description or has the implementation diverged?
15. Are there hard-coded paths or environment defaults that conflict with current repository/operator expectations?
16. Does P11 reveal any dependency or config that would weaken the P10 conclusion that Django migrations are current authority?
17. Which files are CURRENT_CANONICAL, CURRENT_USEFUL, HISTORICAL_CONTEXT, SUPERSEDED, CONTRADICTS, UNCERTAIN_NEEDS_RECONCILIATION or CANDIDATE_RETIREMENT?
18. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW for the runtime/config/build/dependency substrate?

# Primary P11 sources

## `.github/workflows/ci.yml`

- sha256: `cbfac8ffaeea66b86ab16e4665999472bcb496902e3c058b62dfb4985a41e96a`
- bytes: `979`

```yaml
name: CI

on:
  push:
  pull_request:

jobs:
  build-and-test:
    runs-on: ubuntu-latest

    steps:
      - name: Checkout
        uses: actions/checkout@v4

      - name: Set up Python
        uses: actions/setup-python@v5
        with:
          python-version: "3.11"
          cache: "pip"

      - name: Install dependencies
        run: |
          python -m pip install --upgrade pip
          pip install -r requirements/admin.txt -r requirements/app.txt -r requirements/dev.txt
          pip install -e .

      - name: Lint (ruff)
        run: python -m ruff check .

      - name: Format check (black)
        run: python -m black --check .

      - name: Type check (mypy)
        env:
          PYTHONPATH: apps/api/backend:.
        run: python -m mypy

      - name: Django check
        run: python apps/admin/manage.py check

      - name: Run tests (pytest)
        env:
          PYTHONPATH: apps/api/backend:.
        run: python -m pytest support/tests -q

```

## `apps/api/backend/calculator_engine/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/adapters/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/app/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/app/routers/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/domain/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/shared/__init__.py`

- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- bytes: `0`

```python

```

## `apps/api/backend/calculator_engine/shared/config.py`

- sha256: `ce5e297e71832d73e45d0eba9244d435198726033c7976c6b27f6ae80a5e5514`
- bytes: `1077`

```python
"""Internal adapter over top-level app settings.

Purpose:
    Hide direct dependency on `settings.app_settings` from the rest of the
    `calculator_engine` package.

Why:
    - reduces coupling between package code and project-level settings layout;
    - makes future migration of settings source simpler;
    - gives one canonical import path inside the package.
"""

from __future__ import annotations

from typing import Final

from settings.app_settings import settings as _settings


class AppConfigAdapter:
    """Thin read-only adapter over external app settings."""

    @property
    def app_name(self) -> str:
        return _settings.app_name

    @property
    def env(self) -> str:
        return _settings.env

    @property
    def postgres_dsn(self) -> str:
        return _settings.postgres_dsn

    @property
    def redis_url(self) -> str:
        return _settings.redis_url

    @property
    def debug(self) -> bool:
        return _settings.debug


app_config: Final[AppConfigAdapter] = AppConfigAdapter()

__all__ = ["AppConfigAdapter", "app_config"]

```

## `apps/api/backend/calculator_engine/shared/constants.py`

- sha256: `aa2cb7fdd56ef52a2f76a2fe973b3669292d6c4f0e6c41e9696ce3391c6368bc`
- bytes: `177`

```python
# НЕ секрети. Фіксовані значення, які часто повторюються.
DEFAULT_CURRENCY = "UAH"
SUPPORTED_AUDIENCES = ("b2c", "b2b", "partner")

```

## `apps/api/backend/calculator_engine/shared/paths.py`

- sha256: `c250ff545d44296a130b73457412024778b7733326f798b4fa2e703eb02ce3c1`
- bytes: `561`

```python
"""Internal adapter over top-level project paths.

Purpose:
    Hide direct dependency on `settings.paths` from the rest of the
    `calculator_engine` package.
"""

from __future__ import annotations

from pathlib import Path
from typing import Final

from settings.paths import LOGS_DIR as _LOGS_DIR


class AppPathsAdapter:
    """Thin read-only adapter over external project paths."""

    @property
    def logs_dir(self) -> Path:
        return _LOGS_DIR


app_paths: Final[AppPathsAdapter] = AppPathsAdapter()

__all__ = ["AppPathsAdapter", "app_paths"]

```

## `infra/docker/docker-compose.yml`

- sha256: `89faee11e034f2adc753a5a9e79272848175f9dc533b7b88eab121a4bf8d58a0`
- bytes: `908`

```yaml
services:
  postgres:
    image: postgres:16-alpine
    container_name: calc_pg
    restart: unless-stopped
    environment:
      POSTGRES_DB: ${POSTGRES_DB:-calculator}
      POSTGRES_USER: ${POSTGRES_USER:-calc_user}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD:-calc_pass}
    ports:
      - "${POSTGRES_PORT:-5432}:5432"
    volumes:
      - "${CALC_STATE_DIR}/postgres:/var/lib/postgresql/data"
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U $$POSTGRES_USER -d $$POSTGRES_DB"]
      interval: 3s
      timeout: 5s
      retries: 10

  redis:
    image: redis:7-alpine
    container_name: calc_redis
    restart: unless-stopped
    ports:
      - "${REDIS_PORT:-6379}:6379"
    command: ["redis-server", "--appendonly", "yes"]
    volumes:
      - "${CALC_STATE_DIR}/redis:/data"
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 3s
      timeout: 5s
      retries: 10
```

## `pyproject.toml`

- sha256: `3eecae449b0409654a4a118eefe8700844f19977162a3905f1513f6b268932d2`
- bytes: `1251`

```toml
[build-system]
requires = ["setuptools>=68", "wheel"]
build-backend = "setuptools.build_meta"

[project]
name = "calculator-engine"
version = "0.0.1"
description = "Pricing calculator engine for print shop"
readme = "README.md"
requires-python = ">=3.11"

[tool.setuptools]
package-dir = {"" = "apps/api/backend"}

[tool.setuptools.packages.find]
where = ["apps/api/backend"]
include = ["calculator_engine*"]

[tool.pytest.ini_options]
testpaths = ["support/tests"]
python_files = ["test_*.py"]
python_classes = ["Test*"]
python_functions = ["test_*"]
addopts = "-ra"

[tool.black]
line-length = 100
target-version = ["py311"]

[tool.ruff]
line-length = 100
target-version = "py311"

[tool.ruff.lint]
select = ["E", "F", "I", "B", "UP"]
ignore = ["E501"]

[tool.ruff.lint.isort]
known-first-party = ["calculator_engine"]
combine-as-imports = true

[tool.ruff.lint.per-file-ignores]
"infra/db/alembic/env.py" = ["E402"]

[tool.mypy]
python_version = "3.11"
strict = false
warn_unused_configs = true
warn_redundant_casts = true
warn_unused_ignores = true
disallow_untyped_defs = false
no_implicit_optional = true
show_error_codes = true
pretty = true
files = [
    "apps/api/backend/calculator_engine",
    "apps/admin",
    "settings",
    "support",
]
```

## `requirements/admin.txt`

- sha256: `992942c9b60b0b27d4baf6b5ec201bc4590bd77f304748e9b5d47fe5c456ce29`
- bytes: `78`

```text
Django>=5.0
psycopg[binary]>=3.1
python-dotenv>=1.0
django-import-export>=4.0

```

## `requirements/app.txt`

- sha256: `554d85b348eded313432e6ac6730d2b6cb369fc8d81d7552050484551874964f`
- bytes: `3529`

```text
# =============================================================================
# Application runtime dependencies (Calculator Engine)
# -----------------------------------------------------------------------------
# This file lists ONLY runtime deps for the backend service.
# Dev/test tools (pytest, black, ruff, httpx, etc.) live in requirements/dev.txt.
#
# Versioning strategy:
# - Use compatible lower bounds (>=) during early development.
# - Once modules stabilize, we'll pin with ~= or exact pins via a lock file.
# =============================================================================

fastapi>=0.115.0
# Web framework for building typed HTTP APIs (ASGI).
# Why: first-class type hints, automatic request/response validation via Pydantic,
#      OpenAPI/Swagger docs generation (/docs, /redoc), great developer velocity.
# Notes:
# - Exposes our ASGI app (`calculator_engine.app.main:app`).
# - Plays nicely with Starlette middlewares and Uvicorn.
# - We’ll keep handlers thin: routing in app/, business rules in domain/.

uvicorn[standard]>=0.30.0
# High-performance ASGI server to run FastAPI.
# Why: lightweight, fast, widely adopted in production for Python ASGI apps.
# "[standard]" extras include:
#   - uvloop (faster event loop), httptools (HTTP parser), websockets, watchfiles (reload)
# Dev vs Prod:
#   - Dev: `uvicorn ... --reload` for auto-reload.
#   - Prod: run without --reload; consider `--workers N` behind a reverse proxy.

SQLAlchemy>=2.0
# ORM + SQL toolkit (v2.0 style) for PostgreSQL access.
# Why: explicit 2.0 API (async/await support if needed later), composable queries,
#      migrations-friendly (Alembic later), powerful for bulk operations (pricing policies).
# Notes:
# - We’ll use Core/ORM selectively; business logic stays DB-agnostic in domain/.
# - JSONB support will be used for flexible attributes (with proper indexing).

pydantic>=2.7
# Data validation & settings modeling used by FastAPI.
# Why: validates and serializes request/response models; strict types; great error messages.
# Notes:
# - v2 is faster (pydantic-core) and has different APIs vs v1.
# - We use TypedDicts for ultra-lightweight internal shapes, Pydantic models for API I/O.

pydantic-settings>=2.4
# Optional settings loader on top of Pydantic v2.
# Why: when we switch from current stdlib (tomllib+env) to a declarative config layer,
#      this will centralize env/TOML merging and validation in one place.
# Notes:
# - Not strictly required yet (we currently load with stdlib), but planned.

psycopg[binary]>=3.1
# PostgreSQL driver (psycopg3) for SQLAlchemy.
# Why: modern async-capable driver, better performance than psycopg2 in many cases.
# "[binary]" includes prebuilt binary wheels (libpq), simplifying installs on CI/WSL.
# Notes:
# - DSN style: postgresql+psycopg://user:pass@host:5432/dbname
# - For alpine/docker-musl builds, consider non-binary variant if image size matters.

redis>=5.0
# Redis client (redis-py) for cache and (later) background jobs/queues.
# Why: fast in-memory caching for /price/quote, ephemeral state, key-based invalidation.
# Notes:
# - URL: redis://host:6379/0
# - We’ll design cache keys to include rules_version to avoid stale pricing.

python-dotenv>=1.0
# Loads environment variables from a .env file (development convenience).
# Why: simple local configuration without exporting variables manually.
# Notes:
# - In production, prefer real secret managers; .env is for local/dev only.
# - VS Code can auto-load .env via settings (`python.envFile`).

```

## `requirements/dev.txt`

- sha256: `9b61000f15d63716ff12e1c33196fc49752eb7fede4c82cd798854200b81615a`
- bytes: `2004`

```text
# =============================================================================
# Development dependencies (Calculator Engine)
# -----------------------------------------------------------------------------
# This file extends runtime deps from requirements/app.txt with tools for
# testing, linting, formatting, and local HTTP testing.
# Usage:
#   pip install -r requirements/dev.txt
# =============================================================================

-r app.txt
# Include all runtime dependencies from app.txt.
# Why: a dev environment should mirror production runtime libs
# so tests run against the same stack (FastAPI, SQLAlchemy, etc.).

pytest>=8.0.0
# Test runner & assertion framework.
# Why: simple asserts, fixtures, rich reporting; ecosystem-friendly (plugins).
# Notes:
# - Run tests: `pytest -q`
# - Filter by keyword: `pytest -k "health"`

black>=24.0.0
# Opinionated code formatter.
# Why: auto-formats code to a consistent style, reduces code review noise.
# Notes:
# - Run: `black .`
# - Line length configured in pyproject.toml (100 chars).

ruff>=0.5.0
# Extremely fast linter and import sorter.
# Why: combines multiple linters (pyflakes, pycodestyle, isort, bugbear, pyupgrade).
# Notes:
# - Run: `ruff check .` and autofix: `ruff check . --fix`
# - Config in pyproject.toml (rules: E,F,I,B,UP).

httpx>=0.27.0
# HTTP client used by Starlette/FastAPI TestClient under the hood.
# Why: required for `from fastapi.testclient import TestClient` in unit tests.
# Notes:
# - Without httpx, importing TestClient will raise a RuntimeError.
# - We use TestClient for endpoint integration tests (in tests/).
# --- Static type checking ---
mypy>=1.10.0       # Static type checker for Python; helps catch bugs pre-runtime.

# Optional plugin: improves Pydantic types inference (safe to enable now, even if used lightly).
pydantic>=2.7      # already in app.txt via -r, but listed here to keep plugin compatibility clear
# --- Alembic (міграції БД) ---
alembic>=1.14.0

```

## `settings/__init__.py`

- sha256: `5a15d53a2c49e23adb17eb94d4c514b414286ad1955b72865fcf665460699637`
- bytes: `289`

```python
"""
Основний пакет налаштувань застосунку.

Новий canonical namespace:
    settings.app_settings
    settings.paths

На перехідний період legacy-імпорти через config.* підтримуються shim-файлами.
"""

```

## `settings/app_settings.py`

- sha256: `37c8554007e78c9a4bf4f31ced42022ec033c603479c01b30ab30527ade74940`
- bytes: `3700`

```python
# python -m settings.app_settings
"""
Centralized application settings loader.

Precedence (lowest → highest):
    1) Dataclass defaults in this module
    2) config/base.toml
    3) config/{ENV}.toml             # ENV from env var or default "dev"
    4) Environment variables (.env)  # highest priority

Використання:
    from settings.app_settings import settings as SET
    from config import paths as PATH
"""

from __future__ import annotations

import os
from dataclasses import asdict, dataclass, field, replace
from typing import Any

# TOML reader (Python ≥ 3.11)
try:
    import tomllib
except Exception as exc:  # pragma: no cover
    raise RuntimeError("Python >= 3.11 is required for tomllib") from exc

from .paths import CONFIG_DIR, PG_DSN, REDIS_URL  # дефолти з єдиного джерела


@dataclass(frozen=True)
class AppSettings:
    """Application settings.

    Attributes:
        env: "dev" | "prod" | "test".
        debug: Verbose/dev mode.
        app_name: Human-readable app name.

        postgres_dsn: SQLAlchemy/psycopg DSN for PostgreSQL.
        redis_url: Redis connection URL.
        s3_endpoint: S3-compatible endpoint.
        s3_bucket_backups: Bucket for DB backups/archives.

        cors_allow_origins: CORS allowlist (dev: ["*"]; звузити у проді).
    """

    # Core
    env: str = "dev"
    debug: bool = True
    app_name: str = "Calculator Engine"

    # Connections (дефолти беремо з paths.py)
    postgres_dsn: str = PG_DSN
    redis_url: str = REDIS_URL
    s3_endpoint: str = "https://s3.example.com"
    s3_bucket_backups: str = "calc-backups"

    # CORS
    cors_allow_origins: list[str] = field(default_factory=lambda: ["*"])


def _load_toml(path: str) -> dict[str, Any]:
    p = (CONFIG_DIR / path) if not str(path).startswith("/") else path
    try:
        with open(p, "rb") as fh:
            return tomllib.load(fh)
    except FileNotFoundError:
        return {}


def _merge_dicts(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    merged.update(override)
    return merged


def _apply_env_overrides(d: dict[str, Any]) -> dict[str, Any]:
    """Map environment vars to settings fields (highest priority)."""

    def _bool(val: str | None, default: bool) -> bool:
        if val is None:
            return default
        return val.strip().lower() in {"1", "true", "yes", "on"}

    out = dict(d)
    if "ENV" in os.environ:
        out["env"] = os.getenv("ENV", out.get("env", "dev"))
    if "DEBUG" in os.environ:
        out["debug"] = _bool(os.getenv("DEBUG"), out.get("debug", True))
    if "POSTGRES_DSN" in os.environ:
        out["postgres_dsn"] = os.getenv("POSTGRES_DSN", out.get("postgres_dsn", ""))
    if "REDIS_URL" in os.environ:
        out["redis_url"] = os.getenv("REDIS_URL", out.get("redis_url", ""))
    if "S3_ENDPOINT" in os.environ:
        out["s3_endpoint"] = os.getenv("S3_ENDPOINT", out.get("s3_endpoint", ""))
    if "S3_BUCKET_BACKUPS" in os.environ:
        out["s3_bucket_backups"] = os.getenv("S3_BUCKET_BACKUPS", out.get("s3_bucket_backups", ""))
    return out


def load_settings() -> AppSettings:
    """Load settings with precedence: defaults < base.toml < {ENV}.toml < env vars."""
    merged = asdict(AppSettings())  # 1) defaults
    merged = _merge_dicts(merged, _load_toml("base.toml"))  # 2) base.toml
    env_name = os.getenv("ENV", merged.get("env", "dev"))
    merged = _merge_dicts(merged, _load_toml(f"{env_name}.toml"))  # 3) env.toml
    merged = _apply_env_overrides(merged)  # 4) env vars
    return replace(AppSettings(), **merged)


# Eager instance
settings = load_settings()

```

## `settings/base.toml`

- sha256: `10c2c6136f62d2e079be4925305d39da06a88f7cf212868c76bd04d82db7cd65`
- bytes: `264`

```toml
env = "dev"
debug = true
app_name = "Calculator Engine"

postgres_dsn = "postgresql+psycopg://user:pass@localhost:5432/app"
redis_url = "redis://localhost:6379/0"
s3_endpoint = "https://s3.example.com"
s3_bucket_backups = "calc-backups"
cors_allow_origins = ["*"]

```

## `settings/dev.toml`

- sha256: `8fff71e4d9049860bfdc9287640f149b0e2e3df262b908f67fd9f93a84d8e547`
- bytes: `499`

```toml
# Конфіг локального оточення (ENV=dev)

env = "dev"
debug = true
app_name = "Calculator Engine"

# Піднімаємося до контейнерів через проброс портів на localhost
postgres_dsn = "postgresql+psycopg://calc_user:calc_pass@127.0.0.1:5432/calculator"
redis_url = "redis://127.0.0.1:6379/0"

# S3 — заглушки/плейсхолдери для деву
s3_endpoint = "https://s3.example.com"
s3_bucket_backups = "calc-backups-dev"

```

## `settings/paths.py`

- sha256: `c1fad54fe380a7d6d281670dafd856ccea5a21127230c21f5dcdfe339c222d8b`
- bytes: `7228`

```python
# python -m settings.paths
"""
📄 Назва: paths.py – централізовані шляхи проєкту.

🧠 Призначення:
  Єдине джерело істини для всіх директорій і службових файлів:
  - кореневі теки (config/data/logs/tmp/docs/tests/tools/apps/infra/…)
  - модулі: Docker, Django Admin, API backend, DB, Backups, Logs
  - формування службових URL/DSN із .env (де доречно)

🔗 Залежності:
  - .env у корені репозиторію (необов’язково; якщо нема – працюємо з дефолтами)
  - фактична структура тек (див. docs/architecture/* і tree.txt)

🗂 Шляхи/налаштування:
  У всьому коді імпортуємо так: `from config import paths as PATH`.

🔍 Аудит і рекомендації:
  - Нову службову теку спершу додай сюди, потім використовуй у скриптах.
  - Уникай “жорстких” шляхів у Make/скриптах — читай їх із PATH.

✅ Актуальність: вирівняно під дерево з support/db (міграція з support/db).

📦 Приклади:
  from settings import paths as PATH
  print(PATH.DATA_BACKUPS_DIR)
  print(PATH.PG_DSN)
"""

from __future__ import annotations

import os
from dataclasses import dataclass
from pathlib import Path

# -----------------------------------------------------------------------------
# ROOTS
# -----------------------------------------------------------------------------
THIS_FILE = Path(__file__).resolve()
CONFIG_DIR = THIS_FILE.parent
PROJECT_ROOT = CONFIG_DIR.parent  # ~/calculator_engine

# Публічні кореневі теки
DATA_DIR = PROJECT_ROOT / "data"
LOGS_DIR = PROJECT_ROOT / "logs"
TMP_DIR = PROJECT_ROOT / "tmp"
DOCS_DIR = PROJECT_ROOT / "docs"
TOOLS_DIR = PROJECT_ROOT / "tools"
TESTS_DIR = PROJECT_ROOT / "tests"
INFRA_DIR = PROJECT_ROOT / "infra"
APPS_DIR = PROJECT_ROOT / "apps"

# Гарантуємо службові теки
for p in (DATA_DIR, LOGS_DIR, TMP_DIR):
    p.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# LOGS
# -----------------------------------------------------------------------------
AUTH_LOGS_DIR = LOGS_DIR / "autentification"  # так, як узгоджено
DB_LOGS_DIR = LOGS_DIR / "data_base"
for p in (AUTH_LOGS_DIR, DB_LOGS_DIR):
    p.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# DATA
# -----------------------------------------------------------------------------
DATA_BACKUPS_DIR = DATA_DIR / "backups"
DATA_SEEDS_DIR = DATA_DIR / "seeds"
DATA_RAW_DIR = DATA_DIR / "data_base"  # сирі xlsx/csv тощо
for p in (DATA_BACKUPS_DIR, DATA_SEEDS_DIR, DATA_RAW_DIR):
    p.mkdir(parents=True, exist_ok=True)

# -----------------------------------------------------------------------------
# DOCS
# -----------------------------------------------------------------------------
DOCS_DB_DIR = DOCS_DIR / "db"
DOCS_ARCH_DIR = DOCS_DIR / "architecture"
DOCS_MODULES_DIR = DOCS_DIR / "modules"
DOCS_OPS_DIR = DOCS_DIR / "ops"
DOCS_REFERENCE_DIR = DOCS_DIR / "reference"
DOCS_PROJECT_CFG = DOCS_DIR / "project_config"

# -----------------------------------------------------------------------------
# DOCKER / DB-INFRA
# -----------------------------------------------------------------------------
# Повернули compose до ./docker, бо так у твоєму Makefile
DOCKER_DIR = PROJECT_ROOT / "docker"
DOCKER_COMPOSE = DOCKER_DIR / "docker-compose.yml"

DB_INFRA_DIR = INFRA_DIR / "db"
ALEMBIC_DIR = DB_INFRA_DIR / "alembic"
ALEMBIC_INI = DB_INFRA_DIR / "alembic.ini"
ALEMBIC_VERSIONS = ALEMBIC_DIR / "versions"
DB_SEEDS_INFRA = DB_INFRA_DIR / "seeds"

# -----------------------------------------------------------------------------
# APPS: Django Admin + API backend
# -----------------------------------------------------------------------------
# Django admin
ADMIN_ROOT = APPS_DIR / "admin"
ADMIN_DJANGO_DIR = ADMIN_ROOT / "calc_admin"
ADMIN_MANAGE_PY = ADMIN_ROOT / "manage.py"
ADMIN_CATALOG_APP = ADMIN_ROOT / "catalog"
ADMIN_REQUIREMENTS = PROJECT_ROOT / "requirements" / "admin.txt"

# API backend (пакет calculator_engine)
API_BACKEND_ROOT = APPS_DIR / "api" / "backend"
API_PKG_ROOT = API_BACKEND_ROOT / "calculator_engine"
API_APP_DIR = API_PKG_ROOT / "app"
API_ROUTERS_DIR = API_APP_DIR / "routers"
API_DJANGO_INFRA = API_PKG_ROOT / "django_infra"  # локальна інфра API
API_DOMAIN_DIR = API_PKG_ROOT / "domain"
API_SHARED_DIR = API_PKG_ROOT / "shared"
API_SCRIPTS_DIR = API_PKG_ROOT / "scripts"
API_REQUIREMENTS = PROJECT_ROOT / "requirements" / "app.txt"

# -----------------------------------------------------------------------------
# TOOLS (утиліти роботи з БД) – МІГРУВАЛИ ДО support/db
# -----------------------------------------------------------------------------
TOOLS_DB_DIR = TOOLS_DIR / "db"
TOOL_DB_DUMP_SELECT = TOOLS_DB_DIR / "db-dump-select.py"  # з гіфеном
TOOL_DB_RESTORE = TOOLS_DB_DIR / "db-restore.py"  # з гіфеном

# -----------------------------------------------------------------------------
# ENV / DSN / SERVICE URLS (дефолти дружні для локалки)
# -----------------------------------------------------------------------------
PG_HOST = os.getenv("POSTGRES_HOST", "localhost")
PG_PORT = int(os.getenv("POSTGRES_PORT", "5432"))
PG_DB = os.getenv("POSTGRES_DB", "calculator")
PG_USER = os.getenv("POSTGRES_USER", "calc_user")
PG_PASS = os.getenv("POSTGRES_PASSWORD", "")

REDIS_HOST = os.getenv("REDIS_HOST", "localhost")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))

PG_DSN = f"postgresql://{PG_USER}:{PG_PASS}@{PG_HOST}:{PG_PORT}/{PG_DB}"
REDIS_URL = f"redis://{REDIS_HOST}:{REDIS_PORT}/{REDIS_DB}"

# Зручний docker compose командний префікс як список (для subprocess.run)
DC_PREFIX = [
    "docker",
    "compose",
    "-f",
    str(DOCKER_COMPOSE),
    "--env-file",
    str(PROJECT_ROOT / ".env"),
]


# -----------------------------------------------------------------------------
# Короткий підсумковий об’єкт (для REPL/діагностики)
# -----------------------------------------------------------------------------
@dataclass(frozen=True)
class Summary:
    project_root: Path = PROJECT_ROOT
    data_dir: Path = DATA_DIR
    backups: Path = DATA_BACKUPS_DIR
    logs: Path = LOGS_DIR
    tmp: Path = TMP_DIR
    docker_compose: Path = DOCKER_COMPOSE
    admin_manage: Path = ADMIN_MANAGE_PY
    api_pkg: Path = API_PKG_ROOT
    pg_dsn: str = PG_DSN
    redis_url: str = REDIS_URL


PATH = Summary()


# --- compatibility aliases for tests / legacy imports ------------------------

_SETTINGS_DIR = Path(__file__).resolve().parent

APP_ROOT = _SETTINGS_DIR.parent
PROJECT_ROOT = APP_ROOT.parent
SRC_ROOT = APP_ROOT / "apps" / "api" / "backend"

```
