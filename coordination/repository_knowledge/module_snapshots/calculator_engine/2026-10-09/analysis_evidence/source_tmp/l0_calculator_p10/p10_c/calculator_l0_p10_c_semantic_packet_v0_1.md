# Calculator Engine L0 — P10-C Semantic Packet v0.1

## Packet identity

- Parent: `P10 governance_coordination_and_legacy_state`
- Packet: `P10-C operator_manifest_blueprint_sync_and_governance_tests`
- Status: `PACKET_READY_FOR_SEMANTIC_REVIEW`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Primary files: **8**
- Test files: **3**
- Tests executed: `false`
- Make targets/scripts executed: `false`
- Coordination/Blueprint commands executed: `false`
- Canonical mutation performed: `false`

## Operator inventory

```json
{
  "make_target_count": 40,
  "blueprint_related_targets": [
    "blueprint-check",
    "blueprint-pull",
    "blueprint-sync-directives",
    "coordination-check",
    "coordination-fix",
    "governance-check"
  ],
  "check_related_targets": [
    "blueprint-check",
    "check",
    "check-env",
    "check-report",
    "coordination-check",
    "governance-check",
    "module-policy-check",
    "telegram-check",
    "telegram-send-test",
    "test",
    "test-one",
    "test-v"
  ],
  "db_admin_related_targets": [
    "admin-migrate",
    "admin-run",
    "admin-superuser",
    "db-dump-select",
    "db-dump-select-debug",
    "db-restore",
    "db-shell"
  ]
}
```

## Script inventory

```json
{
  "scripts/check_blueprint_instructions.py": {
    "functions": [
      "main"
    ],
    "classes": [],
    "imports": [
      "__future__",
      "pathlib",
      "sys",
      "yaml"
    ],
    "has_main_guard": true
  },
  "scripts/sync_blueprint_directives.py": {
    "functions": [
      "_build_prompt_entry",
      "_calculator_root",
      "_directive_file",
      "_directive_id",
      "_extract_directives",
      "_is_active",
      "_load_yaml",
      "_today",
      "_write_yaml",
      "main"
    ],
    "classes": [],
    "imports": [
      "__future__",
      "datetime",
      "os",
      "pathlib",
      "shutil",
      "yaml"
    ],
    "has_main_guard": true
  }
}
```

## Test inventory

```json
{
  "test_function_count": 10,
  "test_functions": [
    "test_blueprint_self_check_script_exists",
    "test_blueprint_source_yaml_exists_and_has_required_keys",
    "test_blueprint_sync_script_exists",
    "test_calculation_scenario_coverage_doc_exists_and_has_required_markers",
    "test_calculator_engine_boundaries_doc_contains_required_markers",
    "test_coordination_report_index_mentions_blueprint_pull_self_check",
    "test_coordination_status_mentions_blueprint_pull_and_check",
    "test_makefile_contains_blueprint_sync_directives_target",
    "test_makefile_contains_blueprint_targets",
    "test_sync_blueprint_directives_imports_only_missing_active_directives"
  ],
  "by_file": {
    "support/tests/unit/test_blueprint_coordination.py": [
      "test_blueprint_self_check_script_exists",
      "test_blueprint_source_yaml_exists_and_has_required_keys",
      "test_coordination_report_index_mentions_blueprint_pull_self_check",
      "test_coordination_status_mentions_blueprint_pull_and_check",
      "test_makefile_contains_blueprint_targets"
    ],
    "support/tests/unit/test_blueprint_sync_directives.py": [
      "test_blueprint_sync_script_exists",
      "test_makefile_contains_blueprint_sync_directives_target",
      "test_sync_blueprint_directives_imports_only_missing_active_directives"
    ],
    "support/tests/unit/test_boundary_docs.py": [
      "test_calculation_scenario_coverage_doc_exists_and_has_required_markers",
      "test_calculator_engine_boundaries_doc_contains_required_markers"
    ]
  }
}
```

## Semantic review questions

1. Does Makefile still accurately represent the supported operator surface, or does it expose stale/legacy targets?
2. Which Makefile targets are specifically related to Blueprint pull/check/sync, governance, validation, admin, DB and runtime operations?
3. Do Makefile targets call the same scripts/files represented in the current repository structure?
4. Does README.md describe the current execution/persistence/integration architecture proven by P01–P10-B, or an older architecture era?
5. Is forprint_module_manifest.yaml syntactically and semantically aligned with the current module identity, responsibilities and boundaries?
6. Does the manifest claim dependencies/integrations/authorities that conflict with P04/P08/P09 findings?
7. What exactly does check_blueprint_instructions.py validate, and is it read-only?
8. What exactly does sync_blueprint_directives.py mutate, and does it implement the received/active/archived workflow now required by the September directive?
9. Does sync_blueprint_directives.py update prompts/index.yaml and current_status automatically, or only copy/import directive material?
10. Do the Blueprint coordination tests cover the current prompt-state contract from P10-A, including exactly one active prompt?
11. Do governance tests enforce module boundary documentation against current ownership boundaries?
12. Are tests aligned to current behavior, or do they preserve a June-era flat prompt/report model?
13. Are there operator/governance commands documented in README but absent from Makefile, or Make targets absent from README?
14. Do scripts or tests assume current_status.md/yaml are current even though P10-A proved them stale?
15. Which files should be CURRENT_CANONICAL, CURRENT_USEFUL, HISTORICAL_CONTEXT, SUPERSEDED, CONTRADICTS or UNCERTAIN_NEEDS_RECONCILIATION?
16. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW for operator/governance control surfaces?

