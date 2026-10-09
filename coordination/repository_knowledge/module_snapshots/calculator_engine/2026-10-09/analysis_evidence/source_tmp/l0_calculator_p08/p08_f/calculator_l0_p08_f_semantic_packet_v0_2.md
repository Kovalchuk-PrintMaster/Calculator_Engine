# Calculator Engine L0 — P08-F Semantic Packet v0.2

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-F fastapi_persistence_adapters_and_django_bridge`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Application import performed: `false`
- django.setup() performed: `false`
- DB access performed: `false`
- SQL execution performed: `false`
- Primary files: **9**
- Supporting files: **19**

## Surface summary

```json
{
  "aggregate_signals": {
    "close": 1,
    "commit": 1,
    "create_engine": 1,
    "django_settings_module": 1,
    "django_setup": 1,
    "dsn_token": 13,
    "main_guard": 1,
    "rollback": 1,
    "sessionmaker": 1,
    "sqlalchemy_import": 8,
    "sys_path_mutation": 1
  },
  "django_bridge_file_count": 1,
  "django_bridge_files": [
    "apps/api/backend/calculator_engine/adapters/django_bootstrap.py"
  ],
  "sqlalchemy_generation_file_count": 4,
  "sqlalchemy_generation_files": [
    "apps/api/backend/calculator_engine/adapters/db/base.py",
    "apps/api/backend/calculator_engine/adapters/db/engine.py",
    "apps/api/backend/calculator_engine/adapters/db/models/material.py",
    "apps/api/backend/calculator_engine/adapters/db/session.py"
  ],
  "db_execution_capable_file_count": 2,
  "db_execution_capable_files": [
    "apps/api/backend/calculator_engine/adapters/db/engine.py",
    "apps/api/backend/calculator_engine/adapters/db/session.py"
  ],
  "files_with_bounded_reference_hits_count": 3,
  "files_with_bounded_reference_hits": [
    "apps/api/backend/calculator_engine/adapters/db/base.py",
    "apps/api/backend/calculator_engine/adapters/db/engine.py",
    "apps/api/backend/calculator_engine/adapters/django_bootstrap.py"
  ],
  "files_without_bounded_reference_hits_count": 6,
  "files_without_bounded_reference_hits": [
    "apps/api/backend/calculator_engine/adapters/cache/__init__.py",
    "apps/api/backend/calculator_engine/adapters/db/__init__.py",
    "apps/api/backend/calculator_engine/adapters/db/models/material.py",
    "apps/api/backend/calculator_engine/adapters/db/session.py",
    "apps/api/backend/calculator_engine/adapters/storage/__init__.py",
    "apps/api/backend/calculator_engine/scripts/db_ping.py"
  ]
}
```

## Safety boundary

This packet uses AST/source inspection and tracked-source reference search only. It does not import Calculator application modules, initialize Django, create an SQLAlchemy engine/session, run db_ping, or connect to any database.

## Semantic review questions

1. What persistence generations are represented in P08-F: current Django bridge, SQLAlchemy/legacy DB adapter, cache/storage stubs, or diagnostics?
2. Which P08-F modules are imported by the current FastAPI runtime and which have no bounded live consumer?
3. Does the FastAPI application consistently enter Django ORM through one bootstrap boundary?
4. Is django.setup() centralized and idempotently guarded, or repeated across runtime modules?
5. Does the Django bridge modify sys.path/DJANGO_SETTINGS_MODULE globally and, if so, what assumptions does it make about repository layout?
6. Does any current FastAPI route/service instantiate the SQLAlchemy engine/session generation?
7. Does the SQLAlchemy Material model overlap semantically with the current Django Material projection model?
8. Do SQLAlchemy metadata/table definitions point to the same table names as Django, a separate legacy schema, or an unresolved parallel generation?
9. Are cache/storage adapters real implementations or only empty structural package scaffolds?
10. Does db_ping perform a real database reachability check and which DB stack does it use?
11. Can db_ping or DB helpers expose DSNs/credentials or mutate schema/data?
12. Are engine/session globals created at import time, lazily, or per request?
13. Which environment/settings source configures the legacy DB adapter versus Django settings?
14. Do tests exercise Django bootstrap, SQLAlchemy engine/session/model, cache/storage or db_ping paths?
15. Are there duplicate or competing transaction/session models between FastAPI SQLAlchemy and Django ORM?
16. Does P08-F establish any new canonical business authority, or only implementation/persistence substrate?
17. Which P08-F files are CURRENT_CANONICAL / CURRENT_USEFUL / SUPERSEDED / CANDIDATE_RETIREMENT / UNCERTAIN?
18. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after persistence-generation reconciliation?

## Primary file summaries

### `apps/api/backend/calculator_engine/adapters/cache/__init__.py`

- functions: `[]`
- classes: `[]`
- direct_local_imports: `[]`
- signals: `{}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

### `apps/api/backend/calculator_engine/adapters/db/__init__.py`

- functions: `[]`
- classes: `[]`
- direct_local_imports: `[]`
- signals: `{}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

### `apps/api/backend/calculator_engine/adapters/db/base.py`

- functions: `[]`
- classes: `["Base", "TimestampMixin"]`
- direct_local_imports: `[]`
- signals: `{"sqlalchemy_import": 2}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **1**

Bounded reference hits:

```json
[
  {
    "needle": "calculator_engine.adapters.db.base",
    "hit": "apps/api/backend/calculator_engine/adapters/db/models/material.py:19:from calculator_engine.adapters.db.base import Base, TimestampMixin",
    "match_kind": "explicit_import"
  }
]
```

### `apps/api/backend/calculator_engine/adapters/db/engine.py`

- functions: `["get_engine", "make_engine", "ping_db"]`
- classes: `[]`
- direct_local_imports: `["apps/api/backend/calculator_engine/shared/config.py"]`
- signals: `{"sqlalchemy_import": 3, "create_engine": 1, "dsn_token": 9}`
- risk_tokens: `{"dsn": 12, "postgres": 3}`
- bounded_reference_hit_count: **3**

Bounded reference hits:

```json
[
  {
    "needle": "calculator_engine.adapters.db.engine",
    "hit": "apps/api/backend/calculator_engine/adapters/db/session.py:19:from calculator_engine.adapters.db.engine import get_engine",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.db.engine",
    "hit": "apps/api/backend/calculator_engine/app/routers/materials.py:19:from calculator_engine.adapters.db.engine import get_engine",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.db.engine",
    "hit": "apps/api/backend/calculator_engine/scripts/db_ping.py:9:from calculator_engine.adapters.db.engine import ping_db",
    "match_kind": "explicit_import"
  }
]
```

### `apps/api/backend/calculator_engine/adapters/db/models/material.py`

- functions: `[]`
- classes: `["Material"]`
- direct_local_imports: `["apps/api/backend/calculator_engine/adapters/db/base.py"]`
- signals: `{"sqlalchemy_import": 2}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

### `apps/api/backend/calculator_engine/adapters/db/session.py`

- functions: `["db_session", "get_db"]`
- classes: `[]`
- direct_local_imports: `["apps/api/backend/calculator_engine/adapters/db/engine.py"]`
- signals: `{"sqlalchemy_import": 1, "sessionmaker": 1, "commit": 1, "rollback": 1, "close": 1}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

### `apps/api/backend/calculator_engine/adapters/django_bootstrap.py`

- functions: `["setup_django"]`
- classes: `[]`
- direct_local_imports: `[]`
- signals: `{"django_setup": 1, "django_settings_module": 1, "sys_path_mutation": 1}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **17**

Bounded reference hits:

```json
[
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/brands.py:6:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/catalog_sync.py:8:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/configuration_preview.py:7:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/intake.py:9:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/quote_preview.py:12:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/routers/reports.py:11:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/services/calculation_output_package.py:8:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/services/configurator_context.py:7:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/services/configurator_drafts.py:7:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/services/configurator_submit.py:6:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "apps/api/backend/calculator_engine/app/services/material_consumption_projection.py:3:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_catalog_sync.py:5:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_catalog_sync_alerts.py:3:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_catalog_sync_api.py:6:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_imposition_service.py:3:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_material_consumption.py:5:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  },
  {
    "needle": "calculator_engine.adapters.django_bootstrap",
    "hit": "support/tests/unit/test_projection_boundaries.py:3:from calculator_engine.adapters.django_bootstrap import setup_django",
    "match_kind": "explicit_import"
  }
]
```

### `apps/api/backend/calculator_engine/adapters/storage/__init__.py`

- functions: `[]`
- classes: `[]`
- direct_local_imports: `[]`
- signals: `{}`
- risk_tokens: `{}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

### `apps/api/backend/calculator_engine/scripts/db_ping.py`

- functions: `["main"]`
- classes: `[]`
- direct_local_imports: `["apps/api/backend/calculator_engine/adapters/db/engine.py", "apps/api/backend/calculator_engine/shared/config.py"]`
- signals: `{"dsn_token": 4, "main_guard": 1}`
- risk_tokens: `{"dsn": 5, "postgres": 1}`
- bounded_reference_hit_count: **0**

Bounded reference hits:

```json
[]
```

# Primary P08-F sources

## `apps/api/backend/calculator_engine/adapters/cache/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/api/backend/calculator_engine/adapters/db/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/api/backend/calculator_engine/adapters/db/base.py`

- packet_role: `PRIMARY`
- sha256: `62588c626373aa62f94a62c8f42ee29038a5c99f877aa01509635ee4a4f77ec6`

```python
"""Базові класи для ORM (SQLAlchemy 2.0).

Призначення:
    - Єдиний Declarative Base для всіх моделей.
    - Універсальні міксини (напр., мітки часу).

Чому так:
    - Окремий модуль полегшує імпорти (щоб уникати циклів).
    - Можна централізовано додавати загальні поля/поведінку.
"""

from __future__ import annotations

from datetime import datetime

from sqlalchemy import func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Спільний базовий клас для всіх ORM-моделей."""


class TimestampMixin:
    """Міксин для автоматичних часових міток.

    Поля:
        created_at: коли запис створено (за замовчуванням now()).
        updated_at: коли запис востаннє змінено (оновлюється автоматично).
    """

    created_at: Mapped[datetime] = mapped_column(default=func.now(), nullable=False)
    updated_at: Mapped[datetime] = mapped_column(
        default=func.now(), onupdate=func.now(), nullable=False
    )

```

## `apps/api/backend/calculator_engine/adapters/db/engine.py`

- packet_role: `PRIMARY`
- sha256: `43dae9ef5d2e94f13c8f50cd7b05bd792f762ac9e72626e73c95cda3311230c5`

