# Calculator Engine L0 — P10-D Semantic Packet v0.1

## Packet identity

- Parent: `P10 governance_coordination_and_legacy_state`
- Packet: `P10-D current_architecture_boundaries_lifecycle_and_result_contract_docs`
- Status: `PACKET_READY_FOR_SEMANTIC_REVIEW`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: **11**
- Test files: **0**
- Tests executed: `false`
- Application/Make/coordination commands executed: `false`
- Canonical mutation performed: `false`

## Aggregate evidence

```json
{
  "date_tokens": [
    "2025-10-09"
  ],
  "status_tokens": [
    "active",
    "approved",
    "archived",
    "configuration_in_progress",
    "draft",
    "quote_ready",
    "ready",
    "submitted"
  ],
  "code_symbols": [
    "DEBUG",
    "INFO",
    "LogRecord",
    "Makefile",
    "PlainFormatter",
    "REQUEST_ID_VAR",
    "REQUEST_ID_VAR.set(...)",
    "RequestIdFilter",
    "TimedRotatingFileHandler",
    "X-Request-ID",
    "app.csv",
    "app/settings/paths.py",
    "b2b",
    "b2c",
    "breakdown",
    "caplog",
    "docs/ops/01-logging.md",
    "httpx",
    "logging",
    "logs-tail",
    "logs/",
    "logs/app.csv",
    "logs/autentification/",
    "logs/data_base/",
    "partner",
    "pytest",
    "record.request_id",
    "request_id",
    "setup_logging",
    "setup_middleware(app)",
    "src/calculator_engine/app/main.py",
    "src/calculator_engine/app/middleware.py",
    "src/calculator_engine/infra/logging/request_id.py",
    "src/calculator_engine/infra/logging/setup.py",
    "stop"
  ],
  "path_tokens": [
    "API/UI",
    "ELK/OpenSearch/GCP",
    "Makefile/pytest",
    "app/main.py",
    "app/settings/paths.py",
    "b2c/b2b/partner",
    "brand/channel",
    "bridge/reference",
    "closed/inactive",
    "commercial/calculator-facing",
    "docs/ops/01-logging.md",
    "film/paper",
    "fixed/percent/per_unit",
    "layout/imposition",
    "logs/app.csv",
    "logs/autentification",
    "logs/data_base",
    "material/code/route",
    "payment/invoice",
    "ping/info",
    "preview/submit/report",
    "price/quote",
    "product/material",
    "product/material/catalog",
    "product/material/quantity",
    "product/service/material/operation",
    "projection/cache",
    "projection/cache/sandbox",
    "quote/configurator",
    "reporting/reference",
    "roll/sheet",
    "routing/security",
    "ruff/black",
    "settings/paths.py",
    "src/calculator_engine/app/main.py",
    "src/calculator_engine/app/middleware.py",
    "src/calculator_engine/infra/logging/request_id.py",
    "src/calculator_engine/infra/logging/setup.py",
    "submit/report",
    "subtotal/total"
  ],
  "term_groups": {
    "runtime": {
      "django": 4,
      "middleware": 9,
      "request_id": 29,
      "request-id": 5,
      "health": 3,
      "endpoint": 2,
      "meta": 2,
      "fastapi": 1,
      "router": 2
    },
    "pricing": {
      "price": 24,
      "breakdown": 10,
      "pricing": 13,
      "tier": 1
    },
    "configurator_lifecycle": {
      "draft": 36,
      "preview": 8,
      "submit": 12,
      "configuration_in_progress": 2,
      "quote_ready": 2,
      "submitted": 3,
      "archived": 2
    },
    "output_projection": {
      "output package": 8,
      "projection": 26,
      "report": 23,
      "accounting": 9,
      "prepress": 7,
      "draft": 36,
      "snapshot": 24
    },
    "ownership": {
      "library": 5,
      "crm": 8,
      "gateway": 7,
      "warehouse": 8,
      "accounting": 9,
      "prepress": 7,
      "canonical": 17,
      "ownership": 12,
      "authority": 3
    },
    "integration": {
      "http": 4,
      "gateway": 7,
      "routing": 2,
      "external": 12,
      "telegram": 1
    },
    "persistence": {
      "django": 4,
      "db": 2,
      "calculationjob": 1
    },
    "observability": {
      "logging": 28,
      "logger": 12,
      "request id": 1,
      "request_id": 29,
      "health": 3
    }
  }
}
```