# Primary P10-C sources

## `Makefile`

- sha256: `e9fbc04864840b34e2da31da040150cfb8785533e1dd5a2ab254c522b6c86ccc`
- bytes: `11694`

```makefile
# =============================================================================
# Calculator Engine — Makefile
# Уніфіковані корисні задачі для локальної розробки.
#
# Використання:
#   make help
#   make venv deps
#   make up | make down | make ps | make logs
#   make admin-run | make admin-migrate | make admin-superuser
#   make db-dump-select | make db-restore | make db-shell
# =============================================================================

SHELL       := /bin/bash
.SHELLFLAGS := -eu -o pipefail -c
.ONESHELL:

# --- Базові шляхи ------------------------------------------------------------
APP_DIR       := $(CURDIR)
PROJECT_ROOT  := $(abspath ..)

VENV          := .venv_calculator
PY            := $(APP_DIR)/$(VENV)/bin/python
PIP           := $(APP_DIR)/$(VENV)/bin/pip

CONFIG_DIR    := $(PROJECT_ROOT)/config
ENV_FILE      := $(CONFIG_DIR)/.env

DATA_DIR      := $(PROJECT_ROOT)/data
BACKUP_DIR    := $(DATA_DIR)/backups
TIMESTAMP     := $(shell date +%Y%m%d_%H%M%S)

# --- Docker Compose ----------------------------------------------------------
DC            := docker compose -f infra/docker/docker-compose.yml --env-file "$(ENV_FILE)"

# --- Django admin ------------------------------------------------------------
ADMIN_DIR     := apps/admin
MANAGE        := $(APP_DIR)/$(ADMIN_DIR)/manage.py

# --- Support / service tools -------------------------------------------------

SUPPORT_DIR    := $(APP_DIR)/support
TOOLS_DB_DIR   := $(SUPPORT_DIR)/db
TESTS_DIR      := $(SUPPORT_DIR)/tests
API_BACKEND_DIR := $(APP_DIR)/apps/api/backend

DB_DUMP_SEL    := $(TOOLS_DB_DIR)/db_dump_select.py
DB_RESTORE     := $(TOOLS_DB_DIR)/db_restore.py

# --- Змінні з config/.env ----------------------------------------------------
PGUSER := $(shell awk -F= '/^POSTGRES_USER=/{print $$2}' "$(ENV_FILE)" 2>/dev/null)
PGDB   := $(shell awk -F= '/^POSTGRES_DB=/{print $$2}' "$(ENV_FILE)" 2>/dev/null)
PGPORT := $(shell awk -F= '/^POSTGRES_PORT=/{print $$2}' "$(ENV_FILE)" 2>/dev/null)

.DEFAULT_GOAL := help

.PHONY: help
help: ## Показати доступні команди
	@grep -E '^[a-zA-Z0-9\-\_]+:.*?## ' $(MAKEFILE_LIST) | \
		sed -E 's/:.*##/: /' | sort | awk 'BEGIN {FS=": "}; {printf "  \033[36m%-24s\033[0m %s\n", $$1, $$2}'

# --- Перевірка наявності .env та ключових змінних ------------------------------------------------------------
.PHONY: ensure-env
ensure-env:
	@if [ ! -f "$(ENV_FILE)" ]; then \
		echo "❌ Не знайдено $(ENV_FILE)"; \
		exit 1; \
	fi

ENV_REQUIRED_TARGETS := up down down-reset ps logs admin-run admin-migrate admin-superuser \
						db-dump-select db-dump-select-debug db-restore db-shell check-env

$(ENV_REQUIRED_TARGETS): ensure-env

env-load: ## Завантажити змінні з .env в поточну shell-команду
	@set -a; . $(ENV_FILE); set +a; env | grep '^CALC_' || true

# --- Зберегти структуру проекту у tree.txt --------------------------------------------------------------------
.PHONY: tree 
tree: 
	tree -L 10 -I 'venv|.venv|__pycache__|.git|.vscode|.idea|.pytest_cache|.mypy_cache' > tree.txt

# =============================================================================
# Python/venv
# =============================================================================

.PHONY: venv
venv: ## Створити virtualenv (.venv_calculator)
	@test -d $(VENV) || python3 -m venv $(VENV)
	@echo "✅ venv готовий: $(VENV)"

.PHONY: deps
deps: venv ## Встановити залежності (якщо є requirements/*.txt)
	@if [ -f requirements/dev.txt ]; then \
		$(PIP) install -r requirements/dev.txt; \
	elif [ -f requirements.txt ]; then \
		$(PIP) install -r requirements.txt; \
	else \
		echo "ℹ️ requirements* не знайдено — пропускаю"; \
	fi

# =============================================================================
# Docker
# =============================================================================

.PHONY: up
up: ## Підняти локальні сервіси
	$(DC) up -d

.PHONY: down
down: ## Зупинити локальні сервіси
	$(DC) down

.PHONY: down-reset
down-reset: ## Зупинити сервіси і ВИДАЛИТИ volumes
	$(DC) down -v

.PHONY: ps
ps: ## Переглянути список контейнерів
	$(DC) ps

.PHONY: logs
logs: ## Стрім логів docker-compose
	$(DC) logs -f --tail=150

# =============================================================================
# Django admin (локальна адмінка для наповнення даних)
# =============================================================================

.PHONY: admin-run
admin-run: ## Запустити Django-адмінку на 127.0.0.1:8001
	@set -euo pipefail; { \
		if PIDS="$$(lsof -t -i:8001 -sTCP:LISTEN 2>/dev/null)"; then \
			echo "🔒 Порт 8001 зайнятий, зупиняю PID(s): $$PIDS"; \
			kill -9 $$PIDS || true; \
		else \
			echo "✅ Порт 8001 вільний"; \
		fi; \
		$(DC) up -d; \
		$(PY) $(MANAGE) runserver 127.0.0.1:8001; \
	}

.PHONY: admin-migrate
admin-migrate: ## Застосувати міграції Django
	$(PY) $(MANAGE) migrate

.PHONY: admin-superuser
admin-superuser: ## Створити суперкористувача Django (інтерактивно)
	$(PY) $(MANAGE) createsuperuser

# =============================================================================
# База даних: дамп/відновлення/консоль
# =============================================================================

.PHONY: db-dump-select
db-dump-select: ## Створити селективний дамп
	@mkdir -p "$(BACKUP_DIR)"
	$(PY) $(DB_DUMP_SEL)

.PHONY: db-dump-select-debug
db-dump-select-debug: ## Те саме з DEBUG
	@mkdir -p "$(BACKUP_DIR)"
	DEBUG=1 $(PY) $(DB_DUMP_SEL)

.PHONY: db-restore
db-restore: ## Відновлення з дампа
	$(PY) $(DB_RESTORE)

.PHONY: db-shell
db-shell: ## Відкрити psql у контейнері postgres
	$(DC) exec -T postgres sh -lc 'psql -U "$$POSTGRES_USER" -h localhost -p "$$POSTGRES_PORT" -d "$$POSTGRES_DB"'
	
# =============================================================================
# Перевірки/утиліти
# =============================================================================

# ------------------- Базова перевірка проєкту -------------------------------------------------------	
.PHONY: check
check: ## Базова перевірка проєкту
	$(PY) apps/admin/manage.py check
	$(MAKE) test

.PHONY: check-env
check-env: ## Показати ключові змінні з .env (без секретів)
	@echo "POSTGRES_USER=$(PGUSER)"
	@echo "POSTGRES_DB=$(PGDB)"
	@echo "POSTGRES_PORT=$(PGPORT)"

.PHONY: install-editable
install-editable: ## Встановити пакет у editable mode
	$(PIP) install -e .

.PHONY: tree-app
tree-app: ## Показати коротке дерево app
	tree -L 2 $(APP_DIR)

# ------------------- Запустити тести --------------------------------------------------------------

.PHONY: test
test: ## Запустити тести
	PYTHONPATH="$(API_BACKEND_DIR):$(APP_DIR):$${PYTHONPATH:-}" \
	$(PY) -m pytest "$(TESTS_DIR)" -q

.PHONY: test-v
test-v: ## Запустити тести з детальним виводом
	PYTHONPATH="$(API_BACKEND_DIR):$(APP_DIR):$${PYTHONPATH:-}" \
	$(PY) -m pytest "$(TESTS_DIR)" -v

.PHONY: test-one
test-one: ## Запустити один тест: make test-one T=support/tests/unit/test_sanity.py
	@test -n "$(T)" || (echo '❌ Вкажи T=шлях_до_тесту'; exit 1)
	PYTHONPATH="$(API_BACKEND_DIR):$(APP_DIR):$${PYTHONPATH:-}" \
	$(PY) -m pytest "$(T)" -v

# ------------------- Створити теку для бекапів, якщо відсутня --------------------------------------
.PHONY: ensure-backup-dir
ensure-backup-dir: ## Створити теку для бекапів, якщо відсутня
	@mkdir -p "$(BACKUP_DIR)"; echo "📦 $(BACKUP_DIR) готова"



# --- API / Uvicorn -----------------------------------------------------------

UVICORN_HOST ?= 127.0.0.1
UVICORN_PORT ?= 8000
UVICORN_APP  := calculator_engine.app.main:app
API_PYTHONPATH := "$(APP_DIR)/apps/api/backend:$(APP_DIR):$${PYTHONPATH:-}"

.PHONY: uvicorn uvicorn-reload api-smoke 

uvicorn: ## Запустити FastAPI через uvicorn
	PYTHONPATH=$(API_PYTHONPATH) \
	$(PY) -m uvicorn $(UVICORN_APP) --host $(UVICORN_HOST) --port $(UVICORN_PORT)

uvicorn-reload: ## Запустити FastAPI через uvicorn з --reload
	PYTHONPATH=$(API_PYTHONPATH) \
	$(PY) -m uvicorn $(UVICORN_APP) --host $(UVICORN_HOST) --port $(UVICORN_PORT) --reload

api-smoke: ## Швидка перевірка імпорту FastAPI app
	PYTHONPATH=$(API_PYTHONPATH) \
	$(PY) -c "from calculator_engine.app.main import app; print(app.title)"


# --- Telegram -----------------------------------------------------------
.PHONY: telegram-check telegram-send-test
telegram-check: ## Перевірити Telegram token/chat_id
	@set -a; . $(ENV_FILE); set +a; \
	curl -s "https://api.telegram.org/bot$$CALC_TELEGRAM_ALERT_BOT_TOKEN/getMe"

telegram-send-test: ## Надіслати тестове повідомлення в Telegram
	@set -a; . $(ENV_FILE); set +a; \
	curl -s -X POST "https://api.telegram.org/bot$$CALC_TELEGRAM_ALERT_BOT_TOKEN/sendMessage" \
	  -d "chat_id=$$CALC_TELEGRAM_ALERT_CHAT_ID" \
	  -d "text=Calculator Engine test alert"

.PHONY: blueprint-pull
blueprint-pull:
	git -C /srv/software_development/forprint-project/forprint_system_blueprint pull --ff-only

.PHONY: blueprint-check
blueprint-check:
	$(PY) scripts/check_blueprint_instructions.py

.PHONY: coordination-check
coordination-check: blueprint-check

.PHONY: blueprint-sync-directives
blueprint-sync-directives:
	$(PY) scripts/sync_blueprint_directives.py


# =============================================================================
# ForPrint governance alignment
# =============================================================================

.PHONY: check-report
check-report: ## Governance-compatible check report
	@echo "== Calculator Engine check report =="
	@if [ -f scripts/run_calculator_checks.py ]; then \
		$(PY) scripts/run_calculator_checks.py; \
	else \
		echo "DEFERRED: dedicated Calculator check-report runner is not implemented yet."; \
		echo "Running make check as current validation baseline."; \
		$(MAKE) check; \
	fi

.PHONY: status-report
status-report: ## Governance-compatible module status report
	@echo "== Calculator Engine status report =="
	@if [ -f scripts/export_module_status.py ]; then \
		$(PY) scripts/export_module_status.py; \
	else \
		echo "DEFERRED: dedicated Calculator status-report exporter is not implemented yet."; \
		echo "Module: calculator_engine"; \
		echo "Status: active"; \
		echo "Governance: partial_alignment"; \
	fi

.PHONY: coordination-fix
coordination-fix: ## Safe coordination fixer placeholder
	@echo "DEFERRED: automatic Calculator coordination fix is not implemented yet."

.PHONY: module-policy-check
module-policy-check: ## Check Calculator policy visibility through Blueprint
	$(MAKE) blueprint-check

.PHONY: governance-check
governance-check: ## Run Calculator governance readiness checks
	@echo "== Calculator Engine governance check =="
	$(MAKE) blueprint-pull
	$(MAKE) blueprint-check
	$(MAKE) blueprint-sync-directives
	$(MAKE) module-policy-check
	$(MAKE) coordination-check
	$(MAKE) status-report
```