```python
"""Фабрика підключення до БД (SQLAlchemy Engine) + утиліта ping_db.

Призначення:
    - Ліниво (on-demand) створювати Engine за DSN із settings.postgres_dsn.
    - Єдине місце налаштувань пулу з'єднань.
    - Перевірити доступність БД через простий ping (SELECT 1).

Чому так:
    - Не створюємо Engine на імпорті (щоб тести без БД не падали).
    - ping_db() можна викликати як із переданим Engine, так і з DSN/дефолтним Engine.
"""

from __future__ import annotations

from sqlalchemy import create_engine
from sqlalchemy.engine import Engine
from sqlalchemy.pool import QueuePool

from calculator_engine.shared.config import app_config

_engine: Engine | None = None


def make_engine(dsn: str | None = None) -> Engine:
    """Створити новий Engine.

    Параметри:
        dsn: рядок з'єднання, за замовчуванням беремо з settings.postgres_dsn.

    Налаштування:
        - QueuePool з невеликими лімітами (стартово).
        - pool_pre_ping=True — автоматично перевіряє "живість" конекшенів.
        - future=True — сучасний API SQLAlchemy 2.0.
        - echo=settings.debug — вивід SQL при DEBUG-режимі.
    """
    url = dsn or app_config.postgres_dsn
    engine = create_engine(
        url,
        poolclass=QueuePool,
        pool_size=5,
        max_overflow=5,
        pool_pre_ping=True,
        future=True,
        echo=app_config.debug,
    )
    return engine


def get_engine() -> Engine:
    """Повернути (або створити) singleton Engine для процесу."""
    global _engine
    if _engine is None:
        _engine = make_engine()
    return _engine


def ping_db(
    engine: Engine | None = None,
    *,
    dsn: str | None = None,
) -> bool:
    """Перевірити доступність БД простою командою SELECT 1.

    Використання:
        - ping_db()                  -> використовує get_engine()
        - ping_db(dsn="...")         -> створює temp Engine і пінгує
        - ping_db(engine=some_engine)-> використовує переданий Engine

    Повертає:
        True, якщо запит виконано успішно.
    Підіймає:
        Будь-який виняток SQLAlchemy/драйвера — якщо БД недоступна.
    """
    eng = engine or (make_engine(dsn) if dsn else get_engine())
    # exec_driver_sql("SELECT 1") — прямий виклик драйвера, без текстових компіляцій.
    with eng.connect() as conn:
        conn.exec_driver_sql("SELECT 1")
    return True

```

## `apps/api/backend/calculator_engine/adapters/db/models/material.py`

- packet_role: `PRIMARY`
- sha256: `4734c1470d98e81e95bace8104043708c540f7db7ff75e040a4a116894aea825`

```python
"""Приклад простої доменної таблиці `materials`.

Призначення:
    - Демонстраційна модель для подальших прикладів (репозиторії, міграції).
    - Зберігання номенклатури матеріалів (код, назва, ціна за одиницю).

Зверніть увагу:
    - Numeric(10, 2) підходить для валют (зберігається як Decimal).
    - Для індексу на code використано index=True.
"""

from __future__ import annotations

from decimal import Decimal

from sqlalchemy import Numeric, String
from sqlalchemy.orm import Mapped, mapped_column

from calculator_engine.adapters.db.base import Base, TimestampMixin


class Material(TimestampMixin, Base):
    """ORM-модель матеріалу (спрощена)."""

    __tablename__ = "materials"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    code: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    name: Mapped[str] = mapped_column(String(255))
    price_per_unit: Mapped[Decimal] = mapped_column(Numeric(10, 2))

```

## `apps/api/backend/calculator_engine/adapters/db/session.py`

- packet_role: `PRIMARY`
- sha256: `d98db21cd0f99754b75ecf73567de22b093d581a7316430eb4917fb984f03626`

```python
"""Сесії SQLAlchemy та залежність FastAPI get_db().

Призначення:
    - Надати SessionLocal (sessionmaker) для транзакційної роботи.
    - Зручний context manager і залежність FastAPI для роутерів.

Правила:
    - expire_on_commit=False — об'єкти після commit не "протухають".
    - Весь контроль транзакції в одному місці: commit/rollback/close.
"""

from __future__ import annotations

from collections.abc import Generator
from contextlib import contextmanager

from sqlalchemy.orm import Session, sessionmaker

from calculator_engine.adapters.db.engine import get_engine

# Створюємо фабрику сесій поверх загального Engine.
SessionLocal = sessionmaker(
    bind=get_engine(), autoflush=False, autocommit=False, expire_on_commit=False
)


@contextmanager
def db_session() -> Generator[Session, None, None]:
    """Контекстний менеджер для ручного користування поза FastAPI.

    Приклад:
        with db_session() as s:
            s.add(obj)
            ...
    """
    session = SessionLocal()
    try:
        yield session
        session.commit()
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()


def get_db() -> Generator[Session, None, None]:
    """Залежність FastAPI: віддає сесію на запит і коректно її закриває."""
    with db_session() as s:
        yield s

```

## `apps/api/backend/calculator_engine/adapters/django_bootstrap.py`

- packet_role: `PRIMARY`
- sha256: `80896a944337a4bde2106b37c561396cb0924761e3386af02f3b501353a64ce6`

```python
"""Bootstrap Django ORM for FastAPI bridge access."""

from __future__ import annotations

import os
import sys
from pathlib import Path

import django
from django.apps import apps as django_apps

_BOOTSTRAPPED = False


def setup_django() -> None:
    """Initialize Django once for catalog bridge access."""
    global _BOOTSTRAPPED

    if _BOOTSTRAPPED or django_apps.ready:
        _BOOTSTRAPPED = True
        return

    app_root = Path(__file__).resolve().parents[5]
    admin_root = app_root / "apps" / "admin"

    if str(admin_root) not in sys.path:
        sys.path.insert(0, str(admin_root))

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "calc_admin.settings")
    django.setup()
    _BOOTSTRAPPED = True
```

## `apps/api/backend/calculator_engine/adapters/storage/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/api/backend/calculator_engine/scripts/db_ping.py`

- packet_role: `PRIMARY`
- sha256: `f02eda7fca66b767b5db12ce6fd5c568d2c26da68ea7ae641d7d633dbd457423`

```python
"""Перевірка доступності БД (ping) з виводом людиночитного статусу.

Виклик:
    python -m calculator_engine.scripts.db_ping
"""

from __future__ import annotations

from calculator_engine.adapters.db.engine import ping_db
from calculator_engine.shared.config import app_config


def main() -> int:
    dsn = app_config.postgres_dsn
    try:
        ping_db(dsn=dsn)
        print(f"DB OK -> {dsn}")
        return 0
    except Exception as exc:
        print(f"DB DOWN: {exc}")
        return 1


if __name__ == "__main__":
    raise SystemExit(main())

```

# Supporting runtime/reference evidence

These files are included only because they directly import or reference P08-F surfaces within the bounded tracked-source search. They remain primary evidence for their own packets.

## `apps/api/backend/calculator_engine/app/routers/brands.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `d02e71ccd1bf5e6550e5a9cbae6ecbe730ba9516eecd23e1f27d69c680d4fc71`

```python
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext


router = APIRouter(
    prefix="/catalog/brands",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class BrandTemplateOptionResponse(BaseModel):
    code: str
    name: str
    product_type_code: str
    product_type_name: str
    default_enabled: bool
    sort_order: int


class BrandResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str
    skin_code: str | None


class BrandCatalogResponse(BaseModel):
    brand_code: str
    brand_name: str
    region_code: str
    default_locale: str
    default_currency: str
    default_skin_code: str | None
    templates: list[BrandTemplateOptionResponse]
    context: BrandResolvedContextResponse


@router.get(
    "/{brand_code}/templates",
    summary="Get visible templates for brand",
    response_model=BrandCatalogResponse,
)
def get_brand_templates(
    brand_code: str,
    context: ResolvedRequestContext = Depends(get_request_context),
) -> BrandCatalogResponse:
    setup_django()

    from catalog.models import UiBrand
    from catalog.services import build_brand_catalog_projection

    try:
        brand = UiBrand.objects.select_related("default_skin").get(code=brand_code, active=True)
    except UiBrand.DoesNotExist as exc:
        raise HTTPException(status_code=404, detail=f"UiBrand not found: {brand_code}") from exc

    if context.source_locale == "explicit":
        effective_locale = context.locale
        locale_source = context.source_locale
    else:
        effective_locale = brand.default_locale or context.locale
        locale_source = "brand-default" if brand.default_locale else context.source_locale

    if context.source_currency == "explicit":
        effective_currency = context.currency
        currency_source = context.source_currency
    else:
        effective_currency = brand.default_currency or context.currency
        currency_source = "brand-default" if brand.default_currency else context.source_currency

    projection = build_brand_catalog_projection(
        brand=brand,
        locale=effective_locale,
    )

    return BrandCatalogResponse(
        brand_code=projection.brand_code,
        brand_name=projection.brand_name,
        region_code=projection.region_code,
        default_locale=projection.default_locale,
        default_currency=projection.default_currency,
        default_skin_code=projection.default_skin_code,
        templates=[
            BrandTemplateOptionResponse(
                code=item.code,
                name=item.name,
                product_type_code=item.product_type_code,
                product_type_name=item.product_type_name,
                default_enabled=item.default_enabled,
                sort_order=item.sort_order,
            )
            for item in projection.templates
        ],
        context=BrandResolvedContextResponse(
            locale=effective_locale,
            currency=effective_currency,
            country_code=context.country_code,
            source_locale=locale_source,
            source_currency=currency_source,
            skin_code=projection.default_skin_code,
        ),
    )
```

## `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `1b14463536af3d0edc601e7d4432954171e004a433c441ef2d1402a9b011fbdc`

```python
from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)

router = APIRouter(
    prefix="/catalog-sync/runs",
    tags=["catalog-sync"],
)


class CatalogSyncRunData(BaseModel):
    run_public_id: str
    source_system: str
    sync_mode: str
    status: str
    created_count: int
    updated_count: int
    skipped_count: int
    error_count: int
    started_at: str
    finished_at: str | None


class CatalogSyncRunEnvelope(BaseModel):
    status: Literal["ok"]
    data: CatalogSyncRunData
    meta: ApiMeta


@router.get("/latest", response_model=CatalogSyncRunEnvelope, summary="Get latest catalog sync run")
def get_latest_catalog_sync_run():
    setup_django()

    from catalog.models import CatalogSyncRun

    run = CatalogSyncRun.objects.order_by("-started_at").first()
    if run is None:
        return build_api_error_response(
            status_code=404,
            code="catalog_sync_run_not_found",
            message="Catalog sync run not found.",
            detail="No catalog sync runs available.",
            retryable=False,
        )

    return CatalogSyncRunEnvelope(
        status="ok",
        data=CatalogSyncRunData(
            run_public_id=str(run.public_id),
            source_system=run.source_system,
            sync_mode=run.sync_mode,
            status=run.status,
            created_count=run.created_count,
            updated_count=run.updated_count,
            skipped_count=run.skipped_count,
            error_count=run.error_count,
            started_at=run.started_at.isoformat(),
            finished_at=run.finished_at.isoformat() if run.finished_at else None,
        ),
        meta=build_api_meta(),
    )
```