## Semantic review questions

1. Which documents still describe the current runtime architecture proven by P01–P09, and which describe older intended/future architecture?
2. Does 03-logging.md match P07 evidence that setup_logging() is not wired at application startup and that request-id handling is duplicated?
3. Does calculation_output_package.md distinguish downstream-safe draft/projection artifacts from downstream canonical truth?
4. Does calculation_output_package.md acknowledge that package IDs/timestamps are regenerated and output packages are not immutable persisted artifacts?
5. Does calculation_output_package.md represent Accounting/Prepress outputs as drafts/suggestions rather than direct authoritative writes?
6. Does calculation_scenario_coverage.md align with the actual supported pricing/configurator/material/imposition/output scenarios found in P01–P06?
7. Does calculator_application_flow.md still match the normalize -> context -> CalculationRequest -> CalculationJob -> pricing -> projections/output flow proven in P02/P06?
8. Does configurator_submit_consistency.md reflect the runtime lifecycle draft -> configuration_in_progress -> quote_ready -> submitted and the model-choice mismatch from P03?
9. Does configurator_draft_lifecycle.md incorrectly present archived or other transitions as implemented when runtime behavior is narrower?
10. Does docs/modules/pricing.md describe the live Django MaterialPrice/OperationPrice pricing path or the legacy /price/quote placeholder path?
11. Do Calculator_Engine_Boundaries.md and Calculator_Result_Projections.md preserve Library/CRM/Gateway/Accounting/Warehouse/Prepress ownership boundaries?
12. Do boundary/result-projection docs explicitly keep Calculator outputs noncanonical where required?
13. Do docs claim Integration Gateway mediation even though P09 proves no Gateway adapter is present and direct Library HTTP/Telegram transport exists?
14. Do docs claim catalog/persistence authority that conflicts with P04/P08 projection boundaries?
15. Does check_list.md still represent an executable/current checklist or an older project-era planning document?
16. Does work_flow.md represent current operator/development flow or a historical intended workflow?
17. Which documents should be CURRENT_CANONICAL, CURRENT_USEFUL, HISTORICAL_CONTEXT, SUPERSEDED, CONTRADICTS or UNCERTAIN_NEEDS_RECONCILIATION?
18. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW for current architecture documentation after L0 reconciliation?

# Primary P10-D sources

## `docs/architecture/03-logging.md`

- sha256: `9d9df091da5e652f3b35c6801375eff6d5873b7bfb7f954f561bc9943b4f93ca`
- bytes: `9422`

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

## `docs/architecture/calculation_output_package.md`

- sha256: `454aa7492f1078f4c404afd253a81b7357482a9ed212473857ce2d63f16f7b60`
- bytes: `3472`