## `README.md`

- sha256: `cb7d86593ff9f4baad9360c6a839060e757858b6adab0031d35a4aaf80acc54f`
- bytes: `5598`

```markdown
# Calculator Engine

Локальний движок калькуляції для друкарні з:

- Django admin для ведення довідників
- FastAPI backend для API
- PostgreSQL + Redis у Docker
- утилітами для дампів і відновлення БД
- чистою структурою, де код, конфіги, дані, логи та runtime-state не змішані між собою

---

## 1. Поточна структура проєкту


calculator_engine/
├── app/            # код, тести, службові інструменти, docs
├── config/         # зовнішній env/config
├── data/           # backups, source files, seeds
├── logs/           # runtime logs
├── state/          # postgres, redis
└── _quarantine/    # тимчасово винесені legacy-файли

app/
├── apps/           # Django admin + API backend
│   ├── admin/
│   └── api/
├── docs/           # внутрішня документація
├── infra/          # docker, alembic, db infra
├── requirements/   # requirements/*.txt
├── settings/       # canonical app settings / paths
├── source/         # runtime/shared application code
├── support/        # службові інструменти і тести
│   ├── common/
│   ├── db/
│   └── tests/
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

2. Де що лежить
Конфіг

Основний env-файл:

config/.env
Дані

Бекапи БД:
data/backups

Вхідні Excel/каталожні файли:
data/source_files/catalog

SQL seed-файли:
data/seeds/sql

Налаштування застосунку

Canonical app settings живуть тут:
app/settings/app_settings.py
app/settings/paths.py
app/settings/base.toml
app/settings/dev.toml

Службові інструменти
DB dump / restore:
app/support/db

Тести:
app/support/tests

3. Швидкий старт
cd /srv/software_development/forprint-project/calculator_engine/app

python3 -m venv .venv_calculator
source .venv_calculator/bin/activate

pip install -r requirements/dev.txt
pip install -e .

Підняти локальну інфраструктуру:

make up
make ps
4. Django admin
Застосувати міграції:

make admin-migrate

Створити суперкористувача:

make admin-superuser

Запустити адмінку:

make admin-run

Локальна адреса:

http://127.0.0.1:8001/admin

5. Основні команди Makefile
Інфраструктура
make up
make down
make ps
make logs
Django admin
make admin-migrate
make admin-superuser
make admin-run
База даних
make db-shell
make db-dump-select
make db-restore
Тести
make test
make test-v
make test-one T=support/tests/unit/test_sanity.py
make check
Python package
make install-editable

6. Робота з дампами
Селективний дамп
make db-dump-select

Скрипт:

читає список таблиць із public
дозволяє вибрати потрібні таблиці
створює dump у data/backups
показує коротку звірку:
було в БД
чи є DATA в dump
скільки рядків реально потрапило в dump
Restore
make db-restore

Підтримуються режими:

повний restore
лише таблиці з дампа
schema-only
data-only
pre-data + TRUNCATE + data

Для сценаріїв із data-only скрипт синхронізує sequence там, де це потрібно.

7. Тести
Тести лежать у:

app/support/tests

Запуск:

make test

Verbose:

make test-v

Один файл:

make test-one T=support/tests/unit/test_sanity.py

8. Правила структури
Не змішуємо відповідальності
app/ — тільки код, тести, tooling і docs
config/ — зовнішня конфігурація середовища
data/ — файли, бекапи та seed-артефакти
logs/ — runtime logs
state/ — bind-mounted state контейнерів
Нові шляхи

У коді не додаємо “магічні” абсолютні або відносні шляхи.
Використовуємо тільки:
app/settings/paths.py
Нові службові скрипти

Кладемо в:
app/support/db
app/support/common
Нові тести

Кладемо в:
app/support/tests

9. Поточний технічний статус

На поточному етапі перевірено:

python apps/admin/manage.py check
make test
pip install -e .

Тобто структура проєкту вже узгоджена з:

Django admin
pytest
Makefile
editable install
DB dump / restore tooling

10. Legacy / quarantine
Старі файли та попередні варіанти структури не видаляються одразу.
Вони тимчасово складаються в:
_quarantine/
і лежать там, поки нова схема достатньо довго не відпрацює стабільно.
```

