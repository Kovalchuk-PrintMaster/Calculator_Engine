# Calculator Engine L0 — P07 Semantic Packet v0.1

## Packet identity

- Packet: `P07 api_runtime_request_context_health_and_observability`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Upstream: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **19**
- Supporting dependency files: **16**
- Focused test files: **8**

## Semantic review questions

1. What is the actual FastAPI application composition and which routers/middleware are live at startup?
2. How is request_id created, accepted from clients, propagated through request state/context and returned to callers?
3. What exactly is RequestContext, which values are request-scoped, and which values are defaults/configuration rather than user truth?
4. Are locale/currency/brand/customer/request identifiers propagated consistently across middleware, dependencies and error paths?
5. What API error contract is current and do all failures preserve request correlation metadata?
6. What does /health prove: process liveness only, dependency readiness, database reachability, or something else?
7. What does /doctor prove, and are its checks operational diagnostics rather than release/readiness authority?
8. What does /meta expose and is any field stale, hard-coded, placeholder, or semantically stronger than runtime evidence supports?
9. How is logging configured, and are structured/correlation fields consistently attached to application logs?
10. Are logging/request-context mechanisms duplicated across adapters, shared utilities and middleware?
11. Do any runtime surfaces directly activate external integrations or widen module authority?
12. Are there legacy/superseded runtime paths, routers, middleware, or error models still mounted?
13. Which runtime/configuration failures are fail-fast versus best-effort/degraded?
14. How should the P06 failed/pending saved-job projection gap be classified relative to P07 API/error semantics?
15. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Focused test collection

```text
support/tests/unit/test_doctor.py::test_doctor_endpoint
support/tests/unit/test_health_endpoint.py::test_health_returns_ok_status
support/tests/unit/test_logging_basic.py::test_logging_writes_without_errors
support/tests/unit/test_logging_request_id.py::test_request_id_appears_in_log_records
support/tests/unit/test_meta_router.py::test_meta_ping
support/tests/unit/test_meta_router.py::test_meta_info
support/tests/unit/test_request_context_api.py::test_preview_uses_explicit_locale
support/tests/unit/test_request_context_api.py::test_preview_uses_accept_language_fallback
support/tests/unit/test_request_context_api.py::test_quote_uses_geo_defaults_for_europe
support/tests/unit/test_request_context_api.py::test_quote_uses_geo_defaults_for_non_europe
support/tests/unit/test_request_id_middleware.py::test_request_id_is_generated
support/tests/unit/test_request_id_middleware.py::test_request_id_is_propagated
support/tests/unit/test_sanity.py::test_imports_and_paths

13 tests collected in 0.67s
```

## Supporting-symbol discovery

### `FastAPI`

- `apps/api/backend/calculator_engine/adapters/db/session.py`
- `apps/api/backend/calculator_engine/adapters/django_bootstrap.py`
- `apps/api/backend/calculator_engine/app/main.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `docs/architecture/04-db.md`
- `docs/architecture/overview.md`

### `RequestContext`

- `apps/api/backend/calculator_engine/app/dependencies/context.py`
- `apps/api/backend/calculator_engine/app/routers/brands.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/shared/request_context.py`

### `get_request_context`

- `apps/api/backend/calculator_engine/app/dependencies/context.py`
- `apps/api/backend/calculator_engine/app/routers/brands.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`

### `request_id`

- `apps/api/backend/calculator_engine/adapters/logging/request_id.py`
- `apps/api/backend/calculator_engine/adapters/logging/setup.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/shared/request_context.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `docs/architecture/03-logging.md`
- `docs/architecture/04-db.md`
- `support/tests/unit/test_logging_request_id.py`
- `support/tests/unit/test_request_id_middleware.py`

### `RequestIdMiddleware`

- `apps/api/backend/calculator_engine/app/middleware.py`

### `ApiError`

- `apps/api/backend/calculator_engine/app/api_errors.py`

### `api_error`

- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`

### `health`

- `apps/api/backend/calculator_engine/app/main.py`
- `apps/api/backend/calculator_engine/domain/doctor/checks.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `docs/architecture/03-logging.md`
- `docs/architecture/04-db.md`
- `support/tests/unit/test_health_endpoint.py`
- `support/tests/unit/test_request_id_middleware.py`

### `doctor`

- `apps/api/backend/calculator_engine/app/main.py`
- `apps/api/backend/calculator_engine/app/routers/doctor.py`
- `apps/api/backend/calculator_engine/domain/doctor/checks.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `support/tests/unit/test_doctor.py`

### `meta`

- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/main.py`
- `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`
- `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/routers/doctor.py`
- `apps/api/backend/calculator_engine/app/routers/intake.py`
- `apps/api/backend/calculator_engine/app/routers/meta.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/schemas/material_consumption.py`
- `apps/api/backend/calculator_engine/app/schemas/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/services/intake_application.py`
- `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `docs/architecture/04-db.md`
- `support/tests/unit/test_calculation_output_package_api.py`
- `support/tests/unit/test_calculation_output_package_contracts.py`
- `support/tests/unit/test_catalog_sync_api.py`
- `support/tests/unit/test_configurator_drafts_api.py`
- `support/tests/unit/test_doctor.py`
- `support/tests/unit/test_intake_quote_api.py`
- `support/tests/unit/test_material_consumption.py`
- `support/tests/unit/test_meta_router.py`
- `support/tests/unit/test_price_quote.py`
- `support/tests/unit/test_reports_api.py`
- `support/tests/unit/test_request_id_middleware.py`

### `setup_logging`

- `apps/api/backend/calculator_engine/adapters/logging/setup.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/03-logging.md`
- `support/tests/unit/test_logging_basic.py`
- `support/tests/unit/test_logging_request_id.py`

### `logging`

- `apps/api/backend/calculator_engine/adapters/alerts/telegram.py`
- `apps/api/backend/calculator_engine/adapters/logging/setup.py`
- `docs/architecture/01-HandBook.md`
- `docs/architecture/02-architecture.md`
- `docs/architecture/03-logging.md`
- `docs/architecture/04-db.md`
- `support/tests/unit/test_logging_basic.py`
- `support/tests/unit/test_logging_request_id.py`

## Primary P07 files

## `apps/api/backend/calculator_engine/adapters/logging/request_id.py`

- packet_role: `PRIMARY`
- sha256: `ae6c472fa6f4835ce4ddbbbe0ba52d52806e1b544b49bf6d94a64d1222b3dab6`

```python
"""Контекстний request_id для кореляції логів.

Призначення:
    - Єдине джерело правди для request_id.
    - Доступний і з middleware, і з логера, і з тестів.

Використання:
    REQUEST_ID_VAR.set("abc-123")
    ...
    rid = REQUEST_ID_VAR.get()
"""

from __future__ import annotations

from contextvars import ContextVar

# Контекстна змінна: в межах одного запиту (асинхронного контексту)
# тримає ідентифікатор request_id.
REQUEST_ID_VAR: ContextVar[str | None] = ContextVar("request_id", default=None)

```

## `apps/api/backend/calculator_engine/adapters/logging/setup.py`

- packet_role: `PRIMARY`
- sha256: `072c7f889359107d2124f262bf5ad7cf01f8414d4e4aa2c62720b62250e1333b`

```python
"""Єдине місце ініціалізації логування.

Що робить:
    - Конфігурує root-логер так, щоб pytest caplog бачив записи.
    - Інжектить request_id у КОЖЕН LogRecord через LogRecordFactory (працює з caplog).
    - Додає зручний консольний форматер і (опційно) CSV-хендлер.

Політика:
    - НЕ видаляємо сторонні хендлери (наприклад, caplog).
    - Наші хендлери позначаємо атрибутом `_ce_managed = True` і лише їх прибираємо при повторній ініціалізації.
    - Рівень root: DEBUG якщо debug=True, інакше INFO.
    - Уже створеним логерам виставляємо NOTSET, аби вони успадковували рівень root.
"""

from __future__ import annotations

import logging
from logging import Handler, LogRecord

from calculator_engine.shared.paths import app_paths

# ЄДИНЕ джерело request_id
from calculator_engine.shared.request_context import REQUEST_ID_VAR

# ---------- Форматери ----------


class PlainFormatter(logging.Formatter):
    """Людяний формат для консолі: `[ LEVEL] logger request_id: message`."""

    def format(self, record: LogRecord) -> str:
        level = f"{record.levelname:>5}"
        logger_name = record.name
        request_id = getattr(record, "request_id", None) or "None"
        msg = record.getMessage()
        return f"[ {level}] {logger_name} {request_id}: {msg}"


class CsvFormatter(logging.Formatter):
    """Спрощений CSV: час;рівень;логер;request_id;повідомлення."""

    def format(self, record: LogRecord) -> str:
        ts = self.formatTime(record, datefmt="%Y-%m-%d %H:%M:%S")
        level = record.levelname
        logger_name = record.name
        request_id = getattr(record, "request_id", "") or ""
        msg = record.getMessage().replace("\n", "\\n")
        return f"{ts};{level};{logger_name};{request_id};{msg}"