```markdown
# Calculation Output Package

## Purpose

Calculator Engine is the formalization point between raw calculation input and downstream-ready structured output.

The purpose of the Calculation Output Package is to group calculator-owned outputs into one explicit machine-readable package.

## What Calculator owns here

Calculator owns:

- calculation logic
- calculation snapshots
- price breakdown
- material consumption estimate
- quote draft / commercial offer draft
- calculation report projections
- order draft / order creation draft structures
- calculation output package

## What Calculator does not own

Calculator does not own:

- canonical product/material catalog
- canonical client registry
- canonical order registry
- accounting truth
- warehouse truth
- CRM workflow ownership
- prepress lifecycle ownership
- Gateway runtime routing

## Quote draft vs order draft

### Quote draft
Quote draft is the commercial/calculator-facing summary of the calculation result.

It answers:

- what was priced
- for what quantity
- with which material
- with which route
- for which subtotal/total

### Order draft
Order draft is not a canonical order registry record.

It is only an order creation draft / formalized downstream-ready draft structure.

It helps later systems understand:

- what should be created downstream
- which product/material/quantity was calculated
- which estimated total should be propagated
- which downstream references may later be attached

## Local catalog projections

Current local catalog data may be used as:

- projection
- cache
- fixture
- sandbox data
- development helper

It is not canonical truth.

Canonical product/service/material/operation definitions are expected to belong to ForPrint Library in the future.

## How future modules may consume the package

Future consumers may include:

- Operational Registry
- Accounting
- Prepress

The package is designed to help those future consumers read structured calculator outputs without transferring ownership away from Calculator.

## Saved calculation job access

Calculation Output Package may be built from a saved Calculator job snapshot.

This gives Calculator a stable report-facing output for downstream-safe structured access.

Current intended access pattern:

- saved calculation job
- output package builder
- report-facing output package endpoint

This still does not create direct runtime integration with Operational Registry, Accounting, or Prepress.

## Validation warnings and manual custom operations

Calculation Output Package may include validation warnings.

Warnings are used for calculator-level caution signals such as:

- manual review recommendation
- configured waste assumption notice
- non-standard finishing attention

Manual custom operation drafts are preserved as explicit downstream-safe draft structures.

They do not create production workflow ownership.
They only keep calculator-side structured intent.

## Contract stability

Calculation Output Package is intended to become a stable calculator-facing output contract.

The contract should remain explicit for:

- quote_draft
- order_draft
- price_breakdown
- material_consumption_estimate
- production_method_plan
- operation_sequence
- accounting_line_drafts
- prepress_requirement_drafts
- validation_warnings
- manual_custom_operation_drafts
- source_context

This contract is designed for future downstream consumption without giving Calculator ownership of downstream registries.
```

## `docs/architecture/calculation_scenario_coverage.md`

- sha256: `f25bdf9032325c54957ea9301c5b6f8509348c02fc8ae05c7e99ba72d86711fa`
- bytes: `1006`

```markdown
# Calculation Scenario Coverage

## Purpose

Calculator Engine uses local scenario coverage to harden calculation behavior before full Library-driven catalog import becomes the default calculation source.

## Current rule

Temporary local catalog inputs are allowed for:

- quote preview hardening
- submit/report consistency hardening
- route behavior validation
- optional operation pricing validation
- material consumption estimate validation

These inputs remain:

- non-canonical
- local calculation inputs
- scenario fixtures
- development support data

## Scenario matrix policy

Scenario coverage should validate:

- route shape
- total stability
- optional operation effect
- quantity scaling effect
- material consumption estimate consistency
- preview/submit/report parity

## Boundary

Scenario coverage belongs to Calculator Engine as logic-first hardening.

It does not make Calculator the canonical owner of:

- product catalog
- material catalog
- order truth
- CRM truth
- warehouse truth
```

## `docs/architecture/calculator_application_flow.md`

- sha256: `45211c755dfe7bb490e7cae7e9cdcc8e422c57fbd93c1fc145f34cba9d17d56f`
- bytes: `870`

```markdown
# Calculator Application Flow

## Purpose

Calculator Engine provides calculator-facing application flow for:

- configurator draft creation
- configurator draft update
- configurator draft context
- quote preview
- material consumption estimate
- draft submit
- saved calculation report access

## Flow stages

1. draft creation
2. draft configuration
3. quote preview readiness
4. material consumption estimate readiness
5. submit
6. calculation result projection access

## Ownership

This is Calculator-owned application flow.

It is not:

- CRM workflow
- canonical order lifecycle
- Gateway routing/security
- warehouse reservation flow
- accounting workflow

## Temporary local catalog rule

Temporary local catalog inputs are allowed for logic hardening.

They remain:

- non-canonical
- calculation-facing
- scenario inputs
- local projection/cache/sandbox data
```

## `docs/architecture/configurator_submit_consistency.md`

- sha256: `50481c310b5c1fccc865451be8b0cd350cbe5b5d9eecdf1dea737664d293cd63`
- bytes: `766`