## `forprint_module_manifest.yaml`

- sha256: `f26bfb523168f5f033e6cd695d454b55be149f154f23137ee03ded6d678d2398`
- bytes: `1593`

```yaml
cat > forprint_module_manifest.yaml <<'YAML'
module_id: calculator_engine
module_name: Calculator Engine
module_type: calculation_service
status: active

repository: git@github.com:Kovalchuk-PrintMaster/Calculator_Engine.git
local_path: /srv/software_development/forprint-project/calculator_engine/app

owner_role: pricing_and_calculation_engine

responsibilities:
  - calculate prices
  - prepare calculation outputs
  - prepare order draft data for handoff
  - provide pricing/configuration previews
  - keep calculator-specific rules and formulas

does_not_own:
  - client_account_truth
  - operational_order_truth
  - accounting_posting
  - warehouse_stock_truth
  - canonical_product_catalog
  - canonical_material_catalog
  - crm_dashboard
  - telegram_runtime

allowed_integrations:
  - forprint_library_reference_read
  - forprint_operational_registry_handoff_contracts
  - forprint_system_blueprint_policy_read

forbidden_integrations:
  - direct_1c_write
  - accounting_posting
  - warehouse_stock_write
  - production_runtime_mutation
  - owning_client_database

boundary:
  no_foreign_ownership: true
  no_live_write_to_accounting: true
  no_warehouse_stock_truth: true
  no_client_account_ownership: true
  no_operational_order_ownership: true

coordination:
  blueprint_module_id: calculator_engine
  governance_required: true
  required_make_targets:
    - check
    - check-report
    - status-report
    - blueprint-pull
    - blueprint-check
    - blueprint-sync-directives
    - coordination-check
    - coordination-fix
    - module-policy-check
    - governance-check
YAML
```