# ---------- Сервісні утиліти ----------


def _attach_request_id_to_all_records() -> None:
    """Інжектити request_id у КОЖЕН LogRecord через LogRecordFactory.

    Це надійніше за фільтри на логерах/хендлерах, бо працює навіть із pytest caplog.
    """
    orig_factory = logging.getLogRecordFactory()

    def record_factory(*args, **kwargs):
        rec = orig_factory(*args, **kwargs)
        try:
            rid = REQUEST_ID_VAR.get()
        except Exception:
            rid = None
        # Інжектимо атрибут незалежно від того, який хендлер/логер спрацював
        if not hasattr(rec, "request_id"):
            rec.request_id = rid
        return rec

    logging.setLogRecordFactory(record_factory)


def _mark_and_add(handler: Handler, root: logging.Logger) -> None:
    """Позначити наш handler і додати до root."""
    handler._ce_managed = True
    root.addHandler(handler)


def _remove_our_handlers(root: logging.Logger) -> None:
    """Прибрати лише хендлери, які ми додавали раніше."""
    for h in list(root.handlers):
        if getattr(h, "_ce_managed", False):
            root.removeHandler(h)


def _make_existing_loggers_inherit_root() -> None:
    """Скинути рівень уже створених логерів до NOTSET (успадковують root)."""
    mgr = logging.root.manager
    for _name, lg in list(mgr.loggerDict.items()):
        if isinstance(lg, logging.Logger):
            lg.setLevel(logging.NOTSET)


# ---------- Публічна точка входу ----------


def setup_logging(*, debug: bool = False, enable_csv: bool = True) -> None:
    """Ініціалізувати логування проєкту.

    Параметри:
        debug: якщо True — root рівень DEBUG, інакше INFO.
        enable_csv: якщо True — додати CSV-файл із агрегованими логами.
    """
    # 0) Глобально інжектимо request_id у LogRecord
    _attach_request_id_to_all_records()

    root = logging.getLogger()

    # 1) Прибрати лише наші попередні хендлери
    _remove_our_handlers(root)

    # 2) Рівень root
    root.setLevel(logging.DEBUG if debug else logging.INFO)

    # 3) Усі вже існуючі логери -> NOTSET (успадковують root)
    _make_existing_loggers_inherit_root()

    # 4) Консольний handler (видимий у caplog)
    console = logging.StreamHandler()
    console.setFormatter(PlainFormatter())
    _mark_and_add(console, root)

    # 5) За потреби — CSV handler
    if enable_csv:
        csv_path = app_paths.logs_dir / "app.csv"
        csv_file = logging.FileHandler(csv_path, encoding="utf-8")
        csv_file.setFormatter(CsvFormatter())
        _mark_and_add(csv_file, root)

```

## `apps/api/backend/calculator_engine/app/api_errors.py`

- packet_role: `PRIMARY`
- sha256: `ccf96fd0a49b9d49a7fa1cf2678fc1c28687848c0e1652d2c98cb2fec7e944a6`

```python
from __future__ import annotations

from typing import Literal

from fastapi.responses import JSONResponse
from pydantic import BaseModel

from calculator_engine.shared.request_context import REQUEST_ID_VAR


class ApiMeta(BaseModel):
    schema_version: str
    request_id: str


class ApiErrorBody(BaseModel):
    code: str
    message: str
    detail: str
    request_id: str
    retryable: bool


class ApiErrorEnvelope(BaseModel):
    status: Literal["error"]
    error: ApiErrorBody
    meta: ApiMeta


def build_api_meta() -> ApiMeta:
    request_id = REQUEST_ID_VAR.get("-")
    return ApiMeta(
        schema_version="v1",
        request_id=request_id,
    )


def build_api_error_response(
    *,
    status_code: int,
    code: str,
    message: str,
    detail: str,
    retryable: bool = False,
) -> JSONResponse:
    request_id = REQUEST_ID_VAR.get("-")
    payload = ApiErrorEnvelope(
        status="error",
        error=ApiErrorBody(
            code=code,
            message=message,
            detail=detail,
            request_id=request_id,
            retryable=retryable,
        ),
        meta=build_api_meta(),
    )
    return JSONResponse(
        status_code=status_code,
        content=payload.model_dump(mode="json"),
    )