```markdown
# Configurator Submit Consistency

## Purpose

Configurator submit must remain consistent with calculator quote preview.

## Required consistency

For a ready draft, the following calculator outputs must match between preview and submit result:

- currency
- subtotal
- total
- material_code
- quantity
- selected_operation_codes
- route codes

## Saved report consistency

Saved calculation job report must remain consistent with submit result for:

- total
- human_report material/code/route
- external_report material/code/route

## Boundary

This consistency policy belongs to Calculator Engine only as calculation flow hardening.

It does not create:

- order lifecycle ownership
- CRM workflow ownership
- Gateway authority
- accounting truth
- warehouse truth
```

## `docs/configurator_draft_lifecycle.md`

- sha256: `de7fbe28123153dc8a95172813984415e807cec25a60636b3eb57e9866497aa6`
- bytes: `815`

```markdown
# Configurator Draft Lifecycle

## Lifecycle states

Calculator draft lifecycle may include:

- draft
- configuration_in_progress
- quote_ready
- submitted
- archived

## Meanings

### draft
No product template selected yet.

### configuration_in_progress
Template is selected, but draft is not yet fully ready for quote.

### quote_ready
Template, material, and quantity are present.
Draft is ready for quote preview, material consumption estimate, and submit.

### submitted
Draft has already been submitted and produced calculation outputs.

### archived
Optional later state for closed/inactive drafts.

## Boundary

This lifecycle belongs to Calculator only as quote/configurator lifecycle.

It is not canonical order lifecycle.

Operational Registry may later own canonical order lifecycle outside Calculator.
```

## `docs/modules/pricing.md`

- sha256: `857cd2e07504820a27f3d91879ee6cd54bd356887eafd1265fc2678bb5568534`
- bytes: `683`

```markdown
# Движок ціноутворення

## Конвеєр
1) Pick tier по `(variant_id, qty)`
2) Модифікатор аудиторії (b2c/b2b/partner)
3) Опції (fixed/percent/per_unit)
4) ПДВ та округлення
5) Повертаємо стабільний `breakdown`

## Поточний MVP
- Валідація `qty >= 1`.
- Аудиторії: `b2c`, `b2b`, `partner` (інші → 400 у роутері).
- Повертаємо детерміновані значення-заглушки, щоб фронт рухався.

## Тести
- Unit для «чистої» математики.
- Golden-тести для критичних кейсів.

```

## `docs/project_config/Calculator_Engine_Boundaries.md`

- sha256: `3be099c6b0442bc768e89cdd553df0b650343932fa4080ba35ca2c65d90bef88`
- bytes: `3409`