## `scripts/check_blueprint_instructions.py`

- sha256: `0d280cb258cb918592e55c6332e9504b5d50ec56427d692073a22524c750e0a7`
- bytes: `1730`

```python
from __future__ import annotations

from pathlib import Path
import sys

import yaml


ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "coordination" / "blueprint_source.yaml"


def main() -> int:
    print("== Calculator Engine Blueprint Self-Check ==")

    if not CONFIG_PATH.exists():
        print(f"[FAIL] Missing config: {CONFIG_PATH}")
        return 1

    try:
        config = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8")) or {}
    except Exception as exc:
        print(f"[FAIL] Cannot parse YAML config: {exc}")
        return 1

    blueprint_source = config.get("blueprint_source") or {}
    local_path_value = blueprint_source.get("local_path")
    if not local_path_value:
        print("[FAIL] blueprint_source.local_path is missing")
        return 1

    blueprint_root = Path(str(local_path_value))
    if not blueprint_root.exists():
        print(f"[FAIL] Blueprint local path does not exist: {blueprint_root}")
        return 2

    required_relative_paths = [
        Path("coordination/global_policy"),
        Path("coordination/standards"),
        Path("coordination/directives/global/index.yaml"),
        Path("coordination/directives/modules/calculator_engine/index.yaml"),
    ]

    missing: list[Path] = []
    for rel_path in required_relative_paths:
        candidate = blueprint_root / rel_path
        if candidate.exists():
            print(f"[OK] {candidate}")
        else:
            print(f"[MISSING] {candidate}")
            missing.append(candidate)

    if missing:
        print("Blueprint self-check result: FAIL")
        return 3

    print("Blueprint self-check result: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## `scripts/sync_blueprint_directives.py`

- sha256: `9d941e5a571844e209fa08024b301f0ed15282191b86d88688b45d7012ab469f`
- bytes: `6734`

```python
from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
import os
import shutil