## `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `634dfb47b462692afd79edf715fdcbf4d46ed73141e3415081364a913692efbf`

```python
"""Configuration preview router."""

from __future__ import annotations

from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from fastapi import APIRouter, Depends, HTTPException, Query
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext


router = APIRouter(
    prefix="/catalog/templates",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class MaterialOptionResponse(BaseModel):
    code: str
    name: str
    category_code: str | None
    category_name: str | None
    form_factor: str
    density_gsm: int | None
    is_printable: bool


class ProductConfigurationPreviewResponse(BaseModel):
    product_template_code: str
    product_template_name: str
    material_options: list[MaterialOptionResponse]
    selected_material_code: str | None
    available_operation_codes: list[str]
    default_route_codes: list[str]
    context: ResolvedContextResponse
    
class ResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str

@router.get(
    "/{template_code}/preview",
    summary="Get product configuration preview",
    response_model=ProductConfigurationPreviewResponse,
)
def get_configuration_preview(
    template_code: str,
    material_code: str | None = Query(default=None),
    context: ResolvedRequestContext = Depends(get_request_context),
) -> ProductConfigurationPreviewResponse:
    """Return allowed materials and operation preview for a template."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import build_product_configuration_preview

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    material = None
    if material_code:
        try:
            material = Material.objects.select_related("category").get(
                code=material_code,
                active=True,
            )
        except Material.DoesNotExist as exc:
            raise HTTPException(
                status_code=404,
                detail=f"Material not found: {material_code}",
            ) from exc

    preview = build_product_configuration_preview(
        product_template=template,
        material=material,
        locale=context.locale,
    )

    return ProductConfigurationPreviewResponse(
        product_template_code=preview.product_template_code,
        product_template_name=preview.product_template_name,
        material_options=[
            MaterialOptionResponse(
                code=item.code,
                name=item.name,
                category_code=item.category_code,
                category_name=item.category_name,
                form_factor=item.form_factor,
                density_gsm=item.density_gsm,
                is_printable=item.is_printable,
            )
            for item in preview.material_options
        ],
        selected_material_code=preview.selected_material_code,
        available_operation_codes=preview.available_operation_codes,
        default_route_codes=preview.default_route_codes,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
    )

```

## `apps/api/backend/calculator_engine/app/routers/intake.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `a0be3fdb60c347f6ec75219f9a3088f4abe2ffcccfb7bd6d0cc98ffb00e8f13c`

```python
from __future__ import annotations

from decimal import Decimal
from typing import Literal,Any

from fastapi import APIRouter, Depends, Body
from pydantic import BaseModel, Field

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    build_api_error_response,
    build_intake_processing_error_response,
)
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.app.services.intake_alerts import notify_intake_alert
from calculator_engine.app.services.intake_application import (
    IntakeApplicationBrandError,
    IntakeApplicationIdempotencyConflictError,
    IntakeApplicationNormalizationError,
    IntakeApplicationProcessingError,
    process_quote_intake,
)
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)

from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
    build_intake_processing_error_response,
)
from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.schemas.intake_v1 import ExternalQuoteIntakeRequestV1

router = APIRouter(
    prefix="/intake/orders",
    tags=["intake"],
    responses={404: {"description": "Not found"}},
)


class CalculationQuoteIntakeRequest(BaseModel):
    source: Literal["manual", "external"] = "external"

    brand_code: str = ""
    customer_ref: str = ""
    external_order_id: str | None = None
    external_customer_id: str | None = None
    idempotency_key: str | None = None

    product_template_code: str
    material_code: str
    quantity: int = Field(ge=1)
    selected_operation_codes: list[str] = Field(default_factory=list)

    locale: str | None = None
    currency: str | None = None

    input_payload_json: dict = Field(default_factory=dict)
    
class IntakeResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str

    
class CalculationQuoteIntakeData(BaseModel):
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: IntakeResolvedContextResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class CalculationQuoteIntakeEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationQuoteIntakeData
    meta: ApiMeta


@router.post(
    "/quote",
    summary="Process automated quote intake request",
    response_model=CalculationQuoteIntakeEnvelope,
)
def intake_quote(
    payload: CalculationQuoteIntakeRequest | ExternalQuoteIntakeRequestV1 = Body(...),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    
    setup_django()

    raw_payload = payload.model_dump(mode="python")
    
    try:
        result = process_quote_intake(
            raw_payload=raw_payload,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
        )
    except IntakeApplicationNormalizationError as exc:
        notify_intake_alert(
            event_type="intake_normalization_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=400,
            code="intake_normalization_error",
            message="Intake payload normalization failed.",
            detail=str(exc),
            retryable=False,
        )
    except IntakeApplicationBrandError as exc:
        notify_intake_alert(
            event_type="intake_brand_resolution_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_intake_processing_error_response(str(exc))
    except IntakeApplicationIdempotencyConflictError as exc:
        notify_intake_alert(
            event_type="intake_idempotency_conflict",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=409,
            code="idempotency_conflict",
            message="Idempotency key already exists for different request payload.",
            detail=str(exc),
            retryable=False,
        )
    except IntakeApplicationProcessingError as exc:
        notify_intake_alert(
            event_type="intake_processing_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_intake_processing_error_response(str(exc))
    except Exception as exc:
        notify_intake_alert(
            event_type="intake_unexpected_error",
            detail=str(exc),
            payload=raw_payload,
        )
        return build_api_error_response(
            status_code=500,
            code="intake_internal_error",
            message="Internal error while processing intake request.",
            detail=str(exc),
            retryable=True,
        )

    return CalculationQuoteIntakeEnvelope(
        status="ok",
        data=CalculationQuoteIntakeData(
            job_public_id=result.job_public_id,
            status=result.status,
            source=result.source,
            reused=result.reused,
            locale=result.locale,
            currency=result.currency,
            subtotal=result.subtotal,
            total=result.total,
            context=IntakeResolvedContextResponse(
                locale=result.context.locale,
                currency=result.context.currency,
                source_locale=result.context.source_locale,
                source_currency=result.context.source_currency,
                brand_code=result.context.brand_code,
            ),
            human_report=result.human_report,
            external_report=result.external_report,
        ),
        meta=build_api_meta(),
    )
```

## `apps/api/backend/calculator_engine/app/routers/materials.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `a9bb17fa2ecbbc0074a3eab0242a2b896916af354b60ffa4d3f66d6ac94758d9`

```python
"""Роутер для роботи з каталогом матеріалів (/materials).

Поточна мета (мінімальний крок):
    - Повернути порожній список з БД (якщо таблиця порожня).
    - Переконатися, що таблиця існує (після міграцій).
    - Дати людинозрозумілу помилку, якщо міграції не виконані.

Нотатка:
    Тут свідомо не визначаємо ORM-модель і не серіалізуємо рядки з таблиці —
    ми лише "пінгуємо" наявність таблиці й повертаємо []. Наступним кроком
    додамо Pydantic-схеми й ORM-модель під реальні колонки.
"""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from sqlalchemy.exc import SQLAlchemyError

from calculator_engine.adapters.db.engine import get_engine

router = APIRouter(prefix="/materials", tags=["materials"])


@router.get("", summary="Список матеріалів (мінімальний скелет)")
def list_materials() -> list[dict]:
    """Повертає список матеріалів.

    Поточна реалізація:
        - Перевіряє, що таблиця `materials` існує і до неї можна звернутися.
        - НЕ читає реальні рядки, а повертає порожній список.
        - Якщо міграцію ще не прогнали — віддає 503 з підказкою.
    """
    eng = get_engine()
    try:
        with eng.connect() as conn:
            # Легка перевірка: якщо таблиця є — SELECT 1 LIMIT 1 відпрацює.
            conn.exec_driver_sql("SELECT 1 FROM materials LIMIT 1")
    except SQLAlchemyError as exc:
        raise HTTPException(
            status_code=503,
            detail=(
                "Таблиця 'materials' недоступна. Переконайтесь, що виконано міграції "
                f"(make alembic-up). Помилка: {exc}"
            ),
        ) from exc
    # На цьому кроці навмисно повертаємо порожній список — API вже стабільне.
    return []

```

## `apps/api/backend/calculator_engine/app/routers/quote_preview.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `b5822702197288082b6b89e3bc462b91b81f5c8a440e8a85e4a8cfd4d81cd3fc`

```python
"""Quote preview router."""

from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel
from fastapi import APIRouter, Depends, HTTPException, Query
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.adapters.django_bootstrap import setup_django


router = APIRouter(
    prefix="/catalog/templates",
    tags=["catalog"],
    responses={404: {"description": "Not found"}},
)


class QuoteRouteStepResponse(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class QuoteLineResponse(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal
    total: Decimal
    meta: dict


class QuotePreviewResponse(BaseModel):
    template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[QuoteRouteStepResponse]
    lines: list[QuoteLineResponse]
    subtotal: Decimal
    total: Decimal
    currency: str
    context: ResolvedContextResponse
    
class ResolvedContextResponse(BaseModel):
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str


@router.get(
    "/{template_code}/quote-preview",
    summary="Get quote preview for selected configuration",
    response_model=QuotePreviewResponse,
)
def get_quote_preview(
    template_code: str,
    material_code: str = Query(...),
    quantity: int = Query(..., ge=1),
    selected_operation_codes: list[str] = Query(default_factory=list),
    context: ResolvedRequestContext = Depends(get_request_context),
) -> QuotePreviewResponse:
    """Return route and price breakdown for selected configuration."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import PricingDataError, RouteValidationError, build_price_quote

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    try:
        material = Material.objects.get(code=material_code, active=True)
    except Material.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"Material not found: {material_code}",
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            strict=True,
            locale=context.locale,
        )
    except RouteValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PricingDataError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return QuotePreviewResponse(
        template_code=template.code,
        material_code=material.code,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        route=[
            QuoteRouteStepResponse(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            QuoteLineResponse(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=line.unit_price,
                total=line.total,
                meta=line.meta,
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
        currency=context.currency,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
    )
    
def get_quote_preview(
    template_code: str,
    material_code: str = Query(...),
    quantity: int = Query(..., ge=1),
    selected_operation_codes: list[str] = Query(default_factory=list),
) -> QuotePreviewResponse:
    """Return route and price breakdown for selected configuration."""
    setup_django()

    from catalog.models import Material, ProductTemplate
    from catalog.services import PricingDataError, RouteValidationError, build_price_quote

    try:
        template = ProductTemplate.objects.get(code=template_code, active=True)
    except ProductTemplate.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"ProductTemplate not found: {template_code}",
        ) from exc

    try:
        material = Material.objects.get(code=material_code, active=True)
    except Material.DoesNotExist as exc:
        raise HTTPException(
            status_code=404,
            detail=f"Material not found: {material_code}",
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            strict=True,
        )
    except RouteValidationError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    except PricingDataError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return QuotePreviewResponse(
        template_code=template.code,
        material_code=material.code,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        route=[
            QuoteRouteStepResponse(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            QuoteLineResponse(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=line.unit_price,
                total=line.total,
                meta=line.meta,
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
        currency=context.currency,
        context=ResolvedContextResponse(
            locale=context.locale,
            currency=context.currency,
            country_code=context.country_code,
            source_locale=context.source_locale,
            source_currency=context.source_currency,
        ),
    )
```