```markdown
# Calculator Engine Boundaries

## Ownership

Calculator Engine owns:

- quote_draft
- price_breakdown
- product_configuration
- material_consumption_estimate
- calculation execution snapshots
- calculation-specific pricing rules
- calculation report projections

## Calculation result projections

Calculator owns calculation result projections.

These include:

- calculation_execution_snapshot
- human_report
- external_report
- explicit_price_breakdown
- route_snapshot
- calculation_output_snapshot
- calculation_job_result_snapshot

## Calculator result projections

Calculator-owned result projections include:

- calculation_execution_snapshot
- human_report
- external_report
- explicit_price_breakdown
- route_snapshot
- calculation_output_snapshot
- calculation_job_result_snapshot

These are Calculator outputs and may later be consumed by other modules.

## Non-canonical local catalog structures

The following local structures are not canonical truth:

- MaterialCategory
- Material
- OperationType
- ProductType
- ProductTemplate
- UiBrand
- UiSkin
- template visibility metadata
- imported catalog structures

Allowed meaning:

- imported calculation input
- local projection
- cache
- snapshot for fast calculation

Forbidden meaning:

- canonical product/material/catalog truth
- global brand/channel registry
- Library replacement

## Customer and order context

Calculator may receive:

- customer_ref
- external_customer_id
- order_ref
- source_channel
- request_context

These fields are:

- snapshot
- reference
- request context

Calculator does not own:

- client registry
- order registry
- CRM workflow
- operational history truth

## Technical handoff helpers

Trusted handoff helpers are allowed only as technical bridge/reference structures.

Examples:

- trusted_handoff_context
- handoff_reference
- request_bridge_context
- customer_identity_link_snapshot
- external_customer_ref
- source_channel_ref
- request_context_snapshot

These are not:

- CRM identity ownership
- auth system
- authorization system
- session management
- Gateway security ownership

## Material consumption estimate

material_consumption_estimate is Calculator-owned as an estimate only.

It is not:

- warehouse reservation
- stock truth
- stock writeoff
- accounting truth
- production issue record

Supported contexts:

- draft
- quote
- calculation_job
- standalone

## Imposition boundary

ImpositionJob is a technical shell only.

Calculator may keep:

- technical job shell
- layout/imposition estimation context
- future prepress handoff preparation

Calculator does not own:

- uploaded file lifecycle
- prepress file processing
- output file storage
- real prepress plugin execution

## External intake boundary

Current direct external intake is development-only and narrow.

It must not become:

- broad operational CRUD
- general backend
- Gateway replacement
- production integration authority

Future production flow should move through approved integration boundaries.

## Projection safeguard policy

Calculator must treat local catalog entities as non-canonical projections.

Runtime and test safeguards must enforce that these entities are used only as:

- calculation_input
- projection_cache
- snapshot

They must never be treated as:

- canonical_truth
- global_registry
- library_replacement

This applies especially to Library-sourced records and imported catalog projections.
```

## `docs/project_config/Calculator_Result_Projections.md`

- sha256: `01b3b70f301e600ffa2e261ae65fbc51179c1d102a52659f8c68337e53675f47`
- bytes: `2073`

```markdown
# Calculator Result Projections

## Purpose

Calculator Engine owns calculation result projections.

These are direct outputs of calculation execution and remain Calculator-owned even if later consumed by other modules.

## Calculator-owned result projections

The following result projections are Calculator-owned:

- calculation_execution_snapshot
- human_report
- external_report
- explicit_price_breakdown
- route_snapshot
- calculation_output_snapshot
- calculation_job_result_snapshot

## Meaning

These projections are calculation results.

They are not:

- operational order truth
- warehouse reservation truth
- accounting truth
- CRM workflow truth
- payment/invoice truth

## Downstream consumption

These projections may later be consumed by:

- CRM
- Operational Registry
- Gateway
- Website
- Telegram Bot
- Mobile App
- Accounting Registry
- Warehouse Service

Downstream consumption does not transfer ownership.

## Snapshot rule

CalculationJob stores a calculation result snapshot.

That snapshot is:

- immutable enough for reporting/reference
- calculation-oriented
- safe to expose through narrow report endpoints

It must not silently evolve into:

- order registry
- invoice registry
- warehouse document
- production workflow registry

## Explicit price breakdown

price_breakdown must remain explicit.

It must continue exposing:

- route
- line items
- subtotal
- total

material_consumption_estimate may complement price_breakdown, but must not replace it.

## Human and external reports

human_report and external_report are calculation report projections.

They are derived result views of the same calculation snapshot.

They are not separate operational systems.

## Direct external intake boundary

Current direct external intake is development-only and boundary-limited.

It is allowed for internal development and integration preparation.

It must not become:

- broad operational CRUD
- general backend
- Gateway replacement
- production integration authority

Future production intake should move through approved integration boundaries.
```

## `docs/project_config/check_list.md`

- sha256: `d7f493adb4cd25714cd50b7a39ff0bea0497c8795fa094274f3a44f0aaaf6137`
- bytes: `1613`