def build_intake_processing_error_response(detail: str) -> JSONResponse:
    if detail.startswith("UiBrand not found:"):
        return build_api_error_response(
            status_code=400,
            code="brand_not_found",
            message="Brand not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Material not found:"):
        return build_api_error_response(
            status_code=400,
            code="material_not_found",
            message="Material not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("ProductTemplate not found:"):
        return build_api_error_response(
            status_code=400,
            code="product_template_not_found",
            message="Product template not found.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Invalid selected operations"):
        return build_api_error_response(
            status_code=400,
            code="invalid_selected_operations",
            message="Selected operations are invalid for current configuration.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("Quantity is required.") or detail.startswith("Quantity must"):
        return build_api_error_response(
            status_code=400,
            code="invalid_quantity",
            message="Quantity is invalid.",
            detail=detail,
            retryable=False,
        )

    if detail.startswith("selected_operation_codes must be a list."):
        return build_api_error_response(
            status_code=400,
            code="invalid_selected_operation_codes",
            message="selected_operation_codes must be a list.",
            detail=detail,
            retryable=False,
        )

    return build_api_error_response(
        status_code=400,
        code="intake_processing_error",
        message="Intake request cannot be processed.",
        detail=detail,
        retryable=False,
    )
```

## `apps/api/backend/calculator_engine/app/dependencies/context.py`

- packet_role: `PRIMARY`
- sha256: `280ce5e9d17b14f6cec123a682e6a3654367a2f5ad669e1c98d57702ac54a7b7`

```python
from __future__ import annotations

from fastapi import Header, Query

from calculator_engine.shared.request_context import (
    ResolvedRequestContext,
    resolve_request_context,
)


def get_request_context(
    locale: str | None = Query(default=None),
    currency: str | None = Query(default=None),
    accept_language: str | None = Header(default=None, alias="Accept-Language"),
    cf_ipcountry: str | None = Header(default=None, alias="CF-IPCountry"),
    x_country_code: str | None = Header(default=None, alias="X-Country-Code"),
    x_geo_country: str | None = Header(default=None, alias="X-Geo-Country"),
) -> ResolvedRequestContext:
    country_code = x_country_code or cf_ipcountry or x_geo_country

    return resolve_request_context(
        explicit_locale=locale,
        explicit_currency=currency,
        accept_language=accept_language,
        country_code=country_code,
    )
```

## `apps/api/backend/calculator_engine/app/main.py`

- packet_role: `PRIMARY`
- sha256: `5fe26793245980390879e2229a5c5b1e140f1448826f320541dd02012b281fce`

```python
"""App entrypoint (ASGI application) for the Calculator Engine."""

from __future__ import annotations

from typing import Literal

from fastapi import FastAPI
from pydantic import BaseModel

from calculator_engine.app.middleware import setup_middleware
from calculator_engine.app.routers.doctor import router as doctor_router
from calculator_engine.app.routers.materials import router as materials_router
from calculator_engine.app.routers.meta import router as meta_router
from calculator_engine.app.routers.price import router as price_router
from calculator_engine.app.routers.configuration_preview import (
     router as configuration_preview_router,)
from calculator_engine.app.routers.quote_preview import router as quote_preview_router
from calculator_engine.app.routers.brands import router as brands_router
from calculator_engine.app.routers.intake import router as intake_router
from calculator_engine.app.routers.reports import router as reports_router
from calculator_engine.app.routers.configurator_drafts import (
    router as configurator_drafts_router,
)
from calculator_engine.app.routers.catalog_sync import router as catalog_sync_router

app = FastAPI(
    title="Calculator Engine",
    version="0.0.1",
    docs_url="/docs",
    redoc_url="/redoc",
)


class HealthResponse(BaseModel):
    """Stable response schema for /health."""

    status: Literal["ok"]
    service: str
    version: str
    docs: str


@app.get("/health", summary="Liveness probe", tags=["meta"], response_model=HealthResponse)
def health() -> HealthResponse:
    """Return a minimal liveness payload."""
    return HealthResponse(
        status="ok",
        service="Calculator Engine",
        version=app.version or "0.0.1",
        docs="/docs",
    )


app.include_router(meta_router)
app.include_router(doctor_router)
app.include_router(price_router)
app.include_router(materials_router)
app.include_router(configuration_preview_router)
app.include_router(quote_preview_router)
app.include_router(brands_router)
app.include_router(intake_router)
app.include_router(reports_router)
app.include_router(configurator_drafts_router)
app.include_router(catalog_sync_router)

setup_middleware(app)

```

## `apps/api/backend/calculator_engine/app/middleware.py`

- packet_role: `PRIMARY`
- sha256: `d47c6905eb5befdbba454fcd77285e80a33bdc293c95b08aefdc000a38cafa2e`

```python
"""
Middleware-шар для додаткових перехоплень:
    - X-Request-ID: прийняти з клієнта або згенерувати; покласти у контекст;
      повернути у відповідь для трасування.

Розширення:
    - Можна додати інші cross-cutting concerns (rate limit, CORS, тощо).
"""

from __future__ import annotations

import uuid

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint

from calculator_engine.shared.request_context import REQUEST_ID_VAR


class RequestIdMiddleware(BaseHTTPMiddleware):
    """
    Забезпечує наявність X-Request-ID:
        - Приймає з заголовків або генерує новий UUID4.
        - Кладе значення у контекст (ContextVar) для логів.
        - Додає X-Request-ID у відповідь.
    """

    header_name = "X-Request-ID"

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        incoming = request.headers.get(self.header_name)
        rid = incoming or str(uuid.uuid4())

        # зберігаємо у контексті для логів
        token = REQUEST_ID_VAR.set(rid)
        try:
            response = await call_next(request)
        finally:
            # відновлюємо попереднє значення, щоб не протікало між запитами
            REQUEST_ID_VAR.reset(token)

        # повертаємо заголовок клієнту
        response.headers[self.header_name] = rid
        return response


def setup_middleware(app) -> None:
    """
    Підключаємо всі middleware одного місця (точка входу main.py).
    """
    app.add_middleware(RequestIdMiddleware)

```

## `apps/api/backend/calculator_engine/app/routers/doctor.py`

- packet_role: `PRIMARY`
- sha256: `144e8e208711735046456c253fe5aaa79b2362b97c52953703429765d32cd707`

```python
"""Doctor router."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.domain.doctor.checks import run_all_checks
from calculator_engine.shared.config import app_config

router = APIRouter(
    prefix="/meta",
    tags=["meta"],
    responses={404: {"description": "Not found"}},
)


class DoctorCheckResponse(BaseModel):
    """Single doctor check item."""

    name: str
    status: Literal["ok", "down"]
    detail: str


class DoctorResponse(BaseModel):
    """Response schema for GET /meta/doctor."""

    overall: Literal["ok", "degraded", "down"]
    checks: list[DoctorCheckResponse]


@router.get("/doctor", summary="Doctor endpoint", response_model=DoctorResponse)
def doctor() -> DoctorResponse:
    """Return lightweight diagnostic checks for the service."""
    result = run_all_checks(
        app_name=app_config.app_name,
        postgres_dsn=app_config.postgres_dsn,
        redis_url=app_config.redis_url,
    )

    return DoctorResponse(
        overall=result.overall,
        checks=[
            DoctorCheckResponse(
                name=item.name,
                status=item.status,
                detail=item.detail,
            )
            for item in result.checks
        ],
    )

```

## `apps/api/backend/calculator_engine/app/routers/meta.py`

- packet_role: `PRIMARY`
- sha256: `92b133854ae09c42ef39f8339ed777bc5738e9c6f7476fa5922b8947f0c099c7`

```python
"""Meta router."""

from __future__ import annotations

from typing import Literal

from fastapi import APIRouter
from pydantic import BaseModel

from calculator_engine.shared.config import app_config

router = APIRouter(
    prefix="/meta",
    tags=["meta"],
    responses={404: {"description": "Not found"}},
)


class PingResponse(BaseModel):
    """Response schema for GET /meta/ping."""

    status: Literal["ok"]
    pong: Literal[1]


class InfoResponse(BaseModel):
    """Response schema for GET /meta/info."""

    service: str
    version: str
    env: str
    docs: str


@router.get("/ping", summary="Cheap ping endpoint", response_model=PingResponse)
def ping() -> PingResponse:
    """Return a tiny payload for ultra-fast liveness checks."""
    return PingResponse(status="ok", pong=1)


@router.get("/info", summary="Service info", response_model=InfoResponse)
def info() -> InfoResponse:
    """Expose minimal service metadata for humans and dashboards."""
    return InfoResponse(
        service=app_config.app_name,
        version="0.0.1",
        env=app_config.env,
        docs="/docs",
    )

```

## `apps/api/backend/calculator_engine/domain/doctor/checks.py`

- packet_role: `PRIMARY`
- sha256: `bba41b0fcab3ef8b9ac8ba066b932dcc003293fd63c284c5c16568618146802b`

```python
"""Domain logic for service health/doctor checks."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Literal

CheckStatus = Literal["ok", "down"]
OverallStatus = Literal["ok", "degraded", "down"]


@dataclass(frozen=True, slots=True)
class CheckResult:
    """Single doctor check result."""

    name: str
    status: CheckStatus
    detail: str


@dataclass(frozen=True, slots=True)
class DoctorResult:
    """Aggregated doctor response."""

    overall: OverallStatus
    checks: list[CheckResult]


def run_all_checks(
    *,
    app_name: str,
    postgres_dsn: str,
    redis_url: str,
) -> DoctorResult:
    """Run all lightweight service checks."""

    checks: list[CheckResult] = []

    config_ok = bool(app_name and postgres_dsn and redis_url)
    checks.append(
        CheckResult(
            name="config",
            status="ok" if config_ok else "down",
            detail="Core settings are loaded" if config_ok else "Missing required settings",
        )
    )

    postgres_ok = postgres_dsn.startswith("postgresql")
    checks.append(
        CheckResult(
            name="postgres_dsn",
            status="ok" if postgres_ok else "down",
            detail=postgres_dsn,
        )
    )

    redis_ok = redis_url.startswith("redis://")
    checks.append(
        CheckResult(
            name="redis",
            status="ok" if redis_ok else "down",
            detail=redis_url,
        )
    )

    failed = sum(1 for item in checks if item.status != "ok")

    if failed == 0:
        overall: OverallStatus = "ok"
    elif failed == len(checks):
        overall = "down"
    else:
        overall = "degraded"

    return DoctorResult(overall=overall, checks=checks)

```

## `apps/api/backend/calculator_engine/shared/request_context.py`

- packet_role: `PRIMARY`
- sha256: `b7c0fcd8397566d9b42b2915329b2086e6b7b8b6c0aca272b637908478f4d915`

```python
from __future__ import annotations

from contextvars import ContextVar
from dataclasses import dataclass

REQUEST_ID_VAR: ContextVar[str] = ContextVar("request_id", default="-")

EUROPEAN_COUNTRY_CODES = {
    "AL", "AD", "AT", "BE", "BA", "BG", "HR", "CY", "CZ", "DK", "EE", "FI",
    "FR", "DE", "GR", "HU", "IS", "IE", "IT", "LV", "LI", "LT", "LU", "MT",
    "MD", "MC", "ME", "NL", "MK", "NO", "PL", "PT", "RO", "SM", "RS", "SK",
    "SI", "ES", "SE", "CH", "UA", "GB", "VA",
}

COUNTRY_TO_LOCALE = {
    "UA": "uk",
    "PL": "pl",
    "DE": "de",
    "FR": "fr",
    "ES": "es",
    "IT": "it",
    "GB": "en",
    "US": "en",
}


@dataclass(frozen=True, slots=True)
class ResolvedRequestContext:
    locale: str
    currency: str
    country_code: str | None
    source_locale: str
    source_currency: str


def normalize_locale(value: str | None) -> str | None:
    if not value:
        return None
    value = value.strip().lower()
    if not value:
        return None

    primary = value.split(",")[0].split(";")[0].strip()
    if not primary:
        return None

    return primary.split("-")[0]


def resolve_currency_by_country(country_code: str | None) -> str:
    if not country_code:
        return "USD"
    return "EUR" if country_code.upper() in EUROPEAN_COUNTRY_CODES else "USD"


def resolve_locale_by_country(country_code: str | None) -> str:
    if not country_code:
        return "en"
    return COUNTRY_TO_LOCALE.get(country_code.upper(), "en")


def resolve_request_context(
    *,
    explicit_locale: str | None = None,
    explicit_currency: str | None = None,
    accept_language: str | None = None,
    country_code: str | None = None,
) -> ResolvedRequestContext:
    locale = normalize_locale(explicit_locale)
    currency = explicit_currency.upper() if explicit_currency else None
    country_code = country_code.upper() if country_code else None

    if locale:
        source_locale = "explicit"
    else:
        locale = normalize_locale(accept_language)
        if locale:
            source_locale = "accept-language"
        else:
            locale = resolve_locale_by_country(country_code)
            source_locale = "geoip-default"

    if currency:
        source_currency = "explicit"
    else:
        currency = resolve_currency_by_country(country_code)
        source_currency = "geoip-default"

    return ResolvedRequestContext(
        locale=locale or "en",
        currency=currency or "USD",
        country_code=country_code,
        source_locale=source_locale,
        source_currency=source_currency,
    )


__all__ = [
    "REQUEST_ID_VAR",
    "ResolvedRequestContext",
    "normalize_locale",
    "resolve_currency_by_country",
    "resolve_locale_by_country",
    "resolve_request_context",
]

```

## `docs/architecture/03-logging.md`

- packet_role: `PRIMARY`
- sha256: `9d9df091da5e652f3b35c6801375eff6d5873b7bfb7f954f561bc9943b4f93ca`

```markdown
# 03. Логування в Calculator Engine

> **Мета**: описати, як у проєкті організовано логування, як додається `request_id`, які є форматери (людяний та CSV), де зберігаються журнали, як їх читати, та як це все тестується через `pytest`/`caplog`.

## 1) Огляд стека логування

У проєкті використовується стандартний модуль Python `logging` з централізованою ініціалізацією у файлі:

* `src/calculator_engine/infra/logging/setup.py` — єдине місце, де ми конфігуруємо root-логер, хендлери, форматери та фільтри (див. функцію `setup_logging`).
* `src/calculator_engine/infra/logging/request_id.py` — оголошено `REQUEST_ID_VAR` (контекстна змінна), яка зберігає `request_id` для поточного запиту/контексту.
* `src/calculator_engine/app/middleware.py` — ASGI-middleware, яке читає/генерує `X-Request-ID` та прокидує його в `REQUEST_ID_VAR`, а також додає заголовок у відповідь.

### Компоненти

* **Root-логер** — єдине джерело правди для конфігурації рівня логування та хендлерів. Рівень: `DEBUG` (при `debug=True`) або `INFO`.
* **RequestIdFilter** — додає поле `request_id` до кожного запису `LogRecord` на базі `REQUEST_ID_VAR`. Це дає можливість:

  * бачити `request_id` у консолі та CSV;
  * перевіряти його наявність у тестах через `caplog`.
* **PlainFormatter** — компактний «людяний» формат для консолі:

  ```
  [  INFO] price req-123: message
  ```
* **CsvFormatter** — машинозчитуваний формат `;`-роздільником:

  ```
  YYYY-MM-DD HH:MM:SS;LEVEL;LOGGER;REQUEST_ID;MESSAGE
  ```

## 2) Де ініціалізується логування

### 2.1. Точка входу застосунку

* `src/calculator_engine/app/main.py`

  * Викликає `setup_logging(debug=...)` на старті застосунку, **до** підняття ASGI-роутерів.
  * Підключає `setup_middleware(app)` з `src/calculator_engine/app/middleware.py`.

### 2.2. Чому один «setup» для всього проєкту

* Уникаємо локальних конфігурацій логерів «по місцях» — це спрощує підтримку та роботу `caplog` у тестах.
* Всі дочірні логери (наприклад, `logging.getLogger("price")`) успадковують рівень та хендлери від root.

## 3) `request_id` та кореляція подій

### 3.1. Як це працює

* У middleware перевіряємо заголовок `X-Request-ID`. Якщо його немає — генеруємо новий UUID4.
* Значення записується у `REQUEST_ID_VAR` (контекстна змінна), а також додається в заголовок відповіді.
* `RequestIdFilter` зчитує `REQUEST_ID_VAR` й інжектить поле `record.request_id` для кожного лог-запису.

### 3.2. Навіщо це

* `request_id` дозволяє зв’язати всі логи одного HTTP-запиту та спростити аналіз ланцюжків подій.
* Можна прокидати `request_id` далі у звернення до БД, черг, зовнішніх сервісів (майбутній етап).

### 3.3. Мінімальний приклад

```python
import logging
from calculator_engine.django_infra.logging.setup import setup_logging
from calculator_engine.django_infra.logging.request_id import REQUEST_ID_VAR

setup_logging(debug=True, enable_csv=False)

# імітуємо, ніби ми в контексті одного запиту
REQUEST_ID_VAR.set("req-42")

logger = logging.getLogger("price")
logger.info("price calculated", extra={"context": {"job_id": 123}})
```

Консольний вивід відповідатиме шаблону `PlainFormatter`:

```
[  INFO] price req-42: price calculated
```

## 4) Де лежать журнали і як їх читати

Шляхи централізовано оголошені у `app/settings/paths.py`:

* **Загальний каталог логів**: `logs/`
* **Логи автентифікації**: `logs/autentification/` *(написання узгоджене)*
* **Логи бази даних**: `logs/data_base/`

За замовчуванням `setup_logging(enable_csv=True)` створює файл:

* `logs/app.csv` — агрегований CSV-журнал для всього застосунку.

Приклад рядка у `app.csv`:

```
2025-10-09 12:34:56;INFO;price;req-42;price calculated
```

### Читання логів

* Останні 50 рядків: `make logs-tail`
* Пошук за `request_id`:

  ```bash
  grep 'req-42' logs/app.csv
  ```
* Імпорт у табличний інструмент (LibreOffice / Excel): роздільник `;`.

## 5) Використання в тестах (pytest + caplog)

* Тести ініціалізують логування через `setup_logging(debug=True, enable_csv=False)`,
  щоб:

  * мати консольний хендлер і бачити записи в `caplog`;
  * не створювати зайвих файлів під час юніт-тестів.

### Приклади асерцій

* Перевірити, що повідомлення з’явилось у логах:

  ```python
  def test_logging_writes_without_errors(caplog):
      setup_logging(debug=True)
      logger = logging.getLogger("price")
      with caplog.at_level(logging.INFO):
          logger.info("test-log", extra={"context": {"k": "v"}})
      assert any("test-log" in rec.message for rec in caplog.records)
  ```

* Перевірити наявність `request_id` у записі:

  ```python
  from calculator_engine.django_infra.logging.request_id import REQUEST_ID_VAR

  def test_request_id_appears_in_log_records(caplog):
      setup_logging(debug=True, enable_csv=False)
      rid = "req-123"
      token = REQUEST_ID_VAR.set(rid)
      try:
          logger = logging.getLogger("price")
          with caplog.at_level(logging.INFO):
              logger.info("log-with-request-id")
          assert any(getattr(rec, "request_id", None) == rid for rec in caplog.records)
      finally:
          REQUEST_ID_VAR.reset(token)
  ```

## 6) Як підняти сервіс та подивитись логи

* Запуск у dev-режимі (блокує термінал, авто‑reload):

  ```bash
  make run
  ```
* Перевірка доступності:

  ```bash
  make health   # GET /health
  ```
* Запуск у фоні:

  ```bash
  make run-bg
  make ps       # показати PID
  make stop     # зупинити
  make logs-tail
  ```

## 7) Розширення (roadmap)

* **Прив’язка до структурованого логування**:

  * опційний JSON-форматер для інтеграції з ELK/OpenSearch/GCP Logging.
* **Збагачення контексту**:

  * користувач / роль / IP / user-agent / версія клієнта;
  * кореляція з транзакціями БД, чергами, HTTP-клієнтами (`httpx` middleware).
* **Ротація логів**:

  * додати `TimedRotatingFileHandler` для `app.csv` (щоб не ріс нескінченно).
* **Захист чутливих даних**:

  * фільтрація PII/секретів через кастомні фільтри.

## 8) Короткий чекліст для внесення змін

1. Додаєте новий модуль — **не створюйте власні root-конфігурації**. Беріть `logging.getLogger("<namespace>")`.
2. Логування у функціях: додавайте мінімум корисного контексту через `extra={"context": {...}}`.
3. Якщо потрібен `request_id` поза HTTP-мідлварою — встановіть його вручну через `REQUEST_ID_VAR.set(...)` у відповідному контексті (фонова задача тощо).
4. Для інтеграційних змін — оновіть цей документ (розділ 7) і, за потреби, `docs/ops/01-logging.md`.

---

**Де шукати код**

* Ініціалізація: `src/calculator_engine/infra/logging/setup.py`
* Request ID var: `src/calculator_engine/infra/logging/request_id.py`
* Middleware: `src/calculator_engine/app/middleware.py`
* Шляхи логів: `app/settings/paths.py`
* Makefile команди: `Makefile` (`logs-tail`, `run[-bg]`, `stop`, `ps`)

**Питання/пропозиції** — додавайте issues у репозиторії або доповнюйте цей файл PR-ом.


```

## `support/tests/unit/test_doctor.py`

- packet_role: `PRIMARY`
- sha256: `b8ded0bc0e2bd75cc84108f4a78c88f498d3a77f7367a9f81793ba77639e5a44`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app


def test_doctor_endpoint() -> None:
    client = TestClient(app)
    r = client.get("/meta/doctor")
    assert r.status_code == 200
    payload = r.json()
    assert payload["overall"] in ("ok", "degraded", "down")
    assert isinstance(payload["checks"], list)
    assert any(c["name"] == "config" for c in payload["checks"])

```

## `support/tests/unit/test_health_endpoint.py`

- packet_role: `PRIMARY`
- sha256: `3cc0dad257b60f93b197ceddc66a2fa74a517eed9dfedc87cf817e930161a312`

```python
"""Unit test for the /health endpoint.

Scope:
    - Ensure the endpoint responds with HTTP 200.
    - Validate the minimal stable payload shape and values.

Notes:
    fastapi.testclient.TestClient (Starlette) потребує пакету `httpx`.
"""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app  # ASGI app


def test_health_returns_ok_status() -> None:
    """GET /health returns 200 and fixed 'ok' status with docs link."""
    client = TestClient(app)
    res = client.get("/health")

    assert res.status_code == 200
    payload = res.json()

    # Minimal contract we promise to external systems
    assert payload["status"] == "ok"
    assert payload["service"] == "Calculator Engine"
    assert "version" in payload and isinstance(payload["version"], str)
    assert payload["docs"] == "/docs"

```

## `support/tests/unit/test_logging_basic.py`

- packet_role: `PRIMARY`
- sha256: `817228b7a6810d7ec76f85196b2a2a59184981799d16484494a060438ebcbb5f`

```python
# support/tests/unit/test_logging_basic.py
import logging

from calculator_engine.adapters.logging.setup import setup_logging


def test_logging_writes_without_errors(caplog):
    setup_logging(debug=True)
    logger = logging.getLogger("price")
    with caplog.at_level(logging.INFO):
        logger.info("test-log", extra={"context": {"k": "v"}})
    assert any("test-log" in rec.message for rec in caplog.records)

```

## `support/tests/unit/test_logging_request_id.py`

- packet_role: `PRIMARY`
- sha256: `edf0a3533ccf44c5f5b1e7a4ab59098a6be97426f9882bdb8062606b6bcf0315`

```python
from __future__ import annotations

import logging

from calculator_engine.adapters.logging.setup import setup_logging
from calculator_engine.shared.request_context import REQUEST_ID_VAR


def test_request_id_appears_in_log_records(caplog) -> None:
    setup_logging(debug=True, enable_csv=False)  # ініт логування один раз

    rid = "req-123"
    token = REQUEST_ID_VAR.set(rid)
    try:
        logger = logging.getLogger("price")
        with caplog.at_level(logging.INFO):
            logger.info("log-with-request-id", extra={"context": {"k": "v"}})
        # Переконуємось, що хоча б один запис має request_id у рекорді
        assert any(getattr(rec, "request_id", None) == rid for rec in caplog.records)
    finally:
        REQUEST_ID_VAR.reset(token)

```

## `support/tests/unit/test_meta_router.py`

- packet_role: `PRIMARY`
- sha256: `a0680d35f2be29b4814e9a4210588cb622065ba47578770f1aec7d79c2cdc105`

```python
"""Unit tests for /meta router endpoints."""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app


def test_meta_ping() -> None:
    """GET /meta/ping returns a tiny, stable payload."""
    client = TestClient(app)
    r = client.get("/meta/ping")
    assert r.status_code == 200
    body = r.json()
    assert body == {"status": "ok", "pong": 1}


def test_meta_info() -> None:
    """GET /meta/info exposes service name, version, env and docs link."""
    client = TestClient(app)
    r = client.get("/meta/info")
    assert r.status_code == 200
    body = r.json()
    assert "service" in body and isinstance(body["service"], str)
    assert "version" in body and isinstance(body["version"], str)
    assert "env" in body and isinstance(body["env"], str)
    assert body["docs"] == "/docs"

```

## `support/tests/unit/test_request_context_api.py`

- packet_role: `PRIMARY`
- sha256: `94640bc8d45fe9b2b88f592150e472d429ae91ac95d1220118c969b48ad9fa97`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_preview_uses_explicit_locale() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/preview",
        params={"material_code": "tintoretto_neve_300", "locale": "en"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["context"]["locale"] == "en"
    assert payload["context"]["source_locale"] == "explicit"


def test_preview_uses_accept_language_fallback() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/preview",
        params={"material_code": "tintoretto_neve_300"},
        headers={"Accept-Language": "pl-PL,pl;q=0.9"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["context"]["locale"] == "pl"
    assert payload["context"]["source_locale"] == "accept-language"


def test_quote_uses_geo_defaults_for_europe() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params={
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
        headers={"CF-IPCountry": "DE"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["currency"] == "EUR"
    assert payload["context"]["locale"] == "de"
    assert payload["context"]["country_code"] == "DE"
    assert payload["context"]["source_currency"] == "geoip-default"


def test_quote_uses_geo_defaults_for_non_europe() -> None:
    response = client.get(
        "/catalog/templates/business_card_standard/quote-preview",
        params={
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
        headers={"CF-IPCountry": "BR"},
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["currency"] == "USD"
    assert payload["context"]["locale"] == "en"
    assert payload["context"]["country_code"] == "BR"
```

## `support/tests/unit/test_request_id_middleware.py`

- packet_role: `PRIMARY`
- sha256: `29362c27add149717b984b1d1bbc21f61b96fbe68228c6001ea96352adcf89e5`

```python
"""Unit tests for Request-ID middleware."""

from fastapi.testclient import TestClient

from calculator_engine.app.main import app


def test_request_id_is_generated() -> None:
    """Server generates X-Request-ID when client does not send one."""
    client = TestClient(app)
    r = client.get("/health")
    assert r.status_code == 200
    assert "X-Request-ID" in r.headers
    assert len(r.headers["X-Request-ID"]) > 0


def test_request_id_is_propagated() -> None:
    """Server propagates client-provided X-Request-ID."""
    client = TestClient(app)
    rid = "test-fixed-id-123"
    r = client.get("/meta/ping", headers={"X-Request-ID": rid})
    assert r.status_code == 200
    assert r.headers.get("X-Request-ID") == rid

```

## `support/tests/unit/test_sanity.py`

- packet_role: `PRIMARY`
- sha256: `6ac80b8e69a17968539aea8f44aedb6614508c409246222ab6578cd0c3ea681e`

```python
from calculator_engine.app.main import app
from settings.app_settings import settings
from settings.paths import APP_ROOT, PROJECT_ROOT, SRC_ROOT


def test_imports_and_paths():
    assert app is not None
    assert PROJECT_ROOT.exists()
    assert SRC_ROOT.exists()
    assert APP_ROOT.exists()
    assert settings.app_name == "Calculator Engine"

```

# Supporting dependencies

Included only to resolve current P07 runtime/context/health/observability semantics and cross-packet boundaries. They are not automatically primary P07 files.

## `apps/api/backend/calculator_engine/app/routers/brands.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/routers/configurator_drafts.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `7645b628de876b9b6966c46be632c47d124ad1febfcd04b22376d90ae1345c1e`

```python
from __future__ import annotations

from typing import Any, Literal

from fastapi import APIRouter, Body, Depends
from pydantic import BaseModel, Field
from decimal import Decimal

from dataclasses import asdict

from calculator_engine.app.api_errors import (
    ApiMeta,
    build_api_error_response,
    build_api_meta,
)
from calculator_engine.app.dependencies.context import get_request_context
from calculator_engine.app.services.configurator_drafts import (
    ConfiguratorDraftBrandError,
    ConfiguratorDraftNotFoundError,
    ConfiguratorDraftValidationError,
    create_configurator_draft,
    get_configurator_draft,
    update_configurator_draft,
)
from calculator_engine.shared.request_context import ResolvedRequestContext

from calculator_engine.app.services.configurator_context import (
    ConfiguratorContextNotFoundError,
    ConfiguratorContextValidationError,
    build_configurator_draft_context,
    build_configurator_draft_quote_preview,
)

from calculator_engine.app.schemas.reports import (
    ExternalQuoteReportSchema,
    HumanQuoteReportSchema,
)
from calculator_engine.app.services.configurator_submit import (
    ConfiguratorSubmitNotFoundError,
    ConfiguratorSubmitValidationError,
    submit_configurator_draft,
)

from calculator_engine.app.schemas.material_consumption import MaterialConsumptionEstimateSchema
from calculator_engine.app.services.material_consumption_projection import (
    MaterialConsumptionProjectionNotFoundError,
    MaterialConsumptionProjectionValidationError,
    build_draft_material_consumption_estimate,
)

router = APIRouter(
    prefix="/configurator/drafts",
    tags=["configurator"],
)

class ConfiguratorMaterialOptionSchema(BaseModel):
    code: str
    name: str
    category_code: str
    category_name: str
    form_factor: str
    density_gsm: int | None
    is_printable: bool


class ConfiguratorDraftContextData(BaseModel):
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
    material_options: list[ConfiguratorMaterialOptionSchema]
    missing_fields: list[str]
    can_select_material: bool
    can_quote: bool


class ConfiguratorDraftContextEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftContextData
    meta: ApiMeta


class ConfiguratorDraftQuoteRouteStepSchema(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class ConfiguratorDraftQuoteLineSchema(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: str
    total: str
    meta: dict[str, Any]


class ConfiguratorDraftQuotePreviewData(BaseModel):
    draft_id: str
    step: str
    locale: str
    currency: str
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route: list[ConfiguratorDraftQuoteRouteStepSchema]
    lines: list[ConfiguratorDraftQuoteLineSchema]
    subtotal: Decimal
    total: Decimal


class ConfiguratorDraftQuotePreviewEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftQuotePreviewData
    meta: ApiMeta

class ConfiguratorDraftSubmitRequest(BaseModel):
    source: str = "manual"
    customer_ref: str = ""


class ConfiguratorDraftSubmitContextSchema(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


class ConfiguratorDraftSubmitData(BaseModel):
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorDraftSubmitContextSchema
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class ConfiguratorDraftSubmitEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftSubmitData
    meta: ApiMeta    

class ConfiguratorDraftSubmitRequest(BaseModel):
    source: str = "manual"
    customer_ref: str = ""


class ConfiguratorDraftSubmitContextSchema(BaseModel):
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


class ConfiguratorDraftSubmitData(BaseModel):
    draft_id: str
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: ConfiguratorDraftSubmitContextSchema
    human_report: HumanQuoteReportSchema
    external_report: ExternalQuoteReportSchema


class ConfiguratorDraftSubmitEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftSubmitData
    meta: ApiMeta


class ConfiguratorClientSchema(BaseModel):
    channel: str = "web"
    device: str = "unknown"
    app_version: str | None = None
    platform: str | None = None


class ConfiguratorDraftCreateRequest(BaseModel):
    brand_code: str = ""
    locale: str | None = None
    currency: str | None = None
    client: ConfiguratorClientSchema = Field(default_factory=ConfiguratorClientSchema)
    state: dict[str, Any] = Field(default_factory=dict)


class ConfiguratorDraftPatchRequest(BaseModel):
    product_template_code: str | None = None
    material_code: str | None = None
    quantity: int | None = None
    selected_operation_codes: list[str] | None = None
    state: dict[str, Any] | None = None


class ConfiguratorDraftData(BaseModel):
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


class ConfiguratorDraftEnvelope(BaseModel):
    status: Literal["ok"]
    data: ConfiguratorDraftData
    meta: ApiMeta

class MaterialConsumptionEstimateEnvelope(BaseModel):
    status: Literal["ok"]
    data: MaterialConsumptionEstimateSchema
    meta: ApiMeta


def _to_envelope(result: Any) -> ConfiguratorDraftEnvelope:
    return ConfiguratorDraftEnvelope(
        status="ok",
        data=ConfiguratorDraftData(
            draft_id=result.draft_id,
            status=result.status,
            step=result.step,
            brand_code=result.brand_code,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            locale=result.locale,
            currency=result.currency,
            client=result.client,
            state=result.state,
            created_at=result.created_at,
            updated_at=result.updated_at,
        ),
        meta=build_api_meta(),
    )


@router.post("", response_model=ConfiguratorDraftEnvelope, summary="Create configurator draft")
def create_draft(
    payload: ConfiguratorDraftCreateRequest = Body(...),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    try:
        result = create_configurator_draft(
            brand_code=payload.brand_code,
            locale=payload.locale,
            currency=payload.currency,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
            client_meta=payload.client.model_dump(mode="python"),
            state=payload.state,
        )
    except ConfiguratorDraftBrandError as exc:
        return build_api_error_response(
            status_code=400,
            code="brand_not_found",
            message="Brand not found.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_payload",
            message="Draft payload is invalid.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)

@router.get(
    "/{draft_id}",
    response_model=ConfiguratorDraftEnvelope,
    summary="Get configurator draft",
)
def get_draft(draft_id: str):
    try:
        result = get_configurator_draft(draft_id=draft_id)
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_id",
            message="Draft id is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)


@router.get(
    "/{draft_id}/context",
    response_model=ConfiguratorDraftContextEnvelope,
    summary="Get configurator draft context",
)
def get_draft_context(draft_id: str):
    try:
        result = build_configurator_draft_context(draft_id=draft_id)
    except ConfiguratorContextValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_context",
            message="Draft context is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorContextNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftContextEnvelope(
        status="ok",
        data=ConfiguratorDraftContextData(
            draft_id=result.draft_id,
            step=result.step,
            brand_code=result.brand_code,
            locale=result.locale,
            currency=result.currency,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            available_operation_codes=result.available_operation_codes,
            default_route_codes=result.default_route_codes,
            material_options=[
                ConfiguratorMaterialOptionSchema(
                    code=item.code,
                    name=item.name,
                    category_code=item.category_code,
                    category_name=item.category_name,
                    form_factor=item.form_factor,
                    density_gsm=item.density_gsm,
                    is_printable=item.is_printable,
                )
                for item in result.material_options
            ],
            missing_fields=result.missing_fields,
            can_select_material=result.can_select_material,
            can_quote=result.can_quote,
        ),
        meta=build_api_meta(),
    )


@router.get(
    "/{draft_id}/quote-preview",
    response_model=ConfiguratorDraftQuotePreviewEnvelope,
    summary="Get configurator draft quote preview",
)
def get_draft_quote_preview(draft_id: str):
    try:
        result = build_configurator_draft_quote_preview(draft_id=draft_id)
    except ConfiguratorContextValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_quote",
            message="Draft is not ready for quote preview.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorContextNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftQuotePreviewEnvelope(
        status="ok",
        data=ConfiguratorDraftQuotePreviewData(
            draft_id=result.draft_id,
            step=result.step,
            locale=result.locale,
            currency=result.currency,
            product_template_code=result.product_template_code,
            material_code=result.material_code,
            quantity=result.quantity,
            selected_operation_codes=result.selected_operation_codes,
            route=[
                ConfiguratorDraftQuoteRouteStepSchema(
                    operation_code=item.operation_code,
                    operation_name=item.operation_name,
                    operation_group=item.operation_group,
                    handler_code=item.handler_code,
                    sequence_order=item.sequence_order,
                    source=item.source,
                )
                for item in result.route
            ],
            lines=[
                ConfiguratorDraftQuoteLineSchema(
                    code=item.code,
                    name=item.name,
                    category=item.category,
                    quantity=item.quantity,
                    unit=item.unit,
                    unit_price=item.unit_price,
                    total=item.total,
                    meta=item.meta,
                )
                for item in result.lines
            ],
            subtotal=result.subtotal,
            total=result.total,
        ),
        meta=build_api_meta(),
    )

@router.get(
    "/{draft_id}/material-consumption-estimate",
    response_model=MaterialConsumptionEstimateEnvelope,
    summary="Get configurator draft material consumption estimate",
)
def get_draft_material_consumption_estimate(draft_id: str):
    try:
        result = build_draft_material_consumption_estimate(draft_id=draft_id)
    except MaterialConsumptionProjectionValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_material_consumption_estimate",
            message="Draft is not ready for material consumption estimate.",
            detail=str(exc),
            retryable=False,
        )
    except MaterialConsumptionProjectionNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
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

@router.post(
    "/{draft_id}/submit",
    response_model=ConfiguratorDraftSubmitEnvelope,
    summary="Submit configurator draft",
)
def submit_draft(
    draft_id: str,
    payload: ConfiguratorDraftSubmitRequest = Body(default_factory=ConfiguratorDraftSubmitRequest),
    context: ResolvedRequestContext = Depends(get_request_context),
):
    try:
        result = submit_configurator_draft(
            draft_id=draft_id,
            source=payload.source,
            customer_ref=payload.customer_ref,
            request_context_locale=context.locale,
            request_context_currency=context.currency,
        )
    except ConfiguratorSubmitValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="draft_not_ready_for_submit",
            message="Draft is not ready for submit.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorSubmitNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return ConfiguratorDraftSubmitEnvelope(
        status="ok",
        data=ConfiguratorDraftSubmitData(
            draft_id=result.draft_id,
            job_public_id=result.job_public_id,
            status=result.status,
            source=result.source,
            reused=result.reused,
            locale=result.locale,
            currency=result.currency,
            subtotal=result.subtotal,
            total=result.total,
            context=ConfiguratorDraftSubmitContextSchema(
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

@router.patch(
    "/{draft_id}",
    response_model=ConfiguratorDraftEnvelope,
    summary="Update configurator draft",
)
def patch_draft(
    draft_id: str,
    payload: ConfiguratorDraftPatchRequest = Body(...),
):
    try:
        result = update_configurator_draft(
            draft_id=draft_id,
            product_template_code=payload.product_template_code,
            material_code=payload.material_code,
            quantity=payload.quantity,
            selected_operation_codes=payload.selected_operation_codes,
            state=payload.state,
        )
    except ConfiguratorDraftValidationError as exc:
        return build_api_error_response(
            status_code=400,
            code="invalid_draft_payload",
            message="Draft payload is invalid.",
            detail=str(exc),
            retryable=False,
        )
    except ConfiguratorDraftNotFoundError as exc:
        return build_api_error_response(
            status_code=404,
            code="draft_not_found",
            message="Draft not found.",
            detail=str(exc),
            retryable=False,
        )

    return _to_envelope(result)

def _material_consumption_estimate_to_dict(result) -> dict:
    payload = asdict(result)
    payload["waste_percent"] = str(result.waste_percent)
    return payload

```

## `apps/api/backend/calculator_engine/app/routers/intake.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/routers/quote_preview.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/schemas/reports.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `f371b46b42672bde84297072dc428d9efc96177bd1df95041e5aa7eb23ffc664`

```python
from __future__ import annotations

from decimal import Decimal

from pydantic import BaseModel


class QuoteRouteStepSchema(BaseModel):
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str


class QuoteLineSchema(BaseModel):
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal | str
    total: Decimal | str
    meta: dict


class HumanQuoteReportSchema(BaseModel):
    report_type: str
    schema_version: str
    calculation_id: str | None
    source: str
    brand_code: str
    customer_ref: str
    external_order_id: str | None
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    locale: str
    currency: str
    route: list[QuoteRouteStepSchema]
    lines: list[QuoteLineSchema]
    subtotal: Decimal | str
    total: Decimal | str


class ExternalQuoteReportSchema(BaseModel):
    report_type: str
    schema_version: str
    status: str
    calculation_id: str | None
    source: str
    brand_code: str
    external_order_id: str | None
    external_customer_id: str | None
    product_template_code: str
    material_code: str
    quantity: int
    selected_operation_codes: list[str]
    route_codes: list[str]
    lines: list[QuoteLineSchema]
    subtotal: Decimal | str
    total: Decimal | str
    currency: str
```

## `apps/api/backend/calculator_engine/app/services/configurator_context.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/intake_application.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2fa98208e31105e8b3deb8bcd948a906ac04063c1914a18addc814832f609a18`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal
from typing import Any

from calculator_engine.app.intake_normalization import (
    IntakeNormalizationError,
    normalize_quote_intake_payload,
)
from calculator_engine.app.services.intake_request_mapper import (
    IntakeRequestMappingError,
    map_external_quote_intake_request,
)


@dataclass(frozen=True, slots=True)
class IntakeResolvedContext:
    locale: str
    currency: str
    source_locale: str
    source_currency: str
    brand_code: str


@dataclass(frozen=True, slots=True)
class IntakeQuoteSuccess:
    job_public_id: str
    status: str
    source: str
    reused: bool
    locale: str
    currency: str
    subtotal: Decimal
    total: Decimal
    context: IntakeResolvedContext
    human_report: dict
    external_report: dict


class IntakeApplicationError(ValueError):
    """Base application-layer error for intake flow."""


class IntakeApplicationNormalizationError(IntakeApplicationError):
    """Raised when raw payload cannot be normalized."""


class IntakeApplicationBrandError(IntakeApplicationError):
    """Raised when brand resolution fails."""


class IntakeApplicationProcessingError(IntakeApplicationError):
    """Raised when calculation processing fails."""


class IntakeApplicationIdempotencyConflictError(IntakeApplicationError):
    """Raised when idempotency key conflicts with existing payload."""


def process_quote_intake(
    *,
    raw_payload: dict[str, Any],
    request_context_locale: str,
    request_context_currency: str,
) -> IntakeQuoteSuccess:
    """Run full intake flow and return HTTP-agnostic result."""
    from catalog.services import (
        CalculationIdempotencyConflictError,
        CalculationProcessingError,
        CalculationRequest,
        process_calculation_request,
        resolve_brand_runtime_defaults,
    )

    try:
        mapped_request = map_external_quote_intake_request(raw_payload)
    except IntakeRequestMappingError as exc:
        raise IntakeApplicationNormalizationError(str(exc)) from exc

    try:
        normalized_payload = normalize_quote_intake_payload(
            mapped_request.processing_payload
        )
    except IntakeNormalizationError as exc:
        raise IntakeApplicationNormalizationError(str(exc)) from exc

    if normalized_payload["brand_code"]:
        try:
            resolved = resolve_brand_runtime_defaults(
                brand_code=normalized_payload["brand_code"],
                explicit_locale=normalized_payload["locale"],
                explicit_currency=normalized_payload["currency"],
                fallback_locale=request_context_locale,
                fallback_currency=request_context_currency,
            )
            effective_locale = resolved.locale
            effective_currency = resolved.currency
            resolved_brand_code = resolved.brand_code
            source_locale = resolved.source_locale
            source_currency = resolved.source_currency
        except ValueError as exc:
            raise IntakeApplicationBrandError(str(exc)) from exc
    else:
        effective_locale = normalized_payload["locale"] or request_context_locale
        effective_currency = (
            normalized_payload["currency"] or request_context_currency
        ).upper()
        resolved_brand_code = ""
        source_locale = (
            "explicit" if normalized_payload["locale"] else "request-context"
        )
        source_currency = (
            "explicit" if normalized_payload["currency"] else "request-context"
        )

    audit_payload = {
        "raw_payload": raw_payload,
        "mapped_payload": mapped_request.processing_payload,
        "request_shape": mapped_request.request_shape,
        "schema_version": mapped_request.schema_version,
        "client": mapped_request.client_meta,
        "normalized_payload": normalized_payload,
        "resolved_context": {
            "locale": effective_locale,
            "currency": effective_currency,
            "source_locale": source_locale,
            "source_currency": source_currency,
            "brand_code": resolved_brand_code,
        },
    }

    request = CalculationRequest(
        source=normalized_payload["source"],
        brand_code=normalized_payload["brand_code"],
        customer_ref=normalized_payload["customer_ref"],
        external_order_id=normalized_payload["external_order_id"],
        external_customer_id=normalized_payload["external_customer_id"],
        idempotency_key=normalized_payload["idempotency_key"],
        product_template_code=normalized_payload["product_template_code"],
        material_code=normalized_payload["material_code"],
        quantity=normalized_payload["quantity"],
        selected_operation_codes=tuple(normalized_payload["selected_operation_codes"]),
        locale=effective_locale,
        currency=effective_currency,
        input_payload_json=audit_payload,
    )

    try:
        job, result, reused = process_calculation_request(request)
    except CalculationIdempotencyConflictError as exc:
        raise IntakeApplicationIdempotencyConflictError(str(exc)) from exc
    except CalculationProcessingError as exc:
        raise IntakeApplicationProcessingError(str(exc)) from exc

    return IntakeQuoteSuccess(
        job_public_id=str(job.public_id),
        status=job.status,
        source=request.source,
        reused=reused,
        locale=result.locale,
        currency=result.currency,
        subtotal=result.subtotal,
        total=result.total,
        context=IntakeResolvedContext(
            locale=effective_locale,
            currency=effective_currency,
            source_locale=source_locale,
            source_currency=source_currency,
            brand_code=resolved_brand_code,
        ),
        human_report=result.human_report_json,
        external_report=result.external_report_json,
    )
```

## `apps/api/backend/calculator_engine/app/services/intake_request_mapper.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `d55b4d5e98544ff20d63a10d50b542ab4af24307faa6904bff6d68077e9df51a`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from pydantic import ValidationError

from calculator_engine.app.schemas.intake_v1 import ExternalQuoteIntakeRequestV1


class IntakeRequestMappingError(ValueError):
    """Raised when external intake request cannot be mapped."""


@dataclass(frozen=True, slots=True)
class IntakeRequestMappingResult:
    processing_payload: dict[str, Any]
    schema_version: str
    request_shape: str
    client_meta: dict[str, Any]


def _extract_validation_message(exc: ValidationError) -> str:
    errors = exc.errors()
    if not errors:
        return "Invalid external intake request."

    first = errors[0]
    loc = ".".join(str(part) for part in first.get("loc", []))
    msg = first.get("msg", "Invalid value.")
    if loc:
        return f"Invalid external intake request field '{loc}': {msg}"
    return f"Invalid external intake request: {msg}"


def map_external_quote_intake_request(
    raw_payload: dict[str, Any],
) -> IntakeRequestMappingResult:
    """Map external intake payload into internal flat payload.

    Supports:
        - legacy flat payload
        - versioned envelope with schema_version='v1'
    """
    if not isinstance(raw_payload, dict):
        raise IntakeRequestMappingError("Intake payload must be a JSON object.")

    schema_version = raw_payload.get("schema_version")
    if schema_version is None:
        return IntakeRequestMappingResult(
            processing_payload=dict(raw_payload),
            schema_version="legacy-flat",
            request_shape="flat",
            client_meta={},
        )

    if schema_version != "v1":
        raise IntakeRequestMappingError(
            f"Unsupported intake schema_version: {schema_version}"
        )

    try:
        parsed = ExternalQuoteIntakeRequestV1.model_validate(raw_payload)
    except ValidationError as exc:
        raise IntakeRequestMappingError(_extract_validation_message(exc)) from exc

    processing_payload = parsed.data.model_dump(mode="python")
    existing_input_payload = processing_payload.get("input_payload_json") or {}

    processing_payload["input_payload_json"] = {
        **existing_input_payload,
        "_external_schema_version": parsed.schema_version,
        "_client": parsed.client.model_dump(mode="python"),
    }

    return IntakeRequestMappingResult(
        processing_payload=processing_payload,
        schema_version=parsed.schema_version,
        request_shape="external-envelope",
        client_meta=parsed.client.model_dump(mode="python"),
    )
```

## `support/tests/unit/test_catalog_sync_api.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `support/tests/unit/test_configurator_drafts_api.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `54dd79dde3150544c3f5dfdeae8be4979c6a6f418d8ae84a76d074529ca9f2df`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_create_configurator_draft_uses_brand_defaults() -> None:
    response = client.post(
        "/configurator/drafts",
        json={
            "brand_code": "printmaster_pl",
            "client": {
                "channel": "mobile",
                "device": "mobile",
            },
            "locale": None,
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["brand_code"] == "printmaster_pl"
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["step"] == "template"
    assert data["client"]["device"] == "mobile"


def test_get_configurator_draft() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    ).json()

    draft_id = created["data"]["draft_id"]

    response = client.get(f"/configurator/drafts/{draft_id}")
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["data"]["draft_id"] == draft_id
    assert payload["data"]["step"] == "template"


def test_patch_configurator_draft_updates_fields() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    ).json()

    draft_id = created["data"]["draft_id"]

    response = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil", "foil"],
        },
    )
    assert response.status_code == 200

    payload = response.json()
    data = payload["data"]
    assert data["product_template_code"] == "business_card_standard"
    assert data["material_code"] == "tintoretto_neve_300"
    assert data["quantity"] == 100
    assert data["selected_operation_codes"] == ["foil"]
    assert data["status"] == "quote_ready"
    assert data["step"] == "quote"


def test_create_configurator_draft_rejects_unknown_brand() -> None:
    response = client.post(
        "/configurator/drafts",
        json={"brand_code": "missing_brand"},
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["error"]["code"] == "brand_not_found"


def test_patch_configurator_draft_rejects_invalid_quantity() -> None:
    created = client.post(
        "/configurator/drafts",
        json={"brand_code": "printmaster_pl"},
    ).json()

    draft_id = created["data"]["draft_id"]

    response = client.patch(
        f"/configurator/drafts/{draft_id}",
        json={"quantity": 0},
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["error"]["code"] == "invalid_draft_payload"
```

## `support/tests/unit/test_intake_quote_api.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `748e08add516aacec55d3ad1ca7d67e20d3341fc0bcf7e2d1c05d3fa1793fdda`

```python
from __future__ import annotations

from uuid import uuid4

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_external_intake_quote_uses_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-1001",
            "external_customer_id": "SITE-CUSTOMER-501",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["status"] == "completed"
    assert data["source"] == "external"
    assert data["reused"] is False
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["total"] == "1100.00"

    assert data["context"]["locale"] == "pl"
    assert data["context"]["currency"] == "EUR"
    assert data["context"]["source_locale"] == "brand-default"
    assert data["context"]["source_currency"] == "brand-default"
    assert data["context"]["brand_code"] == "printmaster_pl"

    assert data["human_report"]["report_type"] == "human_quote"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["report_type"] == "external_quote"
    assert data["external_report"]["schema_version"] == "v1"
    assert data["external_report"]["status"] == "ok"
    assert data["external_report"]["external_order_id"] == "SITE-ORDER-1001"


def test_external_intake_quote_explicit_values_override_brand_defaults() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "locale": "en",
            "currency": "USD",
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["locale"] == "en"
    assert data["currency"] == "USD"
    assert data["reused"] is False
    assert data["context"]["source_locale"] == "explicit"
    assert data["context"]["source_currency"] == "explicit"


def test_external_intake_quote_reuses_existing_job_by_idempotency_key() -> None:
    idem_key = f"idem-order-{uuid4()}"

    request_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "external_order_id": "SITE-ORDER-IDEMP-1",
        "external_customer_id": "SITE-CUSTOMER-IDEMP-1",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
        "selected_operation_codes": ["foil"],
    }

    first = client.post("/intake/orders/quote", json=request_payload)
    assert first.status_code == 200
    first_payload = first.json()
    assert first_payload["status"] == "ok"
    assert first_payload["meta"]["schema_version"] == "v1"
    assert first_payload["data"]["reused"] is False

    second = client.post("/intake/orders/quote", json=request_payload)
    assert second.status_code == 200
    second_payload = second.json()
    assert second_payload["status"] == "ok"
    assert second_payload["meta"]["schema_version"] == "v1"

    assert second_payload["data"]["reused"] is True
    assert second_payload["data"]["job_public_id"] == first_payload["data"]["job_public_id"]
    assert second_payload["data"]["total"] == first_payload["data"]["total"]


def test_external_intake_quote_rejects_idempotency_conflict() -> None:
    idem_key = f"idem-conflict-{uuid4()}"

    first_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 100,
    }
    second_payload = {
        "source": "external",
        "brand_code": "printmaster_pl",
        "idempotency_key": idem_key,
        "product_template_code": "business_card_standard",
        "material_code": "tintoretto_neve_300",
        "quantity": 200,
    }

    first = client.post("/intake/orders/quote", json=first_payload)
    assert first.status_code == 200

    second = client.post("/intake/orders/quote", json=second_payload)
    assert second.status_code == 409

    payload = second.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "idempotency_conflict"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_unknown_brand() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "missing_brand",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "brand_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_bad_material() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "missing_material",
            "quantity": 100,
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "material_not_found"
    assert payload["error"]["retryable"] is False


def test_external_intake_quote_rejects_invalid_quantity_format() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": "abc",
        },
    )
    assert response.status_code == 422
    
def test_external_intake_quote_accepts_schema_v1_mobile_envelope() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "schema_version": "v1",
            "client": {
                "channel": "web",
                "device": "mobile",
                "platform": "ios",
                "app_version": "1.0.0",
            },
            "data": {
                "source": "external",
                "brand_code": "printmaster_pl",
                "external_order_id": "SITE-ORDER-MOBILE-1",
                "external_customer_id": "SITE-CUSTOMER-MOBILE-1",
                "product_template_code": "business_card_standard",
                "material_code": "tintoretto_neve_300",
                "quantity": 100,
                "selected_operation_codes": ["foil"],
                "locale": "pl",
            },
        },
    )
    assert response.status_code == 200

    payload = response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["status"] == "completed"
    assert data["source"] == "external"
    assert data["locale"] == "pl"
    assert data["currency"] == "EUR"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["schema_version"] == "v1"


def test_external_intake_quote_rejects_unknown_schema_version() -> None:
    response = client.post(
        "/intake/orders/quote",
        json={
            "schema_version": "v2",
            "client": {
                "channel": "mobile",
                "device": "mobile",
            },
            "data": {
                "source": "external",
                "product_template_code": "business_card_standard",
                "material_code": "tintoretto_neve_300",
                "quantity": 100,
            },
        },
    )
    assert response.status_code == 400

    payload = response.json()
    assert payload["status"] == "error"
    assert payload["meta"]["schema_version"] == "v1"
    assert payload["error"]["code"] == "intake_normalization_error"
```

## `support/tests/unit/test_reports_api.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `ca81142534b14779c8a8e8568d5a28d0a7f0e2e846e14a2e3b8dd1d4ead1d5df`

```python
from __future__ import annotations

from fastapi.testclient import TestClient

from calculator_engine.app.main import app

client = TestClient(app)


def test_get_job_report_after_intake() -> None:
    create_response = client.post(
        "/intake/orders/quote",
        json={
            "source": "external",
            "brand_code": "printmaster_pl",
            "external_order_id": "SITE-ORDER-2001",
            "external_customer_id": "SITE-CUSTOMER-777",
            "product_template_code": "business_card_standard",
            "material_code": "tintoretto_neve_300",
            "quantity": 100,
            "selected_operation_codes": ["foil"],
            "locale": "pl",
        },
    )
    assert create_response.status_code == 200

    created_payload = create_response.json()
    assert created_payload["status"] == "ok"
    assert created_payload["meta"]["schema_version"] == "v1"

    job_public_id = created_payload["data"]["job_public_id"]

    report_response = client.get(f"/reports/jobs/{job_public_id}")
    assert report_response.status_code == 200

    payload = report_response.json()
    assert payload["status"] == "ok"
    assert payload["meta"]["schema_version"] == "v1"

    data = payload["data"]
    assert data["job"]["job_public_id"] == job_public_id
    assert data["job"]["status"] == "completed"
    assert data["job"]["source"] == "external"
    assert data["job"]["external_order_id"] == "SITE-ORDER-2001"
    assert data["job"]["currency"] == "EUR"
    assert data["job"]["total"] == "1100.00"

    assert data["human_report"]["currency"] == "EUR"
    assert data["external_report"]["currency"] == "EUR"
    assert data["human_report"]["report_type"] == "human_quote"
    assert data["external_report"]["report_type"] == "external_quote"
    assert data["human_report"]["schema_version"] == "v1"
    assert data["external_report"]["schema_version"] == "v1"


def test_get_job_report_returns_404_for_missing_job() -> None:
    response = client.get("/reports/jobs/00000000-0000-0000-0000-000000000000")
    assert response.status_code == 404
    payload = response.json()
    assert payload["status"] == "error"
    assert payload["error"]["code"] == "calculation_job_not_found"
    assert "CalculationJob not found" in payload["error"]["detail"]
```