## `apps/api/backend/calculator_engine/app/routers/reports.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `c9f282b6aee0f64f8d49b3b7ebbf5f2489da2b15f2904f10cbd1acd7e4dd2b05`

```python
from __future__ import annotations

from dataclasses import asdict
from decimal import Decimal
from typing import Literal
from uuid import UUID

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)
from calculator_engine.app.schemas.material_consumption import (
    MaterialConsumptionEstimateSchema,
)
from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.services.material_consumption_projection import (
    MaterialConsumptionProjectionNotFoundError,
    MaterialConsumptionProjectionValidationError,
    build_calculation_job_material_consumption_estimate,
)

router = APIRouter(
    prefix="/reports/jobs",
    tags=["reports"],
    responses={404: {"description": "Not found"}},
)

from calculator_engine.app.schemas.calculation_output_package import (
    CalculationOutputPackageSchema,
)
from calculator_engine.app.services.calculation_output_package import (
    CalculationOutputPackageNotFoundError,
    build_calculation_output_package_for_job,
)

class CalculationJobMetaResponse(BaseModel):
    job_public_id: str
    source: str
    status: str
    brand_code: str
    customer_ref: str
    external_order_id: str
    external_customer_id: str
    product_template_code: str
    material_code: str
    quantity: int
    locale: str
    currency: str
    subtotal: Decimal | None
    total: Decimal | None
    error_message: str
    created_at: str
    finished_at: str | None


class CalculationJobReportData(BaseModel):
    job: CalculationJobMetaResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class CalculationJobReportEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationJobReportData
    meta: ApiMeta

class CalculationOutputPackageEnvelope(BaseModel):
    status: Literal["ok"]
    data: CalculationOutputPackageSchema
    meta: ApiMeta

class MaterialConsumptionEstimateEnvelope(BaseModel):
    status: Literal["ok"]
    data: MaterialConsumptionEstimateSchema
    meta: ApiMeta


def _material_consumption_estimate_to_dict(result) -> dict:
    payload = asdict(result)
    payload["waste_percent"] = str(result.waste_percent)
    return payload


def get_calculation_job_report(*, job_public_id: str):
    setup_django()

    from catalog.models import CalculationJob

    job = CalculationJob.objects.filter(public_id=UUID(job_public_id)).first()
    if job is None:
        raise CalculationJobReportNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    return CalculationJobReportResult(
        job=CalculationJobMetaResponse(
            job_public_id=str(job.public_id),
            source=job.source,
            status=job.status,
            brand_code=job.brand_code,
            customer_ref=job.customer_ref,
            external_order_id=job.external_order_id,
            external_customer_id=job.external_customer_id,
            product_template_code=job.product_template_code,
            material_code=job.material_code,
            quantity=job.quantity,
            locale=job.locale,
            currency=job.currency,
            subtotal=job.subtotal,
            total=job.total,
            error_message=job.error_message,
            created_at=job.created_at.isoformat(),
            finished_at=job.finished_at.isoformat() if job.finished_at else None,
        ),
        human_report=HumanQuoteReportSchema.model_validate(job.human_report_json),
        external_report=ExternalQuoteReportSchema.model_validate(job.external_report_json),
    )


class CalculationJobReportNotFoundError(ValueError):
    pass


class CalculationJobReportResult(BaseModel):
    job: CalculationJobMetaResponse
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


@router.get(
    "/{job_public_id}",
    summary="Get saved calculation job report",
    response_model=CalculationJobReportEnvelope,
)
def get_job_report(job_public_id: str):
    try:
        result = get_calculation_job_report(job_public_id=job_public_id)
    except CalculationJobReportNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return CalculationJobReportEnvelope(
        status="ok",
        data=CalculationJobReportData(
            job=result.job,
            human_report=result.human_report,
            external_report=result.external_report,
        ),
        meta=build_api_meta(),
    )


@router.get(
    "/{job_public_id}/material-consumption-estimate",
    response_model=MaterialConsumptionEstimateEnvelope,
    summary="Get calculation job material consumption estimate",
)
def get_job_material_consumption_estimate(job_public_id: str):
    try:
        result = build_calculation_job_material_consumption_estimate(
            job_public_id=job_public_id
        )
    except MaterialConsumptionProjectionValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="material_consumption_estimate_unavailable",
            message="Material consumption estimate is unavailable.",
            detail=str(exc),
            retryable=False,
        )
    except MaterialConsumptionProjectionNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return MaterialConsumptionEstimateEnvelope(
        status="ok",
        data=MaterialConsumptionEstimateSchema.model_validate(
            _material_consumption_estimate_to_dict(result)
        ),
        meta=build_api_meta(),
    )

@router.get(
    "/{job_public_id}/output-package",
    response_model=CalculationOutputPackageEnvelope,
    summary="Get calculation output package for saved calculation job",
)
def get_job_output_package(job_public_id: str):
    try:
        result = build_calculation_output_package_for_job(
            job_public_id=job_public_id
        )
    except CalculationOutputPackageNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="calculation_job_not_found",
            message="Calculation job not found.",
            detail=str(exc),
            retryable=False,
        )

    return CalculationOutputPackageEnvelope(
        status="ok",
        data=result,
        meta=build_api_meta(),
    )
```

## `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `94dff0d6d795e3a45bd53a4a5ee87687f42b48f01a74661ec7002399e2a2cfd1`