```markdown
Що вже є (короткий аналіз)

Каркас FastAPI + Uvicorn: /health, /meta (ping/info), /price/quote (каркас) — все проходить тести.

Роутери та шарова структура: app/main.py мінімальний, бізнес-ендпоїнти винесені в routers/*.

Request-ID middleware + контекст: генеруємо/прокидуємо X-Request-ID, є ContextVar і фільтр для логів.

Логування: є setup_logging() з консольним human-readable форматором і CSV-логом; тести на логування «зелені».

Документація (укр.): каркас docs/ + рішення щодо структури (логіка, модулі, константи, БД тощо).

CI (GitHub Actions): лінтери (ruff/black), mypy, pytest; локально — Makefile/pytest профілі.

Пакетування: pyproject.toml + pip install -e .; імпорт пакета працює.

Шляхи/логи: централізовані константи в settings/paths.py, створення службових тек, у т.ч. logs/autentification, logs/data_base.

------------------------------------------------------------------------------------------------


------------------------------------------------------------------------------------------------


------------------------------------------------------------------------------------------------


------------------------------------------------------------------------------------------------
```

## `docs/project_config/work_flow.md`

- sha256: `62f187768712a9aac60f03696e69ccc50a71a7fde2fa1b2780f277ad24090184`
- bytes: `16315`