import yaml


ROOT = Path(__file__).resolve().parent.parent


def _calculator_root() -> Path:
    return Path(os.environ.get("CALCULATOR_ROOT", ROOT)).resolve()


def _load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    payload = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    if not isinstance(payload, dict):
        raise ValueError(f"YAML root must be a mapping: {path}")
    return payload


def _write_yaml(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        yaml.safe_dump(payload, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )


def _directive_id(item: dict) -> str:
    return str(item.get("directive_id") or item.get("prompt_id") or "").strip()


def _directive_file(item: dict) -> str:
    return str(
        item.get("file")
        or item.get("directive_file")
        or item.get("prompt_file")
        or ""
    ).strip()


def _is_active(item: dict) -> bool:
    return str(item.get("status", "")).strip().lower() == "active"


def _today() -> str:
    return datetime.now(timezone.utc).date().isoformat()


def _build_prompt_entry(
    *,
    directive: dict,
    local_file: Path,
) -> dict:
    directive_id = _directive_id(directive)

    entry = {
        "prompt_id": directive_id,
        "directive_id": directive_id,
        "status": "received",
        "source": "forprint_system_blueprint",
        "received_at": _today(),
        "file": local_file.as_posix(),
    }

    expected_report_id = directive.get("expected_report_id")
    related_phase = directive.get("related_phase")

    if expected_report_id:
        entry["expected_report_id"] = str(expected_report_id)
    if related_phase:
        entry["related_phase"] = str(related_phase)

    return entry


def _extract_directives(index_payload: dict) -> list[dict]:
    # New Blueprint structure:
    # module_directives:
    #   active: [...]
    module_directives = index_payload.get("module_directives")
    if isinstance(module_directives, dict):
        active = module_directives.get("active")
        if isinstance(active, list):
            return [item for item in active if isinstance(item, dict)]

    # Backward-compatible fallbacks
    directives = index_payload.get("directives")
    if isinstance(directives, list):
        return [item for item in directives if isinstance(item, dict)]

    prompts = index_payload.get("prompts")
    if isinstance(prompts, list):
        return [item for item in prompts if isinstance(item, dict)]

    return []


def main() -> int:
    calculator_root = _calculator_root()
    blueprint_config_path = calculator_root / "coordination" / "blueprint_source.yaml"
    prompts_index_path = calculator_root / "coordination" / "prompts" / "index.yaml"
    prompts_received_dir = calculator_root / "coordination" / "prompts" / "received"

    print("== Calculator Engine Blueprint Directive Sync ==")

    if not blueprint_config_path.exists():
        print(f"[FAIL] Missing config: {blueprint_config_path}")
        return 1

    config = _load_yaml(blueprint_config_path)
    blueprint_source = config.get("blueprint_source") or {}

    blueprint_root = Path(
        os.environ.get("BLUEPRINT_LOCAL_PATH_OVERRIDE")
        or str(blueprint_source.get("local_path", "")).strip()
    )
    if not blueprint_root.exists():
        print(f"[FAIL] Blueprint local path does not exist: {blueprint_root}")
        return 2

    module_index_rel = str(blueprint_source.get("module_directives_index", "")).strip()
    if not module_index_rel:
        print("[FAIL] blueprint_source.module_directives_index is missing")
        return 3

    module_index_path = blueprint_root / module_index_rel
    if not module_index_path.exists():
        print(f"[FAIL] Missing module directives index: {module_index_path}")
        return 4

    module_index = _load_yaml(module_index_path)
    directives = _extract_directives(module_index)
    if not directives:
        print("[WARN] No directive entries found in module index.")
        return 0

    local_index = _load_yaml(prompts_index_path)
    prompts = local_index.get("prompts")
    if not isinstance(prompts, list):
        prompts = []
        local_index["prompts"] = prompts

    known_ids: set[str] = set()
    for item in prompts:
        if not isinstance(item, dict):
            continue
        for key in ("prompt_id", "directive_id"):
            value = str(item.get(key, "")).strip()
            if value:
                known_ids.add(value)

    prompts_received_dir.mkdir(parents=True, exist_ok=True)

    imported: list[str] = []
    missing_sources: list[str] = []

    for directive in directives:
        directive_id = _directive_id(directive)
        source_file_raw = _directive_file(directive)

        if not directive_id:
            print("[WARN] Skipping active directive without directive_id/prompt_id")
            continue

        if not _is_active(directive):
            print(f"[SKIP] Not active: {directive_id}")
            continue

        if directive_id in known_ids:
            print(f"[SKIP] Already imported: {directive_id}")
            continue

        if not source_file_raw:
            print(f"[WARN] Skipping active directive without file: {directive_id}")
            continue

        source_path = Path(source_file_raw)
        if not source_path.is_absolute():
            source_path = blueprint_root / source_path

        if not source_path.exists():
            missing_sources.append(f"{directive_id} -> {source_path}")
            continue

        local_target = prompts_received_dir / source_path.name
        if not local_target.exists():
            shutil.copy2(source_path, local_target)

        local_file_rel = local_target.relative_to(calculator_root)
        prompts.append(
            _build_prompt_entry(
                directive=directive,
                local_file=local_file_rel,
            )
        )
        known_ids.add(directive_id)
        imported.append(directive_id)

    _write_yaml(prompts_index_path, local_index)

    if missing_sources:
        print("[FAIL] Missing directive source files:")
        for item in missing_sources:
            print(f"  - {item}")
        return 6

    if imported:
        print("Imported active directives:")
        for directive_id in imported:
            print(f"  - {directive_id}")
    else:
        print("No new active directives imported.")

    print("Blueprint directive sync result: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

## `support/tests/unit/test_blueprint_coordination.py`

- sha256: `5b4e1b2669760ac65ba9fc5812b32bec1d658b02d91598fc27e580fb16af4778`
- bytes: `1827`

```python
from __future__ import annotations

from pathlib import Path

import yaml


def test_blueprint_source_yaml_exists_and_has_required_keys() -> None:
    path = Path("coordination/blueprint_source.yaml")
    assert path.exists(), "coordination/blueprint_source.yaml is missing"

    payload = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    source = payload.get("blueprint_source") or {}

    assert source["repo_url"]
    assert source["local_path"]
    assert source["branch"] == "main"
    assert source["global_policy_root"]
    assert source["standards_root"]
    assert source["global_directives_index"]
    assert source["module_directives_index"]
    assert source["module_id"] == "calculator_engine"


def test_blueprint_self_check_script_exists() -> None:
    path = Path("scripts/check_blueprint_instructions.py")
    assert path.exists(), "Blueprint self-check script is missing"


def test_makefile_contains_blueprint_targets() -> None:
    content = Path("Makefile").read_text(encoding="utf-8")

    assert "blueprint-pull:" in content
    assert "blueprint-check:" in content
    assert "coordination-check:" in content
    assert "blueprint-sync-directives:" in content


def test_coordination_status_mentions_blueprint_pull_and_check() -> None:
    content = Path("coordination/status/current_status.md").read_text(encoding="utf-8").lower()

    assert "blueprint pull" in content
    assert "global policy" in content
    assert "standards" in content
    assert "calculator-specific directives" in content or "calculator-specific directive" in content
    assert "directive" in content


def test_coordination_report_index_mentions_blueprint_pull_self_check() -> None:
    content = Path("coordination/reports/index.yaml").read_text(encoding="utf-8")
    assert "blueprint-pull-self-check" in content
```

## `support/tests/unit/test_blueprint_sync_directives.py`

- sha256: `f4932b627ea9dbe92c4db207cefc868081b9c003eefe088bfe8d543671404a34`
- bytes: `4906`

```python
from __future__ import annotations

from pathlib import Path
import importlib.util

import yaml


SCRIPT_PATH = Path("scripts/sync_blueprint_directives.py").resolve()


def _load_module():
    spec = importlib.util.spec_from_file_location(
        "sync_blueprint_directives",
        SCRIPT_PATH,
    )
    assert spec is not None
    assert spec.loader is not None

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_blueprint_sync_script_exists() -> None:
    assert SCRIPT_PATH.exists()


def test_makefile_contains_blueprint_sync_directives_target() -> None:
    content = Path("Makefile").read_text(encoding="utf-8")
    assert "blueprint-sync-directives:" in content


def test_sync_blueprint_directives_imports_only_missing_active_directives(
    tmp_path,
    monkeypatch,
) -> None:
    calculator_root = tmp_path / "calculator"
    blueprint_root = tmp_path / "blueprint"

    (calculator_root / "coordination" / "prompts" / "received").mkdir(parents=True)
    (calculator_root / "coordination" / "prompts").mkdir(parents=True, exist_ok=True)

    (blueprint_root / "coordination" / "directives" / "modules" / "calculator_engine").mkdir(
        parents=True
    )

    directive_id = (
        "2026-06-03__calculator_engine__directive__final-coordination-checkpoint-and-pause-v1"
    )
    directive_filename = (
        "2026-06-03__calculator_engine__directive__final-coordination-checkpoint-and-pause-v1.md"
    )
    directive_rel_path = (
        "coordination/directives/modules/calculator_engine/" + directive_filename
    )

    (calculator_root / "coordination" / "blueprint_source.yaml").write_text(
        yaml.safe_dump(
            {
                "blueprint_source": {
                    "repo_url": "git@github.com:Kovalchuk-PrintMaster/Forprint_System_Blueprint.git",
                    "local_path": str(blueprint_root),
                    "branch": "main",
                    "global_policy_root": "coordination/global_policy",
                    "standards_root": "coordination/standards",
                    "global_directives_index": "coordination/directives/global/index.yaml",
                    "module_directives_index": "coordination/directives/modules/calculator_engine/index.yaml",
                    "module_id": "calculator_engine",
                    "status": "active",
                    "self_check_mode": "manual_first",
                }
            },
            sort_keys=False,
            allow_unicode=True,
        ),
        encoding="utf-8",
    )

    (calculator_root / "coordination" / "prompts" / "index.yaml").write_text(
        yaml.safe_dump({"prompts": []}, sort_keys=False, allow_unicode=True),
        encoding="utf-8",
    )

    (blueprint_root / directive_rel_path).write_text(
        "# Final coordination checkpoint and pause\n",
        encoding="utf-8",
    )

    (blueprint_root / "coordination" / "directives" / "modules" / "calculator_engine" / "index.yaml").write_text(
        yaml.safe_dump(
            {
                "module_directives": {
                    "version": "0.1",
                    "module_id": "calculator_engine",
                    "source_module": "forprint_system_blueprint",
                    "description": "Test directives for calculator engine.",
                    "active": [
                        {
                            "directive_id": directive_id,
                            "status": "active",
                            "priority": "p0",
                            "created_at": "2026-06-03",
                            "file": directive_rel_path,
                            "related_phase": "coordination_pause",
                        }
                    ],
                    "archived": [],
                }
            },
            sort_keys=False,
            allow_unicode=True,
        ),
        encoding="utf-8",
    )

    module = _load_module()
    monkeypatch.setenv("CALCULATOR_ROOT", str(calculator_root))

    result = module.main()
    assert result == 0

    imported_file = (
        calculator_root / "coordination" / "prompts" / "received" / directive_filename
    )
    assert imported_file.exists()

    prompts_index = yaml.safe_load(
        (calculator_root / "coordination" / "prompts" / "index.yaml").read_text(
            encoding="utf-8"
        )
    )
    prompts = prompts_index["prompts"]
    assert len(prompts) == 1
    assert prompts[0]["prompt_id"] == directive_id
    assert prompts[0]["directive_id"] == directive_id

    result_second = module.main()
    assert result_second == 0

    prompts_index_second = yaml.safe_load(
        (calculator_root / "coordination" / "prompts" / "index.yaml").read_text(
            encoding="utf-8"
        )
    )
    prompts_second = prompts_index_second["prompts"]
    assert len(prompts_second) == 1
```

## `support/tests/unit/test_boundary_docs.py`

- sha256: `eaab3f823bc9f252abed7b68da60441d00047a84333c9d661ede21f4378db755`
- bytes: `1485`

```python
from __future__ import annotations

from pathlib import Path


def test_calculator_engine_boundaries_doc_contains_required_markers() -> None:
	path = Path("docs/project_config/Calculator_Engine_Boundaries.md")
	assert path.exists(), "Boundary doc is missing."

	content = path.read_text(encoding="utf-8").lower()

	assert "projection" in content
	assert "cache" in content
	assert "snapshot" in content
	assert "development-only" in content
	assert "not:" in content or "does not own" in content
	assert "material_consumption_estimate" in content
	assert "warehouse reservation" in content
	assert "canonical_truth" in content
	assert "global_registry" in content
	assert "library_replacement" in content
	assert "projection safeguard policy" in content
	assert "calculation result projections" in content
	assert "human_report" in content
	assert "external_report" in content
	assert "explicit_price_breakdown" in content
	assert "gateway replacement" in content
	assert "scenario" in content or "projection safeguard policy" in content


def test_calculation_scenario_coverage_doc_exists_and_has_required_markers() -> None:
    path = Path("docs/architecture/calculation_scenario_coverage.md")
    assert path.exists(), "Scenario coverage doc is missing."

    content = path.read_text(encoding="utf-8").lower()

    assert "scenario coverage" in content
    assert "local catalog" in content
    assert "non-canonical" in content
    assert "preview/submit/report parity" in content
```