```python
from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any
from uuid import uuid4
from uuid import UUID
from calculator_engine.adapters.django_bootstrap import setup_django
from decimal import Decimal

from calculator_engine.app.schemas.calculation_output_package import (
    AccountingLineDraftSchema,
    CalculationOutputPackageSchema,
    ManualCustomOperationDraftSchema,
    OperationSequenceSchema,
    OrderDraftSchema,
    PrepressRequirementDraftSchema,
    PriceBreakdownSchema,
    ProductionMethodPlanSchema,
    QuoteDraftSchema,
    SourceContextSchema,
    ValidationWarningSchema,
)

class CalculationOutputPackageError(ValueError):
    """Base calculation output package error."""


class CalculationOutputPackageNotFoundError(CalculationOutputPackageError):
    """Raised when source calculation job does not exist."""

def _as_list(value: Any) -> list[Any]:
    if isinstance(value, list):
        return value
    return []


def _as_dict(value: Any) -> dict[str, Any]:
    if isinstance(value, dict):
        return value
    return {}


def _route_codes_from_human_report(human_report: dict[str, Any]) -> list[str]:
    return [
        str(item.get("operation_code", ""))
        for item in _as_list(human_report.get("route"))
        if str(item.get("operation_code", "")).strip()
    ]


def _summary_lines_from_human_report(
    human_report: dict[str, Any],
    *,
    currency: str,
) -> list[str]:
    summary: list[str] = []
    for line in _as_list(human_report.get("lines"))[:3]:
        name = str(line.get("name", "")).strip()
        total = str(line.get("total", "")).strip()
        if not name:
            continue
        summary.append(f"{name}: {total} {currency}".strip())
    return summary


def _find_material_line(human_report: dict[str, Any]) -> dict[str, Any]:
    for line in _as_list(human_report.get("lines")):
        if str(line.get("code", "")).startswith("material:"):
            return _as_dict(line)
    raise ValueError("Material line not found in human_report.")


def build_price_breakdown_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> PriceBreakdownSchema:
    human_report = _as_dict(submit_payload.get("human_report"))

    return PriceBreakdownSchema.model_validate(
        {
            "currency": str(submit_payload.get("currency", "")),
            "subtotal": str(submit_payload.get("subtotal", "")),
            "total": str(submit_payload.get("total", "")),
            "route": _as_list(human_report.get("route")),
            "lines": _as_list(human_report.get("lines")),
        }
    )


def build_quote_draft_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> QuoteDraftSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route_codes = _route_codes_from_human_report(human_report)
    currency = str(submit_payload.get("currency", ""))

    return QuoteDraftSchema.model_validate(
        {
            "quote_id": str(uuid4()),
            "calculation_id": str(submit_payload.get("job_public_id", "")),
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(human_report.get("brand_code", "")),
            "product_template_code": str(human_report.get("product_template_code", "")),
            "material_code": str(human_report.get("material_code", "")),
            "quantity": int(human_report.get("quantity", 0)),
            "currency": currency,
            "subtotal": str(submit_payload.get("subtotal", "")),
            "total": str(submit_payload.get("total", "")),
            "selected_operation_codes": list(
                human_report.get("selected_operation_codes") or []
            ),
            "route_codes": route_codes,
            "summary_lines": _summary_lines_from_human_report(
                human_report,
                currency=currency,
            ),
        }
    )


def build_order_draft_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> OrderDraftSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    external_report = _as_dict(submit_payload.get("external_report"))

    return OrderDraftSchema.model_validate(
        {
            "order_draft_id": str(uuid4()),
            "calculation_id": str(submit_payload.get("job_public_id", "")),
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(human_report.get("brand_code", "")),
            "customer_ref": str(human_report.get("customer_ref", "")) or None,
            "external_order_ref": str(external_report.get("external_order_id", "")) or None,
            "external_customer_ref": str(
                external_report.get("external_customer_id", "")
            )
            or None,
            "product_template_code": str(human_report.get("product_template_code", "")),
            "material_code": str(human_report.get("material_code", "")),
            "quantity": int(human_report.get("quantity", 0)),
            "currency": str(submit_payload.get("currency", "")),
            "estimated_total": str(submit_payload.get("total", "")),
            "selected_operation_codes": list(
                human_report.get("selected_operation_codes") or []
            ),
            "downstream_refs": {
                "operational_registry_order_ref": None,
                "accounting_package_ref": None,
                "prepress_package_ref": None,
            },
        }
    )


def build_material_consumption_estimate_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> dict[str, Any]:
    human_report = _as_dict(submit_payload.get("human_report"))
    material_line = _find_material_line(human_report)
    meta = _as_dict(material_line.get("meta"))

    calculation_id = str(submit_payload.get("job_public_id", ""))
    requested_quantity = int(
        meta.get("requested_quantity", human_report.get("quantity", 0))
    )
    actual_material_quantity = int(material_line.get("quantity", 0))
    waste_quantity = max(actual_material_quantity - requested_quantity, 0)

    return {
        "estimate_id": str(uuid4()),
        "context_type": "calculation_job",
        "source_ref": calculation_id,
        "draft_ref": None,
        "quote_ref": calculation_id,
        "calculation_job_ref": calculation_id,
        "material_ref": str(human_report.get("material_code", "")),
        "material_name_snapshot": str(material_line.get("name", "")),
        "requested_quantity": requested_quantity,
        "actual_material_quantity": actual_material_quantity,
        "waste_quantity": waste_quantity,
        "unit": str(material_line.get("unit", "")),
        "waste_percent": str(meta.get("waste_percent", "0.00")),
        "confidence_level": "high",
        "calculation_basis": "submit_human_report",
        "warnings": [],
        "metadata": meta,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }


def build_production_method_plan_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> ProductionMethodPlanSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route_codes = _route_codes_from_human_report(human_report)
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    assumptions = [
        "route_based_production_plan",
        f"selected_operations={','.join(selected_ops) if selected_ops else 'none'}",
        "catalog_source=local_projection",
    ]

    return ProductionMethodPlanSchema(
        method_code="route_based_production_plan",
        method_name="Route-based production plan",
        route_codes=route_codes,
        assumptions=assumptions,
    )


def build_operation_sequence_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> OperationSequenceSchema:
    human_report = _as_dict(submit_payload.get("human_report"))
    route = _as_list(human_report.get("route"))
    route_codes = _route_codes_from_human_report(human_report)

    return OperationSequenceSchema.model_validate(
        {
            "route_codes": route_codes,
            "steps": route,
        }
    )


def build_accounting_line_drafts_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[AccountingLineDraftSchema]:
    human_report = _as_dict(submit_payload.get("human_report"))
    currency = str(submit_payload.get("currency", ""))

    drafts: list[AccountingLineDraftSchema] = []
    for line in _as_list(human_report.get("lines")):
        drafts.append(
            AccountingLineDraftSchema.model_validate(
                {
                    "code": str(line.get("code", "")),
                    "name": str(line.get("name", "")),
                    "category": str(line.get("category", "")),
                    "amount": str(line.get("total", "")),
                    "currency": currency,
                    "quantity": int(line.get("quantity", 0)),
                    "unit": str(line.get("unit", "")),
                }
            )
        )
    return drafts


def build_prepress_requirement_drafts_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[PrepressRequirementDraftSchema]:
    human_report = _as_dict(submit_payload.get("human_report"))
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    items = [
        {
            "requirement_code": "print_ready_pdf",
            "title": "Print-ready PDF",
            "description": "Provide final print-ready PDF export for production.",
            "required": True,
            "source": "calculator_default",
        }
    ]

    if "foil" in selected_ops:
        items.append(
            {
                "requirement_code": "foil_layer_required",
                "title": "Foil layer file",
                "description": "Provide separate foil mask/layer for foil finishing.",
                "required": True,
                "source": "calculator_selected_operation",
            }
        )

    return [
        PrepressRequirementDraftSchema.model_validate(item)
        for item in items
    ]


def build_source_context_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> SourceContextSchema:
    context = _as_dict(submit_payload.get("context"))
    human_report = _as_dict(submit_payload.get("human_report"))

    return SourceContextSchema.model_validate(
        {
            "origin": "configurator_submit",
            "source": str(submit_payload.get("source", "")),
            "brand_code": str(
                context.get("brand_code", "") or human_report.get("brand_code", "")
            ),
            "used_catalog_source": "local_projection",
            "calculation_mode": "sandbox",
            "source_locale": str(context.get("source_locale", "")) or None,
            "source_currency": str(context.get("source_currency", "")) or None,
        }
    )


def build_calculation_output_package_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
    validation_warnings: list[dict[str, Any]] | None = None,
    manual_custom_operation_drafts: list[dict[str, Any]] | None = None,
) -> CalculationOutputPackageSchema:
    price_breakdown = build_price_breakdown_from_submit_payload(
        submit_payload=submit_payload
    )
    quote_draft = build_quote_draft_from_submit_payload(
        submit_payload=submit_payload
    )
    order_draft = build_order_draft_from_submit_payload(
        submit_payload=submit_payload
    )
    material_consumption_estimate = (
        build_material_consumption_estimate_from_submit_payload(
            submit_payload=submit_payload
        )
    )
    production_method_plan = build_production_method_plan_from_submit_payload(
        submit_payload=submit_payload
    )
    operation_sequence = build_operation_sequence_from_submit_payload(
        submit_payload=submit_payload
    )
    accounting_line_drafts = build_accounting_line_drafts_from_submit_payload(
        submit_payload=submit_payload
    )
    prepress_requirement_drafts = build_prepress_requirement_drafts_from_submit_payload(
        submit_payload=submit_payload
    )
    source_context = build_source_context_from_submit_payload(
        submit_payload=submit_payload
    )

    merged_warnings = merge_validation_warnings(
        generated=build_default_validation_warnings_from_submit_payload(
            submit_payload=submit_payload
        ),
        explicit=validation_warnings,
    )

    warnings_models = [
        ValidationWarningSchema.model_validate(item)
        for item in merged_warnings
    ]
    manual_ops_models = [
        ManualCustomOperationDraftSchema.model_validate(item)
        for item in (manual_custom_operation_drafts or [])
    ]

    payload = {
        "package_id": str(uuid4()),
        "calculation_id": str(submit_payload.get("job_public_id", "")),
        "quote_draft": price_breakdown_to_quote_draft_dict(quote_draft),
        "order_draft": order_draft.model_dump(mode="python"),
        "price_breakdown": price_breakdown.model_dump(mode="python"),
        "material_consumption_estimate": material_consumption_estimate,
        "production_method_plan": production_method_plan.model_dump(mode="python"),
        "operation_sequence": operation_sequence.model_dump(mode="python"),
        "accounting_line_drafts": [
            item.model_dump(mode="python") for item in accounting_line_drafts
        ],
        "prepress_requirement_drafts": [
            item.model_dump(mode="python") for item in prepress_requirement_drafts
        ],
        "validation_warnings": [
            item.model_dump(mode="python") for item in warnings_models
        ],
        "manual_custom_operation_drafts": [
            item.model_dump(mode="python") for item in manual_ops_models
        ],
        "source_context": source_context.model_dump(mode="python"),
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

    return CalculationOutputPackageSchema.model_validate(payload)


def price_breakdown_to_quote_draft_dict(
    quote_draft: QuoteDraftSchema,
) -> dict[str, Any]:
    return quote_draft.model_dump(mode="python")


def calculation_output_package_to_dict(
    package: CalculationOutputPackageSchema,
) -> dict[str, Any]:
    return json.loads(package.model_dump_json())

def _build_submit_payload_like_from_job(job) -> dict[str, Any]:
    human_report = _as_dict(job.human_report_json)
    external_report = _as_dict(job.external_report_json)

    return {
        "job_public_id": str(job.public_id),
        "status": job.status,
        "source": job.source,
        "reused": False,
        "locale": str(job.locale),
        "currency": str(job.currency),
        "subtotal": str(job.subtotal or ""),
        "total": str(job.total or ""),
        "context": {
            "locale": str(job.locale),
            "currency": str(job.currency),
            "source_locale": str(job.locale),
            "source_currency": str(job.currency),
            "brand_code": str(job.brand_code),
        },
        "human_report": human_report,
        "external_report": external_report,
    }


def build_calculation_output_package_for_job(
    *,
    job_public_id: str,
    validation_warnings: list[dict[str, Any]] | None = None,
    manual_custom_operation_drafts: list[dict[str, Any]] | None = None,
) -> CalculationOutputPackageSchema:
    setup_django()

    from catalog.models import CalculationJob

    try:
        UUID(str(job_public_id))
    except ValueError as exc:
        raise CalculationOutputPackageNotFoundError(
            f"Invalid calculation job id: {job_public_id}"
        ) from exc

    job = CalculationJob.objects.filter(public_id=job_public_id).first()
    if job is None:
        raise CalculationOutputPackageNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    submit_payload = _build_submit_payload_like_from_job(job)

    return build_calculation_output_package_from_submit_payload(
        submit_payload=submit_payload,
        validation_warnings=validation_warnings,
        manual_custom_operation_drafts=manual_custom_operation_drafts,
    )

def build_default_validation_warnings_from_submit_payload(
    *,
    submit_payload: dict[str, Any],
) -> list[dict[str, Any]]:
    human_report = _as_dict(submit_payload.get("human_report"))
    selected_ops = list(human_report.get("selected_operation_codes") or [])

    warnings: list[dict[str, Any]] = []

    if "foil" in selected_ops:
        warnings.append(
            {
                "code": "manual_price_confirmation_recommended",
                "message": "Recommended manual review for foil finishing before final order creation.",
                "severity": "warning",
                "field": "selected_operation_codes",
            }
        )

    material_line = _find_material_line(human_report)
    meta = _as_dict(material_line.get("meta"))
    waste_percent = Decimal(str(meta.get("waste_percent", "0.00")))

    if waste_percent > Decimal("0.00"):
        warnings.append(
            {
                "code": "waste_assumption_applied",
                "message": "Material estimate includes configured waste assumption.",
                "severity": "info",
                "field": "material_consumption_estimate",
            }
        )

    return warnings


def merge_validation_warnings(
    *,
    generated: list[dict[str, Any]],
    explicit: list[dict[str, Any]] | None = None,
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    seen: set[tuple[str, str | None]] = set()

    for item in [*(generated or []), *(explicit or [])]:
        code = str(item.get("code", "")).strip()
        field = item.get("field")
        key = (code, str(field) if field is not None else None)
        if not code or key in seen:
            continue
        seen.add(key)
        result.append(item)

    return result
```

## `apps/api/backend/calculator_engine/app/services/configurator_context.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `a523241294f81eff65be713a10a02c02a935c111945a955ea58bbd8c1a88fbd4`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class ConfiguratorContextError(ValueError):
    """Base configurator context error."""


class ConfiguratorContextNotFoundError(ConfiguratorContextError):
    """Raised when draft does not exist."""


class ConfiguratorContextValidationError(ConfiguratorContextError):
    """Raised when draft state is invalid."""


@dataclass(frozen=True, slots=True)
class DraftMaterialOption:
    code: str
    name: str
    category_code: str
    category_name: str
    form_factor: str
    density_gsm: int | None
    is_printable: bool


@dataclass(frozen=True, slots=True)
class DraftContextResult:
    draft_id: str
    step: str
    brand_code: str
    locale: str
    currency: str
    product_template_code: str | None
    material_code: str | None
    quantity: int | None
    selected_operation_codes: list[str]
    available_operation_codes: list[str]
    default_route_codes: list[str]
    material_options: list[DraftMaterialOption]
    missing_fields: list[str]
    can_select_material: bool
    can_quote: bool


@dataclass(frozen=True, slots=True)
class DraftQuoteRouteStep:
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


@dataclass(frozen=True, slots=True)
class DraftQuoteLine:
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: str
    total: str
    meta: dict[str, Any]