```markdown
Головний принцип

Не робимо так:

if product == "business_card": ...
if material == "tintoretto": ...
окремий Python-скрипт на кожен новий продукт

Робимо так:

у коді є стабільний движок
у БД є довідники, матриці сумісності, правила, формули, маршрути виробництва
адмінка керує тим, що можна, з чим можна, як рахується, які кроки виробництва потрібні

Тобто код знає:

що таке друк
що таке ламінація
що таке тиснення
що таке фольгування
що таке листовий матеріал
як збирати маршрут і рахувати собівартість

А от:

які саме матеріали існують
які з них сумісні з якими операціями
які продукти доступні
які комбінації дозволені
які прайси діють

це вже не код, а дані.

Правильна стратегія
1. Розділити систему на 3 рівні
Рівень 1 — стабільний кодовий движок

Його задача:

читати конфіг з БД
перевіряти сумісність
будувати виробничий маршрут
рахувати ціну
повертати доступні опції користувачу

Цей рівень змінюється рідко.

Рівень 2 — конфігурація в БД

Тут живе все, що часто змінюється:

матеріали
технології
операції
типи продуктів
правила сумісності
формули
прайси
параметри обладнання
обмеження

Це змінюється часто через адмінку.

Рівень 3 — інтерфейс адмінки

Адмінка не просто “довідник”, а конструктор виробничої логіки:

додати матеріал
вказати категорію
вказати параметри
відмітити доступні технології
задати правила сумісності
прив’язати формули/прайси
активувати для продуктів
Найважливіше архітектурне рішення
Не “скрипти на продукт”, а “ядро + модулі операцій”

Оце критично.

Поганий шлях

“На кожен продукт свій скрипт”.

Чому погано:

дублювання логіки
важко тестувати
важко підтримувати
новий продукт = новий код
стара логіка почне роз’їжджатися
Правильний шлях

У коді є універсальні модулі операцій:

print
lamination
foil
emboss
cutting
creasing
uv
white_print
eco_solvent
cnc
packing
etc.

І кожен продукт — це не окремий скрипт, а композиція операцій.

Тобто:

візитка = material + size + print + cut + optional lamination
бірка = material + print + hole + cut
коробка = material + print + crease + cut + glue
наклейка = film/paper + print + contour cut

Це означає:

новий продукт часто можна зібрати без нового коду
треба лише новий запис у БД і нову конфігурацію маршруту
Як має виглядати модель даних
1. Матеріали

Сутність Material

Поля:

code
name
category
subtype
thickness
density
width
height
roll/sheet
printable
adhesive
transparent
coated
price_source
active

Але чекбокси типу “можна друк / можна тиснення” я б не тримав просто полями в одній таблиці.

Краще так:

2. Технології / операції

Сутність OperationType

Наприклад:

digital_print
uv_print
eco_solvent_print
lamination
foil
emboss
contour_cut
die_cut
crease
3. Матриця сумісності

Сутність MaterialOperationCapability

Зв’язка:

material
operation_type
is_allowed
constraints_json / settings_json

Приклад:

Tintoretto + digital_print = allowed
Tintoretto + uv_print = allowed
Tintoretto + eco_solvent_print = not allowed
Tintoretto + foil = allowed
Tintoretto + emboss = allowed

Тут і живе твоя логіка “галочок”, але не як примітивні bool-поля, а як нормалізована таблиця сумісності.

Далі — продукти
4. Тип продукту

Сутність ProductType

Наприклад:

business_card
flyer
sticker
box
tag
certificate
5. Шаблон продукту

Сутність ProductTemplate

Вона описує:

до якого ProductType належить
які параметри конфігурації дозволені
які операції обов’язкові
які операції опціональні
які матеріали/категорії дозволені
які формули використовуються

Приклад:
business_card_standard

material_category: sheet_paper
required operations: cut
optional operations: lamination, foil, emboss
allowed print_types: digital_print, uv_print
size profile: business_card_sizes
Правила і валідатори

Оце серце системи.

6. Rules engine

Тобі потрібен не “if-else calculator”, а движок правил.

Є 3 типи правил:

A. Правила сумісності

“Що з чим можна”

Приклади:

roll material не можна для sheet-only product
foil allowed only if material supports foil
white_print only for transparent media
emboss not allowed below certain density
B. Правила маршруту

“Які виробничі кроки треба зібрати”

Приклад:

якщо обрано foil, додається operation step foil
якщо вибрано lamination, після print додається lamination
якщо форма нестандартна — додається contour_cut
C. Правила ціни

“Як рахувати”

Приклад:

друк = area × rate
ламінація = area × coefficient
фольга = setup + area × foil_rate
матеріал = quantity × sheet_cost × waste_factor
Як саме рахувати ціну
Не хардкодити формули на продукт

Код має рахувати по набору cost components.

Приклад моделі

Є PricingComponent:

material_cost
print_cost
setup_cost
finishing_cost
cut_cost
logistics_cost
markup
minimum_order_adjustment

І калькулятор працює так:

будує маршрут
для кожного кроку знаходить pricing rule
збирає cost items
сумує
додає націнку/ПДВ/округлення

Тобто продукт не має “свою формулу”, він має складений маршрут та набір правил.

Автолоадер — як це правильно реалізувати

Те, що ти називаєш автолоадером, я б реалізував так:

У коді є registry операцій

Наприклад:

operation handler registry
pricing handler registry
validation handler registry

Умовно:

digital_print → handler друку
foil → handler фольгування
emboss → handler тиснення
contour_cut → handler фігурної порізки

Коли в адмінці додається новий матеріал, код не пишеться заново.
Система просто бачить:

матеріал підтримує digital_print, foil, emboss
для продукту business_card ці операції допустимі
отже ці комбінації стають доступними користувачу

Тобто “autoload” — це не виконання довільних скриптів із БД, а:

читання конфігурації
зіставлення її з реєстром відомих механік
Це дуже важливо

Не дозволяй адмінці виконувати Python-код.
Ніяких “вписати формулу як Python” і “виконати eval”.

Тільки:

декларативні правила
whitelist операторів
JSON / DSL / таблиці / формульні блоки
Якою має бути адмінка
Не одна таблиця “Матеріали”

А пов’язана система керування.

Мінімум потрібні розділи:
Матеріали
тип
категорія
параметри
активність
Технології
друк
післядрукарка
різка
сервісні операції
Сумісність матеріалів і технологій
material ↔ operation
allowed
limits
примітки
Типи продуктів
базові категорії продуктів
Шаблони продуктів
що доступно для конкретного продукту
Правила маршрутизації
які операції додаються за яких умов
Правила ціни
які компоненти використовуються
які коефіцієнти
які мінімалки
які винятки
Прайс-джерела
ціна матеріалу
ціна друку
ціна фінішки
приладка
відходи
Як має виглядати користувацький сценарій
Приклад: додали Tintoretto
Адмін відкриває Materials
Створює матеріал Tintoretto Neve 300
Вказує:
category = designer_cardstock
sheet format
density = 300
active = true
У розділі Material Capabilities ставить:
digital_print = allowed
uv_print = allowed
foil = allowed
emboss = allowed
eco_solvent = not allowed
У розділі Material Pricing вносить ціну
Система:
автоматично додає матеріал у доступні джерела для відповідних продуктів
показує його там, де дозволені сумісні операції
будує доступні комбінації без нових правок коду

Оце і є правильна поведінка.

Де все ж буде код

Повністю без коду не вийде.
Але код має бути тільки в стабільних місцях.

Код потрібен для:
ядра калькулятора
registry operation handlers
rule evaluator
route builder
pricing engine
validators
projection/cache rebuild
admin signals / background sync
Код не повинен знати про конкретний Tintoretto

Він повинен знати лише:

material supports foil
product template allows foil
route for foil exists
pricing rule for foil exists
Що я раджу як цільову архітектуру
Шари
1. Catalog

Довідники:

materials
product types
sizes
finishing types
machines
vendors
2. Capability Matrix

Сумісності:

material ↔ operation
product ↔ operation
technology ↔ material category
3. Configuration Layer

Керує:

product templates
option groups
parameter schema
defaults
4. Route Builder

Збирає виробничий маршрут з обраної конфігурації

5. Pricing Engine

Рахує:

material cost
operation cost
setup cost
waste
markup
minimums
6. API/UI Projection

Готує:

що показати користувачу
які опції доступні
які комбінації валідні
яку ціну повернути
Що робити поетапно
Етап 1 — зафіксувати доменну модель

Спочатку не кодити “калькулятор”, а описати сутності:

Material
MaterialCategory
OperationType
MaterialOperationCapability
ProductType
ProductTemplate
ProductTemplateOperation
PricingRule
PriceSource
RouteRule
ConstraintRule

Це перший крок.

Етап 2 — описати канонічний flow

В одному документі:

user selection → validation → route build → pricing → response

Поки це не описано, писати код рано.

Етап 3 — зробити адмінські моделі для каталогу і сумісності

Не весь калькулятор одразу.
Спочатку:

матеріали
операції
сумісності
шаблони продуктів
Етап 4 — зробити engine доступних комбінацій

Ще без фінальної ціни.
Просто:

користувач вибирає продукт
система показує доступні матеріали
далі доступні операції
далі доступні параметри
Етап 5 — зробити route builder

На вході конфіг
На виході список operation steps

Етап 6 — зробити pricing engine

Калькуляція по кроках маршруту

Етап 7 — projection/cache

Щоб не рахувати все щоразу з нуля:

material capability cache
product availability projection
price preview cache
Що не можна пропустити
1. Валідація в адмінці

Адмін не повинен мати можливість створити абсурдну конфігурацію.

Потрібні перевірки:

матеріал без ціни не може бути active
продукт не може мати operation, для якої нема handler
pricing rule не може посилатися на неіснуючий cost component
route rule не може породжувати цикл
2. Versioning правил

Краще одразу думати про:

active_from
active_to
version
is_active

Щоб зміни правил не ламали старі прорахунки.

3. Audit trail

Хто змінив:

ціну
сумісність
маршрут
шаблон продукту
Моя чітка рекомендація
Не починати з “автолоадера матеріалів”

Починати треба з дизайну домену.

Бо якщо зараз просто почати “в адмінці поставимо чекбокси”, вийде хаос.

Правильний порядок:
описати сутності
описати зв’язки
описати flow
описати, що є стабільним кодом
тільки потім реалізація моделей і адмінки
Що я пропоную зробити прямо зараз

Я пропоную такий наступний практичний крок:

Сформувати технічний blueprint v1

У ньому буде:

список сутностей
зв’язки між ними
відповідальність кожної сутності
flow калькуляції
що живе в коді, а що в БД
що буде керуватись через адмінку

Після цього ми одразу зможемо перейти до:

проектування Django models
структури таблиць
адмінки
API flow

Якщо хочеш, наступним повідомленням я дам тобі готовий blueprint v1 у вигляді чіткої архітектурної схеми проекту, без води, вже як основу для реалізації.
```