@dataclass(frozen=True, slots=True)
class DraftQuotePreviewResult:
    draft_id: str
    step: str
    locale: str
    currency: str
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[DraftQuoteRouteStep]
    lines: list[DraftQuoteLine]
    subtotal: Decimal
    total: Decimal


def _serialize_material_options(items: list[Any]) -> list[DraftMaterialOption]:
    result: list[DraftMaterialOption] = []
    for item in items:
        result.append(
            DraftMaterialOption(
                code=item.code,
                name=item.name,
                category_code=item.category_code,
                category_name=item.category_name,
                form_factor=item.form_factor,
                density_gsm=item.density_gsm,
                is_printable=item.is_printable,
            )
        )
    return result


def build_configurator_draft_context(*, draft_id: str) -> DraftContextResult:
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import build_product_configuration_preview

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorContextNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    template_code = draft.product_template_code or ""
    material_code = draft.material_code or ""
    quantity = draft.quantity
    selected_operation_codes = list(draft.selected_operation_codes_json or [])

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
    )

    if not template_code:
        return DraftContextResult(
            draft_id=str(draft.public_id),
            step=flow.step,
            brand_code=draft.brand_code,
            locale=draft.locale,
            currency=draft.currency,
            product_template_code=None,
            material_code=None,
            quantity=quantity,
            selected_operation_codes=selected_operation_codes,
            available_operation_codes=[],
            default_route_codes=[],
            material_options=[],
            missing_fields=flow.missing_fields,
            can_select_material=flow.can_select_material,
            can_quote=flow.can_submit,
        )

    template = ProductTemplate.objects.filter(code=template_code, active=True).first()
    if template is None:
        raise ConfiguratorContextValidationError(
            f"ProductTemplate not found: {template_code}"
        )

    material = None
    if material_code:
        material = Material.objects.filter(code=material_code, active=True).first()
        if material is None:
            raise ConfiguratorContextValidationError(
                f"Material not found: {material_code}"
            )

    preview = build_product_configuration_preview(
        template,
        material=material,
        locale=draft.locale,
    )

    return DraftContextResult(
        draft_id=str(draft.public_id),
        step=flow.step,
        brand_code=draft.brand_code,
        locale=draft.locale,
        currency=draft.currency,
        product_template_code=template_code,
        material_code=material_code or None,
        quantity=quantity,
        selected_operation_codes=selected_operation_codes,
        available_operation_codes=list(preview.available_operation_codes),
        default_route_codes=list(preview.default_route_codes),
        material_options=_serialize_material_options(list(preview.material_options)),
        missing_fields=flow.missing_fields,
        can_select_material=flow.can_select_material,
        can_quote=flow.can_submit,
    )


def build_configurator_draft_quote_preview(*, draft_id: str) -> DraftQuotePreviewResult:
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import build_price_quote

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorContextNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    template_code = draft.product_template_code or ""
    material_code = draft.material_code or ""
    quantity = draft.quantity

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
    )

    if not flow.can_preview_quote:
        raise ConfiguratorContextValidationError(
            f"Draft is not ready for quote preview. Missing fields: {', '.join(flow.missing_fields)}"
        )

    template = ProductTemplate.objects.filter(code=template_code, active=True).first()
    if template is None:
        raise ConfiguratorContextValidationError(
            f"ProductTemplate not found: {template_code}"
        )

    material = Material.objects.filter(code=material_code, active=True).first()
    if material is None:
        raise ConfiguratorContextValidationError(
            f"Material not found: {material_code}"
        )

    quote = build_price_quote(
        template,
        material,
        quantity=quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
    )

    return DraftQuotePreviewResult(
        draft_id=str(draft.public_id),
        step=flow.step,
        locale=draft.locale,
        currency=draft.currency,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        route=[
            DraftQuoteRouteStep(
                operation_code=step.operation_code,
                operation_name=step.operation_name,
                operation_group=step.operation_group,
                handler_code=step.handler_code,
                sequence_order=step.sequence_order,
                source=step.source,
            )
            for step in quote.route
        ],
        lines=[
            DraftQuoteLine(
                code=line.code,
                name=line.name,
                category=line.category,
                quantity=line.quantity,
                unit=line.unit,
                unit_price=str(line.unit_price),
                total=str(line.total),
                meta=dict(line.meta or {}),
            )
            for line in quote.lines
        ],
        subtotal=quote.subtotal,
        total=quote.total,
    )
```

## `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `42de2c06564296ec696010292462cc1e47b9a92aa0e9d3e87531568541a66a26`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any
from uuid import UUID

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class ConfiguratorDraftError(ValueError):
    """Base configurator draft error."""


class ConfiguratorDraftNotFoundError(ConfiguratorDraftError):
    """Raised when draft does not exist."""


class ConfiguratorDraftValidationError(ConfiguratorDraftError):
    """Raised when draft payload is invalid."""


class ConfiguratorDraftBrandError(ConfiguratorDraftError):
    """Raised when brand defaults cannot be resolved."""


@dataclass(frozen=True, slots=True)
class ConfiguratorDraftResult:
    draft_id: str
    status: str
    step: str
    brand_code: str
    product_template_code: str | None
    material_code: str | None
    quantity: int | None
    selected_operation_codes: list[str]
    locale: str
    currency: str
    client: dict[str, Any]
    state: dict[str, Any]
    created_at: str
    updated_at: str


def _normalize_code(value: Any) -> str:
    return str(value or "").strip().lower()


def _normalize_optional_text(value: str | None) -> str | None:
    normalized = str(value or "").strip()
    return normalized or None


def _normalize_ops(value: Any) -> list[str]:
    if value is None:
        return []
    if not isinstance(value, list):
        raise ConfiguratorDraftValidationError(
            "selected_operation_codes must be a list."
        )

    result: list[str] = []
    seen: set[str] = set()
    for item in value:
        code = str(item or "").strip().lower().replace(" ", "_")
        if not code or code in seen:
            continue
        result.append(code)
        seen.add(code)
    return result


def _to_result(draft: Any) -> ConfiguratorDraftResult:
    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )

    return ConfiguratorDraftResult(
        draft_id=str(draft.public_id),
        status=flow.status,
        step=flow.step,
        brand_code=draft.brand_code,
        product_template_code=draft.product_template_code or None,
        material_code=draft.material_code or None,
        quantity=draft.quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
        currency=draft.currency,
        client=dict(draft.client_meta_json or {}),
        state=dict(draft.state_json or {}),
        created_at=draft.created_at.isoformat(),
        updated_at=draft.updated_at.isoformat(),
    )


def create_configurator_draft(
    *,
    brand_code: str,
    locale: str | None,
    currency: str | None,
    request_context_locale: str,
    request_context_currency: str,
    client_meta: dict[str, Any] | None = None,
    state: dict[str, Any] | None = None,
) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft
    from catalog.services import resolve_brand_runtime_defaults

    normalized_brand_code = _normalize_code(brand_code)
    normalized_locale = _normalize_optional_text(locale)
    normalized_currency = _normalize_optional_text(currency)

    try:
        runtime = resolve_brand_runtime_defaults(
            brand_code=normalized_brand_code,
            explicit_locale=normalized_locale,
            explicit_currency=normalized_currency,
            fallback_locale=request_context_locale,
            fallback_currency=request_context_currency,
        )
    except Exception as exc:
        raise ConfiguratorDraftBrandError(str(exc)) from exc

    draft = ConfiguratorDraft.objects.create(
        brand_code=runtime.brand_code,
        status="draft",
        product_template_code="",
        material_code="",
        quantity=None,
        selected_operation_codes_json=[],
        locale=runtime.locale,
        currency=runtime.currency,
        client_meta_json=dict(client_meta or {}),
        state_json=dict(state or {}),
    )

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )
    draft.status = flow.status
    draft.save(update_fields=["status", "updated_at"])

    return _to_result(draft)


def get_configurator_draft(*, draft_id: str) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft

    try:
        UUID(str(draft_id))
    except ValueError as exc:
        raise ConfiguratorDraftValidationError(
            f"Invalid draft_id: {draft_id}"
        ) from exc

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorDraftNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    return _to_result(draft)


def update_configurator_draft(
    *,
    draft_id: str,
    product_template_code: str | None = None,
    material_code: str | None = None,
    quantity: int | None = None,
    selected_operation_codes: list[str] | None = None,
    state: dict[str, Any] | None = None,
) -> ConfiguratorDraftResult:
    setup_django()

    from catalog.models import ConfiguratorDraft

    try:
        UUID(str(draft_id))
    except ValueError as exc:
        raise ConfiguratorDraftValidationError(
            f"Invalid draft_id: {draft_id}"
        ) from exc

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorDraftNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    if product_template_code is not None:
        draft.product_template_code = _normalize_code(product_template_code) or ""

    if material_code is not None:
        draft.material_code = _normalize_code(material_code) or ""

    if quantity is not None:
        if quantity <= 0:
            raise ConfiguratorDraftValidationError(
                "Quantity must be greater than zero."
            )
        draft.quantity = int(quantity)

    if selected_operation_codes is not None:
        draft.selected_operation_codes_json = _normalize_ops(selected_operation_codes)

    if state is not None:
        if not isinstance(state, dict):
            raise ConfiguratorDraftValidationError("state must be an object.")
        draft.state_json = dict(state)

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )
    draft.status = flow.status

    draft.save(
        update_fields=[
            "product_template_code",
            "material_code",
            "quantity",
            "selected_operation_codes_json",
            "state_json",
            "status",
            "updated_at",
        ]
    )

    return _to_result(draft)
```

## `apps/api/backend/calculator_engine/app/services/configurator_submit.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `b8eb55e721efb8693ff4b3d0b44a33539271a4cd5468e13b894ab4b35ae356ea`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_context import (
    build_configurator_draft_quote_preview,
)
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)
from calculator_engine.app.services.intake_application import (
    IntakeApplicationBrandError,
    IntakeApplicationIdempotencyConflictError,
    IntakeApplicationNormalizationError,
    IntakeApplicationProcessingError,
    process_quote_intake,
)


class ConfiguratorSubmitError(ValueError):
    """Base configurator submit error."""


class ConfiguratorSubmitNotFoundError(ConfiguratorSubmitError):
    """Raised when draft does not exist."""


class ConfiguratorSubmitValidationError(ConfiguratorSubmitError):
    """Raised when draft is not ready for submit."""


@dataclass(frozen=True, slots=True)
class ConfiguratorSubmitContext:
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


@dataclass(frozen=True, slots=True)
class ConfiguratorDraftSubmitResult:
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorSubmitContext
    human_report: dict
    external_report: dict


def _as_decimal(value) -> Decimal:
    return Decimal(str(value))


def _preview_route_codes(preview) -> list[str]:
    return [step.operation_code for step in preview.route]


def _human_report_route_codes(report: dict) -> list[str]:
    return [str(item.get("operation_code", "")) for item in list(report.get("route") or [])]


def _external_report_route_codes(report: dict) -> list[str]:
    return [str(item) for item in list(report.get("route_codes") or [])]


def _validate_submit_matches_preview(*, preview, result) -> None:
    human_report = dict(result.human_report or {})
    external_report = dict(result.external_report or {})

    if str(preview.currency) != str(result.currency):
        raise ConfiguratorSubmitValidationError(
            "Submit result currency does not match quote preview."
        )

    if _as_decimal(preview.subtotal) != _as_decimal(result.subtotal):
        raise ConfiguratorSubmitValidationError(
            "Submit subtotal does not match quote preview."
        )

    if _as_decimal(preview.total) != _as_decimal(result.total):
        raise ConfiguratorSubmitValidationError(
            "Submit total does not match quote preview."
        )

    if str(preview.material_code) != str(human_report.get("material_code", "")):
        raise ConfiguratorSubmitValidationError(
            "Human report material_code does not match quote preview."
        )

    if str(preview.material_code) != str(external_report.get("material_code", "")):
        raise ConfiguratorSubmitValidationError(
            "External report material_code does not match quote preview."
        )

    if int(preview.quantity) != int(human_report.get("quantity", 0)):
        raise ConfiguratorSubmitValidationError(
            "Human report quantity does not match quote preview."
        )

    if int(preview.quantity) != int(external_report.get("quantity", 0)):
        raise ConfiguratorSubmitValidationError(
            "External report quantity does not match quote preview."
        )

    preview_route_codes = _preview_route_codes(preview)
    human_route_codes = _human_report_route_codes(human_report)
    external_route_codes = _external_report_route_codes(external_report)

    if preview_route_codes != human_route_codes:
        raise ConfiguratorSubmitValidationError(
            "Human report route does not match quote preview."
        )

    if preview_route_codes != external_route_codes:
        raise ConfiguratorSubmitValidationError(
            "External report route does not match quote preview."
        )

    preview_selected_ops = list(preview.selected_operation_codes or [])
    human_selected_ops = list(human_report.get("selected_operation_codes") or [])
    external_selected_ops = list(external_report.get("selected_operation_codes") or [])

    if preview_selected_ops != human_selected_ops:
        raise ConfiguratorSubmitValidationError(
            "Human report selected operations do not match quote preview."
        )

    if preview_selected_ops != external_selected_ops:
        raise ConfiguratorSubmitValidationError(
            "External report selected operations do not match quote preview."
        )


def submit_configurator_draft(
    *,
    draft_id: str,
    source: str,
    customer_ref: str,
    request_context_locale: str,
    request_context_currency: str,
) -> ConfiguratorDraftSubmitResult:
    setup_django()

    from django.utils import timezone
    from catalog.models import ConfiguratorDraft

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise ConfiguratorSubmitNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    template_code = draft.product_template_code or ""
    material_code = draft.material_code or ""
    quantity = draft.quantity

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=template_code,
        material_code=material_code,
        quantity=quantity,
    )

    if not flow.can_submit:
        raise ConfiguratorSubmitValidationError(
            f"Draft is not ready for submit. Missing fields: {', '.join(flow.missing_fields)}"
        )

    preview = build_configurator_draft_quote_preview(draft_id=draft_id)

    raw_payload = {
        "source": source,
        "brand_code": draft.brand_code,
        "customer_ref": customer_ref,
        "product_template_code": template_code,
        "material_code": material_code,
        "quantity": quantity,
        "selected_operation_codes": list(draft.selected_operation_codes_json or []),
        "locale": draft.locale or request_context_locale,
        "currency": draft.currency or request_context_currency,
        "input_payload_json": {
            "_submit_origin": "configurator_draft",
            "_draft_id": str(draft.public_id),
        },
    }

    try:
        result = process_quote_intake(
            raw_payload=raw_payload,
            request_context_locale=request_context_locale,
            request_context_currency=request_context_currency,
        )
    except (
        IntakeApplicationNormalizationError,
        IntakeApplicationProcessingError,
        IntakeApplicationBrandError,
        IntakeApplicationIdempotencyConflictError,
    ) as exc:
        raise ConfiguratorSubmitValidationError(str(exc)) from exc

    _validate_submit_matches_preview(preview=preview, result=result)

    state = dict(draft.state_json or {})
    state["last_submitted_job_public_id"] = result.job_public_id
    state["last_submitted_at"] = timezone.now().isoformat()
    state["last_preview_total"] = str(preview.total)
    state["last_preview_currency"] = str(preview.currency)
    state["last_preview_route_codes"] = _preview_route_codes(preview)

    draft.status = "submitted"
    draft.state_json = state
    draft.save(update_fields=["status", "state_json", "updated_at"])

    return ConfiguratorDraftSubmitResult(
        draft_id=str(draft.public_id),
        job_public_id=result.job_public_id,
        status=result.status,
        source=result.source,
        reused=result.reused,
        locale=result.locale,
        currency=result.currency,
        subtotal=result.subtotal,
        total=result.total,
        context=ConfiguratorSubmitContext(
            locale=result.context.locale,
            currency=result.context.currency,
            source_locale=result.context.source_locale,
            source_currency=result.context.source_currency,
            brand_code=result.context.brand_code,
        ),
        human_report=result.human_report,
        external_report=result.external_report,
    )
```

## `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `cba65eb2eade3dba3b529f3b2a36a3ec86f712274b5306aac26628c95d835729`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django
from calculator_engine.app.services.configurator_flow import (
    resolve_configurator_draft_flow_state,
)


class MaterialConsumptionProjectionError(ValueError):
    """Base material consumption projection error."""


class MaterialConsumptionProjectionNotFoundError(MaterialConsumptionProjectionError):
    """Raised when source object is not found."""


class MaterialConsumptionProjectionValidationError(MaterialConsumptionProjectionError):
    """Raised when estimate cannot be built."""


def _extract_material_line(lines: list) -> object:
    for line in lines:
        if str(line.code).startswith("material:"):
            return line
    raise MaterialConsumptionProjectionValidationError("Material line not found.")


def build_draft_material_consumption_estimate(*, draft_id: str):
    setup_django()

    from catalog.models import ConfiguratorDraft, Material, ProductTemplate
    from catalog.services import (
        assert_projection_usage,
        build_material_consumption_estimate,
        build_price_quote,
    )

    try:
        draft = ConfiguratorDraft.objects.get(public_id=draft_id)
    except ConfiguratorDraft.DoesNotExist as exc:
        raise MaterialConsumptionProjectionNotFoundError(
            f"ConfiguratorDraft not found: {draft_id}"
        ) from exc

    flow = resolve_configurator_draft_flow_state(
        current_status=draft.status,
        product_template_code=draft.product_template_code,
        material_code=draft.material_code,
        quantity=draft.quantity,
    )

    if not flow.can_estimate_material_consumption:
        raise MaterialConsumptionProjectionValidationError(
            "Draft is not ready for material consumption estimate."
        )

    template = ProductTemplate.objects.filter(
        code=draft.product_template_code,
        active=True,
    ).first()
    if template is None:
        raise MaterialConsumptionProjectionValidationError(
            f"ProductTemplate not found: {draft.product_template_code}"
        )

    material = Material.objects.filter(
        code=draft.material_code,
        active=True,
    ).first()
    if material is None:
        raise MaterialConsumptionProjectionValidationError(
            f"Material not found: {draft.material_code}"
        )

    assert_projection_usage(
        entity_type="product_template",
        code=template.code,
        source_system=template.source_system,
        intended_usage="calculation_input",
    )
    assert_projection_usage(
        entity_type="material",
        code=material.code,
        source_system=material.source_system,
        intended_usage="calculation_input",
    )

    quote = build_price_quote(
        template,
        material,
        quantity=draft.quantity,
        selected_operation_codes=list(draft.selected_operation_codes_json or []),
        locale=draft.locale,
    )
    material_line = _extract_material_line(list(quote.lines))

    requested_quantity = int(
        material_line.meta.get("requested_quantity", draft.quantity)
    )

    return build_material_consumption_estimate(
        context_type="draft",
        source_ref=str(draft.public_id),
        draft_ref=str(draft.public_id),
        material_ref=material.code,
        material_name_snapshot=material_line.name,
        requested_quantity=requested_quantity,
        actual_material_quantity=material_line.quantity,
        unit=material_line.unit,
        calculation_basis="quote_material_line",
        warnings=[],
        metadata=dict(material_line.meta or {}),
    )


def build_calculation_job_material_consumption_estimate(*, job_public_id: str):
    setup_django()

    from catalog.models import CalculationJob
    from catalog.services import (
        assert_projection_usage,
        build_material_consumption_estimate,
    )

    job = CalculationJob.objects.filter(public_id=job_public_id).first()
    if job is None:
        raise MaterialConsumptionProjectionNotFoundError(
            f"CalculationJob not found: {job_public_id}"
        )

    report = dict(job.external_report_json or {})
    lines = list(report.get("lines") or [])

    material_line = None
    for line in lines:
        if str(line.get("code", "")).startswith("material:"):
            material_line = line
            break

    if material_line is None:
        raise MaterialConsumptionProjectionValidationError(
            "Material line not found in calculation job."
        )

    requested_quantity = int(
        material_line.get("meta", {}).get("requested_quantity", job.quantity)
    )
    material_ref = str(job.material_code)

    assert_projection_usage(
        entity_type="material",
        code=material_ref,
        source_system="library",
        intended_usage="calculation_input",
    )

    return build_material_consumption_estimate(
        context_type="calculation_job",
        source_ref=str(job.public_id),
        quote_ref=str(job.public_id),
        calculation_job_ref=str(job.public_id),
        material_ref=material_ref,
        material_name_snapshot=str(material_line["name"]),
        requested_quantity=requested_quantity,
        actual_material_quantity=int(material_line["quantity"]),
        unit=str(material_line["unit"]),
        calculation_basis="calculation_job_external_report",
        warnings=[],
        metadata=dict(material_line.get("meta") or {}),
    )
```

## `apps/api/backend/calculator_engine/shared/config.py`

- packet_role: `SUPPORTING_REFERENCE_OR_IMPORT`
- sha256: `ce5e297e71832d73e45d0eba9244d435198726033c7976c6b27f6ae80a5e5514`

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

## `support/tests/unit/test_catalog_sync.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `b5d51b1e35ed36a03eef073819ea855371da0fe4081d36fdee80ef36a8ac707c`

```python
from __future__ import annotations

from datetime import datetime, timezone

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import (
    CatalogSyncIssue,
    Material,
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductType,
    UiBrand,
)

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.library_client import (
    LibraryMaterialCategoryDTO,
    LibraryMaterialDTO,
    LibraryOperationTypeDTO,
)
from catalog.services.library_client_fake import FakeLibraryCatalogClient
from catalog.services.library_client import LibraryProductTemplateDTO


class FixedFakeLibraryCatalogClient(FakeLibraryCatalogClient):
    def _now(self) -> datetime:
        return datetime(2026, 1, 1, tzinfo=timezone.utc)


class BrokenLibraryCatalogClient(FixedFakeLibraryCatalogClient):
    def fetch_materials(self):
        return [
            LibraryMaterialDTO(
                external_id="broken-mat-1",
                code="broken_material_sync",
                name_i18n={"uk": "Broken Material"},
                category_code="missing_category_code",
                form_factor="sheet",
                density_gsm=100,
                is_printable=True,
                active=True,
                updated_at=datetime(2026, 1, 1, tzinfo=timezone.utc),
            )
        ]

class BrokenTemplateLibraryCatalogClient(FixedFakeLibraryCatalogClient):
    def fetch_product_templates(self, since=None):
        now = self._now()
        return [
            LibraryProductTemplateDTO(
                external_id="broken-template-1",
                code="broken_template_sync",
                name_i18n={"uk": "Broken Template"},
                description_i18n={},
                product_type_code="missing_product_type",
                active=True,
                sort_order=999,
                allowed_material_categories_json=[],
                parameter_schema_json={},
                ui_schema_json={},
                route_profile="default",
                pricing_profile="default",
                updated_at=now,
            )
        ]


def test_run_catalog_sync_becomes_partial_on_missing_product_type_for_template() -> None:
    run = run_catalog_sync(client=BrokenTemplateLibraryCatalogClient(), sync_mode="full")

    assert run.status == "partial"
    assert run.error_count >= 1

    issue = CatalogSyncIssue.objects.filter(run=run, entity_type="product_template").first()
    assert issue is not None
    assert issue.code == "sync_error" 
```

## `support/tests/unit/test_catalog_sync_alerts.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `8637745ce43ece20d5fd1ae456abd77bdeb429b12c51e13c06b5f05ec694899e`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import CatalogSyncIssue, CatalogSyncRun
from catalog.services.catalog_sync_alerts import (
    build_catalog_sync_alert_message,
    notify_catalog_sync_issues,
)


def test_build_catalog_sync_alert_message_contains_summary() -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="partial",
        created_count=1,
        updated_count=2,
        skipped_count=3,
        error_count=1,
    )
    CatalogSyncIssue.objects.create(
        run=run,
        entity_type="material",
        external_id="ext-1",
        code="sync_error",
        message="Missing category",
        payload_json={"code": "broken_material"},
    )

    message = build_catalog_sync_alert_message(run)

    assert "Catalog sync issues detected" in message
    assert "status=partial" in message
    assert "errors=1" in message
    assert "material (ext-1): sync_error" in message


def test_notify_catalog_sync_issues_skips_when_no_errors(monkeypatch) -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="success",
        error_count=0,
    )

    called = {"sent": False}

    def fake_send(_message: str) -> bool:
        called["sent"] = True
        return True

    monkeypatch.setattr(
        "calculator_engine.adapters.alerts.telegram.send_telegram_alert",
        fake_send,
    )

    sent = notify_catalog_sync_issues(run)

    assert sent is False
    assert called["sent"] is False


def test_notify_catalog_sync_issues_sends_when_errors_exist(monkeypatch) -> None:
    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode="full",
        status="partial",
        error_count=1,
    )
    CatalogSyncIssue.objects.create(
        run=run,
        entity_type="material",
        external_id="ext-2",
        code="sync_error",
        message="Broken payload",
        payload_json={},
    )

    captured = {"message": None}

    def fake_send(message: str) -> bool:
        captured["message"] = message
        return True

    monkeypatch.setattr(
        "calculator_engine.adapters.alerts.telegram.send_telegram_alert",
        fake_send,
    )

    sent = notify_catalog_sync_issues(run)

    assert sent is True
    assert captured["message"] is not None
    assert "errors=1" in captured["message"]
```

## `support/tests/unit/test_catalog_sync_api.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `40e1b6105e7d1ccc9540f20bfd921417757053a36e714992a92903aeedc74c72`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app
from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.library_client_fake import FakeLibraryCatalogClient

client = TestClient(app)


def test_get_latest_catalog_sync_run() -> None:
    run = run_catalog_sync(client=FakeLibraryCatalogClient(), sync_mode="full")

    response = client.get("/catalog-sync/runs/latest")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["run_public_id"] == str(run.public_id)
    assert data["source_system"] == "library"
    assert data["sync_mode"] == "full"
    assert data["status"] in {"success", "partial"}
```

## `support/tests/unit/test_imposition_service.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `12a140473bde5e8d8b6a29c5ce6d7c5cde06f2c381394396e978e55b909a45b8`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.models import ImpositionJob
from catalog.services import build_imposition_job


def test_build_imposition_job_for_business_card() -> None:
    job = build_imposition_job(
        product_template_code="business_card_standard",
        material_code="tintoretto_neve_300",
        quantity=100,
    )

    assert job.status == "completed"
    assert job.layout_mode in {"step_repeat", "n_up", "none", "manual"}
    assert job.product_template_code == "business_card_standard"


def test_build_imposition_job_rejects_unknown_template() -> None:
    try:
        build_imposition_job(
            product_template_code="missing_template",
            material_code="tintoretto_neve_300",
            quantity=100,
        )
    except Exception as exc:
        assert "ProductTemplate not found" in str(exc)
    else:
        raise AssertionError("Expected ProductTemplate not found error")
```

## `support/tests/unit/test_material_consumption.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `5047478655d2ee060611dd46c50049caac7cb62e482061d1ce7476835e680004`

```python
from __future__ import annotations

from decimal import Decimal

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services import build_material_consumption_estimate
from calculator_engine.app.services.material_consumption_projection import (
    build_calculation_job_material_consumption_estimate,
    build_draft_material_consumption_estimate,
)

from calculator_engine.app.services.configurator_drafts import (
    create_configurator_draft,
    update_configurator_draft,
)

def test_build_material_consumption_estimate_standalone() -> None:
    estimate = build_material_consumption_estimate(
        context_type="standalone",
        source_ref="example:standalone",
        material_ref="tintoretto_neve_300",
        material_name_snapshot="Tintoretto Neve 300",
        requested_quantity=100,
        actual_material_quantity=105,
        unit="sheet",
        calculation_basis="example_fixture",
    )

    assert estimate.context_type == "standalone"
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")
    assert estimate.unit == "sheet"


def test_draft_material_consumption_estimate() -> None:
    
    created = create_configurator_draft(
        brand_code="printmaster_pl",
        locale=None,
        currency=None,
        request_context_locale="en",
        request_context_currency="USD",
        client_meta={},
        state={},
    )

    update_configurator_draft(
        draft_id=created.draft_id,
        product_template_code="business_card_standard",
        material_code="tintoretto_neve_300",
        quantity=100,
        selected_operation_codes=["foil"],
        state={},
    )

    estimate = build_draft_material_consumption_estimate(draft_id=created.draft_id)

    assert estimate.context_type == "draft"
    assert estimate.draft_ref == created.draft_id
    assert estimate.material_ref == "tintoretto_neve_300"
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")


def test_calculation_job_material_consumption_estimate() -> None:
    from catalog.models import Material, ProductTemplate
    from catalog.services import process_calculation_request
    from catalog.services.calculation_contracts import CalculationRequest

    material = Material.objects.get(code="tintoretto_neve_300")
    template = ProductTemplate.objects.get(code="business_card_standard")

    request = CalculationRequest(
        source="manual",
        brand_code="printmaster_pl",
        customer_ref="",
        external_order_id=None,
        external_customer_id=None,
        idempotency_key=None,
        product_template_code=template.code,
        material_code=material.code,
        quantity=100,
        selected_operation_codes=("foil",),
        locale="pl",
        currency="EUR",
        input_payload_json={},
    )

    job, result, reused = process_calculation_request(request)
    assert reused is False

    estimate = build_calculation_job_material_consumption_estimate(
        job_public_id=str(job.public_id)
    )

    assert estimate.context_type == "calculation_job"
    assert estimate.calculation_job_ref == str(job.public_id)
    assert estimate.requested_quantity == 100
    assert estimate.actual_material_quantity == 105
    assert estimate.waste_quantity == 5
    assert estimate.waste_percent == Decimal("5.00")


def test_material_consumption_estimate_is_not_reservation() -> None:
    estimate = build_material_consumption_estimate(
        context_type="standalone",
        source_ref="example:standalone",
        material_ref="tintoretto_neve_300",
        material_name_snapshot="Tintoretto Neve 300",
        requested_quantity=100,
        actual_material_quantity=105,
        unit="sheet",
        calculation_basis="example_fixture",
    )

    assert estimate.context_type in {"draft", "quote", "calculation_job", "standalone"}
    assert "reservation" not in estimate.calculation_basis.lower()
```

## `support/tests/unit/test_projection_boundaries.py`

- packet_role: `SUPPORTING_TEST`
- sha256: `605430f1aff76672a733960571835ecb70ba8437036eb93ddee4dca506be0153`

```python
from __future__ import annotations

from calculator_engine.adapters.django_bootstrap import setup_django

setup_django()

from catalog.services import (
    ProjectionBoundaryError,
    assert_projection_usage,
    build_projection_boundary_descriptor,
)


def test_library_material_is_projection_only() -> None:
    descriptor = build_projection_boundary_descriptor(
        entity_type="material",
        code="tintoretto_neve_300",
        source_system="library",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False
    assert descriptor.projection_kind == "library_import_projection"


def test_library_material_allows_calculation_input_usage() -> None:
    descriptor = assert_projection_usage(
        entity_type="material",
        code="tintoretto_neve_300",
        source_system="library",
        intended_usage="calculation_input",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False


def test_library_material_rejects_canonical_truth_usage() -> None:
    try:
        assert_projection_usage(
            entity_type="material",
            code="tintoretto_neve_300",
            source_system="library",
            intended_usage="canonical_truth",
        )
    except ProjectionBoundaryError as exc:
        assert "non-canonical" in str(exc)
        assert "canonical_truth" in str(exc)
    else:
        raise AssertionError("Expected ProjectionBoundaryError")


def test_ui_brand_rejects_global_registry_usage() -> None:
    try:
        assert_projection_usage(
            entity_type="ui_brand",
            code="printmaster_pl",
            source_system="library",
            intended_usage="global_registry",
        )
    except ProjectionBoundaryError as exc:
        assert "global_registry" in str(exc)
    else:
        raise AssertionError("Expected ProjectionBoundaryError")


def test_local_product_template_is_still_non_canonical_projection() -> None:
    descriptor = build_projection_boundary_descriptor(
        entity_type="product_template",
        code="business_card_standard",
        source_system="local",
    )

    assert descriptor.is_projection is True
    assert descriptor.is_canonical is False
    assert descriptor.projection_kind == "local_projection"
```
