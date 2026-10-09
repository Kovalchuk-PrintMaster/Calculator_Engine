# Calculator Engine L0 — P08-G Semantic Packet v0.2

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-G legacy_alembic_db_operator_and_migration_tooling`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Alembic execution performed: `false`
- DB access performed: `false`
- SQL execution performed: `false`
- Operator utility execution performed: `false`
- Canonical mutation performed: `false`
- Primary files: **11**
- Supporting files: **6**

## Surface summary

```json
{
  "shape_counts": {
    "ALEMBIC_CONFIG": 1,
    "ALEMBIC_ENV": 1,
    "ALEMBIC_REVISION": 6,
    "DB_OPERATOR_UTILITY": 2,
    "OTHER_DB_TOOLING": 1
  },
  "alembic_graph": {
    "revision_count": 6,
    "revisions": [
      "20251109_0001",
      "20251111_0002",
      "20251111_0003",
      "20251111_0004",
      "20251111_0005",
      "20251111_0006"
    ],
    "edge_count": 6,
    "edges": [
      [
        "20251109_0001",
        "20251111_0003"
      ],
      [
        "20251111_0002",
        "20251111_0004"
      ],
      [
        "20251111_0003",
        "20251111_0002"
      ],
      [
        "20251111_0003",
        "20251111_0005"
      ],
      [
        "20251111_0004",
        "20251111_0006"
      ],
      [
        "20251111_0005",
        "20251111_0006"
      ]
    ],
    "roots": [
      "20251109_0001"
    ],
    "leaves": [
      "20251111_0006"
    ],
    "branch_points": [
      "20251111_0003"
    ],
    "merge_points": [
      "20251111_0006"
    ],
    "dangling_dependencies": []
  },
  "alembic_operation_totals": {
    "add_column": 2,
    "create_index": 8,
    "create_table": 9,
    "create_unique_constraint": 2,
    "drop_column": 2,
    "drop_constraint": 2,
    "drop_index": 8,
    "drop_table": 9,
    "execute": 25
  },
  "operator_signal_totals": {
    "copy": 2,
    "create": 3,
    "delete": 7,
    "drop": 10,
    "dsn_token": 2,
    "execute": 25,
    "insert": 11,
    "pg_dump": 4,
    "pg_restore": 14,
    "psql": 10,
    "psycopg": 1,
    "select": 32,
    "sqlalchemy": 10,
    "subprocess": 14,
    "truncate": 6
  },
  "db_mutation_capable_file_count": 7,
  "db_mutation_capable_files": [
    "infra/db/alembic/versions/20251109_0001_init_materials.py",
    "infra/db/alembic/versions/20251111_0002_print_colors.py",
    "infra/db/alembic/versions/20251111_0003_catalog_core.py",
    "infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py",
    "infra/db/alembic/versions/20251111_0005_seed_basics.py",
    "support/db/db_dump_select.py",
    "support/db/db_restore.py"
  ],
  "destructive_or_rename_file_count": 6,
  "destructive_or_rename_files": [
    "infra/db/alembic/versions/20251109_0001_init_materials.py",
    "infra/db/alembic/versions/20251111_0002_print_colors.py",
    "infra/db/alembic/versions/20251111_0003_catalog_core.py",
    "infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py",
    "infra/db/alembic/versions/20251111_0005_seed_basics.py",
    "support/db/db_restore.py"
  ],
  "referenced_primary_file_count": 4,
  "referenced_primary_files": [
    "docs/db/migrations.md",
    "infra/db/alembic.ini",
    "support/db/db_dump_select.py",
    "support/db/db_restore.py"
  ],
  "unreferenced_primary_file_count": 7,
  "unreferenced_primary_files": [
    "infra/db/alembic/env.py",
    "infra/db/alembic/versions/20251109_0001_init_materials.py",
    "infra/db/alembic/versions/20251111_0002_print_colors.py",
    "infra/db/alembic/versions/20251111_0003_catalog_core.py",
    "infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py",
    "infra/db/alembic/versions/20251111_0005_seed_basics.py",
    "infra/db/alembic/versions/20251111_0006_merge_heads.py"
  ]
}
```

## Safety boundary

This packet uses only static source/AST analysis plus exact tracked reference search. It does not run Alembic, pg_dump/pg_restore/psql, DB helper scripts, SQL, Django or application imports.

## Semantic review questions

1. Which P08-G files form an Alembic migration lineage, which are config/env files, and which are operator DB utilities?
2. How many Alembic revisions exist, and is their revision graph linear, branched, merged, or incomplete?
3. What schema did the Alembic generation create or alter, especially the legacy materials table?
4. Does the Alembic env target SQLAlchemy Base.metadata from the P08-F generation?
5. Does Alembic import the obsolete SQLAlchemy Material model explicitly or only the shared Base metadata?
6. Does the Alembic materials schema match the current Django Material schema or the older SQLAlchemy Material contract?
7. Are any Alembic revisions still referenced by current runtime or only by migration/operator tooling?
8. Do support/db scripts perform read-only diagnostics, backups, restores, arbitrary SQL, destructive actions, or credential-bearing subprocess calls?
9. Which DB operator scripts are referenced from Makefile/docs/CI and therefore remain supported operator surfaces?
10. Do operator scripts default to production-like connection settings or require explicit paths/DSNs/confirmation?
11. Do backup/restore tools expose passwords/DSNs in process arguments, output, temp files, or logs?
12. Do any operator scripts mutate schema/data without an explicit confirmation/dry-run boundary?
13. Do docs/Makefile still describe Alembic as current migration authority after Django migrations became the managed schema lineage?
14. Can SQLAlchemy Base/Material/session be safely retired after reconciling Alembic/operator dependencies?
15. Should the live legacy /materials route keep SQLAlchemy engine.py alive after the migration generation is classified?
16. Does P08-G establish any business authority, or only historical schema/operator substrate?
17. Which files are CURRENT_USEFUL / HISTORICAL_CONTEXT / SUPERSEDED / CONTRADICTS / CANDIDATE_RETIREMENT / UNCERTAIN?
18. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after P08-G reconciliation?

## Primary file summaries

### `docs/db/migrations.md`

- shape: `OTHER_DB_TOOLING`
- functions: `[]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `null`
- operator_signals: `{}`
- guard_signals: `{}`
- exact_reference_hit_count: **3**

Reference hits:

```json
[
  {
    "needle": "docs/db/migrations.md",
    "hit": "docs/db/README.md:11:- Вести версії у `db/migrations/` і документувати зміни у `docs/db/migrations.md`."
  },
  {
    "needle": "migrations.md",
    "hit": "docs/README.md:26:  - [Міграції (Alembic)](db/migrations.md)"
  },
  {
    "needle": "migrations.md",
    "hit": "docs/db/README.md:11:- Вести версії у `db/migrations/` і документувати зміни у `docs/db/migrations.md`."
  }
]
```

### `infra/db/alembic.ini`

- shape: `ALEMBIC_CONFIG`
- functions: `[]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `null`
- operator_signals: `{"psycopg": 1, "sqlalchemy": 3}`
- guard_signals: `{}`
- exact_reference_hit_count: **1**

Reference hits:

```json
[
  {
    "needle": "alembic.ini",
    "hit": "docs/db/migrations.md:15:- Тримати `alembic.ini` і `alembic/` (версії) в репозиторії"
  }
]
```

### `infra/db/alembic/env.py`

- shape: `ALEMBIC_ENV`
- functions: `["run_migrations_offline", "run_migrations_online"]`
- classes: `[]`
- direct_local_imports: `["apps/api/backend/calculator_engine/adapters/db/base.py", "settings/app_settings.py"]`
- alembic: `null`
- operator_signals: `{"sqlalchemy": 3, "dsn_token": 2}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251109_0001_init_materials.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251109_0001", "down_revision": null, "branch_labels": null, "depends_on": null, "operation_counts": {"create_table": 1, "drop_table": 1, "create_index": 1, "drop_index": 1}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{"sqlalchemy": 1}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251111_0002_print_colors.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251111_0002", "down_revision": "20251111_0003", "branch_labels": null, "depends_on": null, "operation_counts": {"create_table": 2, "drop_table": 2, "create_index": 3, "drop_index": 3, "execute": 2}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{"sqlalchemy": 1, "select": 8, "insert": 2, "execute": 2}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251111_0003_catalog_core.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251111_0003", "down_revision": "20251109_0001", "branch_labels": null, "depends_on": null, "operation_counts": {"create_table": 6, "drop_table": 6, "create_index": 4, "drop_index": 4, "create_unique_constraint": 2, "drop_constraint": 2, "execute": 4}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{"sqlalchemy": 1, "insert": 1, "drop": 1, "create": 1, "execute": 4}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251111_0004", "down_revision": "20251111_0002", "branch_labels": null, "depends_on": null, "operation_counts": {"add_column": 2, "drop_column": 2, "execute": 4}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{"sqlalchemy": 1, "drop": 2, "create": 1, "execute": 4}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251111_0005_seed_basics.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251111_0005", "down_revision": "20251111_0003", "branch_labels": null, "depends_on": null, "operation_counts": {"execute": 15}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{"select": 16, "insert": 8, "delete": 7, "execute": 15}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `infra/db/alembic/versions/20251111_0006_merge_heads.py`

- shape: `ALEMBIC_REVISION`
- functions: `["downgrade", "upgrade"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `{"revision": "20251111_0006", "down_revision": ["20251111_0004", "20251111_0005"], "branch_labels": null, "depends_on": null, "operation_counts": {}, "has_upgrade": true, "has_downgrade": true}`
- operator_signals: `{}`
- guard_signals: `{}`
- exact_reference_hit_count: **0**

Reference hits:

```json
[]
```

### `support/db/db_dump_select.py`

- shape: `DB_OPERATOR_UTILITY`
- functions: `["build_dc", "copy_dump_to_container", "count_rows", "count_rows_via_toc_listfile", "dc_exec_cat_from_container", "dc_exec_sh", "ensure_tmp_path", "extract_toc_lines", "list_public_tables", "main", "psql_at", "run", "table_has_data_in_dump", "validate_paths"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `null`
- operator_signals: `{"subprocess": 8, "pg_dump": 4, "pg_restore": 5, "psql": 3, "select": 2, "copy": 1}`
- guard_signals: `{"input(": 1}`
- exact_reference_hit_count: **2**

Reference hits:

```json
[
  {
    "needle": "db_dump_select.py",
    "hit": "Makefile:46:DB_DUMP_SEL    := $(TOOLS_DB_DIR)/db_dump_select.py"
  },
  {
    "needle": "db_dump_select.py",
    "hit": "docs/architecture/project_tree.md:40:│   │   ├── db_dump_select.py"
  }
]
```

### `support/db/db_restore.py`

- shape: `DB_OPERATOR_UTILITY`
- functions: `["ask", "ask_num", "ask_yes_no", "build_dc", "build_listfile_for_table_data", "build_target_args", "copy_dump_into_container", "count_rows_in_db", "count_rows_in_dump", "dbg", "dc_exec_sh", "find_table_data_toc_id", "human_size", "list_dump_tables_print", "list_dumps", "main", "parse_tables_and_data_flags", "pick_dump_interactive", "restore_data_selected", "restore_full_drop_schema", "restore_predata_selected", "run", "show_toc_first_lines", "sync_sequences_for_tables", "truncate_selected", "validate_paths", "warn_data_only_mode"]`
- classes: `[]`
- direct_local_imports: `[]`
- alembic: `null`
- operator_signals: `{"subprocess": 6, "pg_restore": 9, "psql": 7, "select": 6, "drop": 7, "truncate": 6, "create": 1, "copy": 1}`
- guard_signals: `{"input(": 4}`
- exact_reference_hit_count: **4**

Reference hits:

```json
[
  {
    "needle": "db_restore.py",
    "hit": "Makefile:47:DB_RESTORE     := $(TOOLS_DB_DIR)/db_restore.py"
  },
  {
    "needle": "db_restore.py",
    "hit": "docs/architecture/project_tree.md:41:│   │   └── db_restore.py"
  },
  {
    "needle": "db_restore.py",
    "hit": "support/db/db_dump_select.py:20:    - support/db/db_restore.py"
  },
  {
    "needle": "support/db/db_restore.py",
    "hit": "support/db/db_dump_select.py:20:    - support/db/db_restore.py"
  }
]
```

# Primary P08-G sources

## `docs/db/migrations.md`

- packet_role: `PRIMARY`
- sha256: `8881ca9c9d07e65abfb7b6385ff0dca1a4ab43139551cbcc792b563f50a6e2e3`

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

## `infra/db/alembic.ini`

- packet_role: `PRIMARY`
- sha256: `61d13171627a5979ef02cef997dcbfcace06daa7729cc2e82bf42aaa1d45ccf9`

```ini
[alembic]
script_location = alembic
sqlalchemy.url = postgresql+psycopg://calc_user:calc_pass@127.0.0.1:5432/calculator

[loggers]
keys = root,sqlalchemy,alembic

[handlers]
keys = console

[formatters]
keys = generic

[logger_root]
level = WARN
handlers = console

[logger_sqlalchemy]
level = WARN
handlers =
qualname = sqlalchemy.engine

[logger_alembic]
level = INFO
handlers = console
qualname = alembic

[handler_console]
class = StreamHandler
args = (sys.stderr,)

[formatter_generic]
format = %(levelname)-5.5s %(name)s %(message)s

```

## `infra/db/alembic/env.py`

- packet_role: `PRIMARY`
- sha256: `2eb10980c48e06e58934d0f731c312a5cff989090228d5a5da4fec90748740c2`

```python
"""Alembic environment: підключаємо metadata з нашого Base і DSN із settings."""

from __future__ import annotations

from logging.config import fileConfig

from alembic import context
from sqlalchemy import engine_from_config, pool

# 1) Конфіг Alembic з ini
config = context.config
fileConfig(config.config_file_name)

# 2) Підтягуємо metadata з нашого проекту
from calculator_engine.adapters.db.base import Base
from settings.app_settings import settings

target_metadata = Base.metadata


def run_migrations_offline() -> None:
    """Offline режим: генерувати SQL без реального конекту."""
    url = settings.postgres_dsn
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )
    with context.begin_transaction():
        context.run_migrations()


def run_migrations_online() -> None:
    """Online режим: реальний конект і виконання міграцій."""
    cfg = config.get_section(config.config_ini_section) or {}
    # Перекриваємо DSN з settings (щоб не плодити місця правди):
    cfg["sqlalchemy.url"] = settings.postgres_dsn

    connectable = engine_from_config(
        cfg, prefix="sqlalchemy.", poolclass=pool.NullPool, future=True
    )

    with connectable.connect() as connection:
        context.configure(connection=connection, target_metadata=target_metadata)
        with context.begin_transaction():
            context.run_migrations()


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()

```

## `infra/db/alembic/versions/20251109_0001_init_materials.py`

- packet_role: `PRIMARY`
- sha256: `92699bc14c65a6b6a3f5f9cf1f6abc061a29b949e194ad0a7afb6a07f72f0c2f`

```python
"""init materials

Створює таблицю materials.

"""

from __future__ import annotations

import sqlalchemy as sa
from alembic import op

# Ідентифікатори міграції
revision = "20251109_0001"
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_table(
        "materials",
        sa.Column("id", sa.Integer(), primary_key=True, autoincrement=True),
        sa.Column("code", sa.String(length=64), nullable=False, unique=True),
        sa.Column("name", sa.String(length=255), nullable=False),
        sa.Column("price_per_unit", sa.Numeric(10, 2), nullable=False),
        sa.Column("created_at", sa.DateTime(), nullable=False, server_default=sa.text("now()")),
        sa.Column("updated_at", sa.DateTime(), nullable=False, server_default=sa.text("now()")),
    )
    op.create_index("ix_materials_code", "materials", ["code"], unique=True)


def downgrade() -> None:
    op.drop_index("ix_materials_code", table_name="materials")
    op.drop_table("materials")

```

## `infra/db/alembic/versions/20251111_0002_print_colors.py`

- packet_role: `PRIMARY`
- sha256: `4a1ce078d2a5fdbcdf5799531fc68d3a1cc5329ffd7f17bbd0f54558a54e070e`

```python
import sqlalchemy as sa
from alembic import op

revision = "20251111_0002"
down_revision = "20251111_0003"  # ВАЖЛИВО: спираємось на 0003, бо там product_kinds
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        "print_color_schemes",
        sa.Column("id", sa.BigInteger, primary_key=True, autoincrement=True),
        sa.Column("code", sa.Text, nullable=False, unique=True),
        sa.Column("name_uk", sa.Text, nullable=False),
        sa.Column("name_ru", sa.Text, nullable=False),
        sa.Column("name_en", sa.Text, nullable=False),
        sa.Column("colors_front", sa.SmallInteger, nullable=False),
        sa.Column("colors_back", sa.SmallInteger, nullable=False),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )
    op.create_index("ix_print_color_schemes_code", "print_color_schemes", ["code"], unique=True)

    op.create_table(
        "product_kind_print_colors",
        sa.Column("product_kind_id", sa.Integer, nullable=False),
        sa.Column("color_scheme_id", sa.BigInteger, nullable=False),
        sa.ForeignKeyConstraint(["product_kind_id"], ["product_kinds.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(
            ["color_scheme_id"], ["print_color_schemes.id"], ondelete="CASCADE"
        ),
        sa.PrimaryKeyConstraint("product_kind_id", "color_scheme_id"),
    )
    op.create_index(
        "ix_product_kind_print_colors_kind",
        "product_kind_print_colors",
        ["product_kind_id"],
        unique=False,
    )
    op.create_index(
        "ix_product_kind_print_colors_scheme",
        "product_kind_print_colors",
        ["color_scheme_id"],
        unique=False,
    )

    # сиди схем
    op.execute("""
        INSERT INTO print_color_schemes (code, name_uk, name_ru, name_en, colors_front, colors_back)
        VALUES
          ('0_0', 'Без друку',              'Без печати',              'No print',               0, 0),
          ('1_0', '1+0 (лиць 1 колір)',     '1+0 (лицо 1 цвет)',       '1+0 (front 1 color)',    1, 0),
          ('1_1', '1+1',                    '1+1',                     '1+1',                    1, 1),
          ('2_0', '2+0',                    '2+0',                     '2+0',                    2, 0),
          ('2_2', '2+2',                    '2+2',                     '2+2',                    2, 2),
          ('4_0', '4+0 (CMYK одност.)',     '4+0 (CMYK одност.)',      '4+0 (CMYK simplex)',     4, 0),
          ('4_4', '4+4 (CMYK двост.)',      '4+4 (CMYK двуст.)',       '4+4 (CMYK duplex)',      4, 4)
        ON CONFLICT (code) DO NOTHING;
    """)

    # опціональний сид зв'язків (тільки якщо коди існують)
    op.execute("""
        WITH kinds AS (
            SELECT id, code FROM product_kinds
            WHERE code IN ('business_cards','flyers','brochures','stickers','posters')
        ),
        schemes AS (
            SELECT id, code FROM print_color_schemes
        ),
        pairs AS (
            SELECT k.id AS product_kind_id, s.id AS color_scheme_id
            FROM kinds k JOIN schemes s ON s.code IN ('4_0','4_4','1_0','1_1')
            WHERE k.code = 'business_cards'
            UNION ALL
            SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0','4_4') WHERE k.code = 'flyers'
            UNION ALL
            SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_4') WHERE k.code = 'brochures'
            UNION ALL
            SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0','1_0') WHERE k.code = 'stickers'
            UNION ALL
            SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0') WHERE k.code = 'posters'
        )
        INSERT INTO product_kind_print_colors(product_kind_id, color_scheme_id)
        SELECT DISTINCT product_kind_id, color_scheme_id FROM pairs
        ON CONFLICT DO NOTHING;
    """)


def downgrade():
    op.drop_index("ix_product_kind_print_colors_scheme", table_name="product_kind_print_colors")
    op.drop_index("ix_product_kind_print_colors_kind", table_name="product_kind_print_colors")
    op.drop_table("product_kind_print_colors")
    op.drop_index("ix_print_color_schemes_code", table_name="print_color_schemes")
    op.drop_table("print_color_schemes")

```

## `infra/db/alembic/versions/20251111_0003_catalog_core.py`

- packet_role: `PRIMARY`
- sha256: `0a14ed35597f720749f814e0df7314831ddad5a294595f4b9bff88fe89baa8bd`

```python
import sqlalchemy as sa
from alembic import op

revision = "20251111_0003"
down_revision = "20251109_0001"  # materials уже існує з 0001
branch_labels = None
depends_on = None


def upgrade():
    # product_kinds
    op.create_table(
        "product_kinds",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("code", sa.String(32), nullable=False),
        sa.Column("parent_id", sa.Integer, nullable=True),
        sa.Column("name_uk", sa.String(255), nullable=False),
        sa.Column("name_ru", sa.String(255), nullable=True),
        sa.Column("name_en", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("group_code", sa.Text, nullable=True),
        sa.ForeignKeyConstraint(["parent_id"], ["product_kinds.id"], ondelete="SET NULL"),
        sa.UniqueConstraint("code", name="uq_product_kinds_code"),
    )
    op.create_index("ix_product_kinds_parent", "product_kinds", ["parent_id"], unique=False)

    # product_kind_names
    op.create_table(
        "product_kind_names",
        sa.Column("id", sa.BigInteger, primary_key=True, autoincrement=True),
        sa.Column("product_kind_id", sa.BigInteger, nullable=False),
        sa.Column("lang", sa.String(8), nullable=False),
        sa.Column("name", sa.Text, nullable=False),
        sa.ForeignKeyConstraint(["product_kind_id"], ["product_kinds.id"], ondelete="CASCADE"),
        sa.UniqueConstraint(
            "product_kind_id", "lang", name="product_kind_names_product_kind_id_lang_key"
        ),
    )

    # sizes
    op.create_table(
        "sizes",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("kind_id", sa.Integer, nullable=True),
        sa.Column("width_mm", sa.Integer, nullable=False),
        sa.Column("height_mm", sa.Integer, nullable=False),
        sa.Column("label_uk", sa.String(255), nullable=False),
        sa.Column("label_ru", sa.String(255), nullable=True),
        sa.Column("label_en", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column("code", sa.Text, nullable=True),
        sa.Column("name_uk", sa.Text, nullable=True),
        sa.Column("name_ru", sa.Text, nullable=True),
        sa.Column("name_en", sa.Text, nullable=True),
        sa.Column("is_vertical", sa.Boolean, nullable=True),
        sa.ForeignKeyConstraint(["kind_id"], ["product_kinds.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_sizes_kind", "sizes", ["kind_id"], unique=False)
    op.create_index("ix_sizes_dims", "sizes", ["width_mm", "height_mm"], unique=False)
    op.create_unique_constraint(
        "uq_sizes_label_dim", "sizes", ["label_uk", "width_mm", "height_mm"]
    )
    op.execute(
        "CREATE UNIQUE INDEX IF NOT EXISTS ix_sizes_code ON sizes (code) WHERE code IS NOT NULL;"
    )
    op.execute(
        "ALTER TABLE sizes ADD CONSTRAINT ck_sizes_positive CHECK (width_mm > 0 AND height_mm > 0);"
    )

    # finishing_kinds
    op.create_table(
        "finishing_kinds",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("code", sa.String(64), nullable=False, unique=True),
        sa.Column("name_uk", sa.String(255), nullable=False),
        sa.Column("name_ru", sa.String(255), nullable=True),
        sa.Column("name_en", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
    )

    # finishing_options
    op.create_table(
        "finishing_options",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("kind_id", sa.Integer, nullable=True),
        sa.Column("code", sa.String(64), nullable=False),
        sa.Column("name_uk", sa.String(255), nullable=False),
        sa.Column("name_ru", sa.String(255), nullable=True),
        sa.Column("name_en", sa.String(255), nullable=True),
        sa.Column(
            "created_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.Column(
            "updated_at",
            sa.TIMESTAMP(timezone=False),
            server_default=sa.text("now()"),
            nullable=False,
        ),
        sa.ForeignKeyConstraint(["kind_id"], ["finishing_kinds.id"], ondelete="SET NULL"),
    )
    op.create_index("ix_finishing_options_kind", "finishing_options", ["kind_id"], unique=False)
    op.create_unique_constraint("uq_finishing_options_code", "finishing_options", ["code"])

    # material_aliases
    op.create_table(
        "material_aliases",
        sa.Column("id", sa.Integer, primary_key=True, autoincrement=True),
        sa.Column("material_id", sa.Integer, nullable=False),
        sa.Column("alias", sa.Text, nullable=False),
        sa.ForeignKeyConstraint(["material_id"], ["materials.id"], ondelete="CASCADE"),
        sa.UniqueConstraint("material_id", "alias", name="uq_material_alias"),
    )

    # сиди для finishing_kinds
    op.execute("""
        INSERT INTO finishing_kinds (code, name_uk, created_at, updated_at)
        VALUES ('lamination', 'Ламінування', now(), now()),
               ('uv',         'УФ-лак',      now(), now())
        ON CONFLICT (code) DO NOTHING;
    """)


def downgrade():
    op.drop_table("material_aliases")
    op.drop_index("ix_finishing_options_kind", table_name="finishing_options")
    op.drop_constraint("uq_finishing_options_code", "finishing_options", type_="unique")
    op.drop_table("finishing_options")
    op.drop_table("finishing_kinds")
    op.execute("DROP INDEX IF EXISTS ix_sizes_code;")
    op.drop_constraint("uq_sizes_label_dim", "sizes", type_="unique")
    op.drop_index("ix_sizes_dims", table_name="sizes")
    op.drop_index("ix_sizes_kind", table_name="sizes")
    op.drop_table("sizes")
    op.drop_table("product_kind_names")
    op.drop_index("ix_product_kinds_parent", table_name="product_kinds")
    op.drop_table("product_kinds")

```

## `infra/db/alembic/versions/20251111_0004_pk_fix_print_colors.py`

- packet_role: `PRIMARY`
- sha256: `f865382c035ac190720e27ffa90e21aa2a2b6a55707ffd8dc30e4354b598c7be`

```python
import sqlalchemy as sa
from alembic import op

revision = "20251111_0004"
down_revision = "20251111_0002"
branch_labels = None
depends_on = None


def upgrade():
    # зняти композитний PK
    op.execute(
        "ALTER TABLE product_kind_print_colors DROP CONSTRAINT product_kind_print_colors_pkey;"
    )
    # додати id та required
    op.add_column(
        "product_kind_print_colors",
        sa.Column("id", sa.BigInteger, primary_key=True, autoincrement=True),
    )
    op.add_column(
        "product_kind_print_colors",
        sa.Column("required", sa.Boolean, nullable=False, server_default=sa.text("FALSE")),
    )
    # забезпечити унікальність пари
    op.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS uq_product_kind_print_colors_pair
        ON product_kind_print_colors(product_kind_id, color_scheme_id);
    """)


def downgrade():
    op.execute("DROP INDEX IF EXISTS uq_product_kind_print_colors_pair;")
    op.drop_column("product_kind_print_colors", "required")
    op.drop_column("product_kind_print_colors", "id")
    op.execute("""
        ALTER TABLE product_kind_print_colors
        ADD PRIMARY KEY (product_kind_id, color_scheme_id);
    """)

```

## `infra/db/alembic/versions/20251111_0005_seed_basics.py`

- packet_role: `PRIMARY`
- sha256: `83b95ffdeff63af32244379c7b02e1aa5ae3dcf1e8d43e5ca5ee7c302abfb936`

```python
from alembic import op

revision = "20251111_0005"
down_revision = "20251111_0003"
branch_labels = None
depends_on = None


def upgrade():
    # --- print_color_schemes ---
    op.execute("""
    INSERT INTO print_color_schemes(code, name_uk, name_ru, name_en, colors_front, colors_back)
    VALUES
      ('0_0','Без друку','Без печати','No print',0,0),
      ('1_0','1+0 (лиць 1 колір)','1+0 (лицо 1 цвет)','1+0 (front 1 color)',1,0),
      ('1_1','1+1','1+1','1+1',1,1),
      ('2_0','2+0','2+0','2+0',2,0),
      ('2_2','2+2','2+2','2+2',2,2),
      ('4_0','4+0 (CMYK одност.)','4+0 (CMYK одност.)','4+0 (CMYK simplex)',4,0),
      ('4_4','4+4 (CMYK двост.)','4+4 (CMYK двуст.)','4+4 (CMYK duplex)',4,4)
    ON CONFLICT (code) DO NOTHING;
    """)

    # --- finishing_kinds / finishing_options (базові) ---
    op.execute("""
    INSERT INTO finishing_kinds(code, name_uk) VALUES
      ('lamination','Ламінування'),
      ('uv','УФ-лак')
    ON CONFLICT (code) DO NOTHING;
    """)

    op.execute("""
    WITH kinds AS (
      SELECT id, code FROM finishing_kinds
    )
    INSERT INTO finishing_options(kind_id, code, name_uk, created_at, updated_at)
    SELECT k.id, v.code, v.name_uk, now(), now()
    FROM (VALUES
      ('lamination','lam_gloss','Ламінування глянець'),
      ('lamination','lam_matte','Ламінування матове'),
      ('uv','uv_spot','УФ-лак вибірковий')
    ) AS v(kind_code, code, name_uk)
    JOIN kinds k ON k.code = v.kind_code
    ON CONFLICT (code) DO NOTHING;
    """)

    # --- product_kinds (мінімальний набір) ---
    op.execute("""
    INSERT INTO product_kinds(code, name_uk, name_ru, name_en, created_at, updated_at, group_code)
    VALUES
      ('business_cards','Візитки','Визитки','Business cards', now(), now(), 'print/smb'),
      ('flyers','Флаєри','Флаеры','Flyers', now(), now(), 'print/promo'),
      ('brochures','Брошури','Брошюры','Brochures', now(), now(), 'print/promo'),
      ('stickers','Наліпки','Наклейки','Stickers', now(), now(), 'print/sign'),
      ('posters','Постери','Плакаты','Posters', now(), now(), 'print/large')
    ON CONFLICT (code) DO NOTHING;
    """)

    # локалізовані назви (опційно)
    op.execute("""
    WITH pk AS (SELECT id, code FROM product_kinds)
    INSERT INTO product_kind_names(product_kind_id, lang, name)
    SELECT pk.id, v.lang, v.name
    FROM (VALUES
      ('business_cards','uk','Візитки'),
      ('business_cards','ru','Визитки'),
      ('business_cards','en','Business cards'),
      ('flyers','uk','Флаєри'),
      ('flyers','ru','Флаеры'),
      ('flyers','en','Flyers'),
      ('brochures','uk','Брошури'),
      ('brochures','ru','Брошюры'),
      ('brochures','en','Brochures'),
      ('stickers','uk','Наліпки'),
      ('stickers','ru','Наклейки'),
      ('stickers','en','Stickers'),
      ('posters','uk','Постери'),
      ('posters','ru','Плакаты'),
      ('posters','en','Posters')
    ) AS v(code, lang, name)
    JOIN pk ON pk.code = v.code
    ON CONFLICT (product_kind_id, lang) DO NOTHING;
    """)

    # --- sizes (по одному-два типові розміри) ---
    op.execute("""
    WITH pk AS (SELECT id, code FROM product_kinds)
    INSERT INTO sizes(kind_id, width_mm, height_mm, label_uk, label_ru, label_en,
                      created_at, updated_at, code, name_uk, name_ru, name_en, is_vertical)
    SELECT pk.id, v.w, v.h, v.label_uk, v.label_ru, v.label_en,
           now(), now(), v.code, v.name_uk, v.name_ru, v.name_en, v.is_vertical
    FROM (VALUES
      -- візитка 90x50
      ('business_cards', 90, 50, '90×50 мм', '90×50 мм', '90×50 mm', 'bc_90x50',
         '90×50 мм', '90×50 мм', '90×50 mm', TRUE),
      -- флаєр A6 105x148
      ('flyers', 105, 148, 'A6 (105×148 мм)', 'A6 (105×148 мм)', 'A6 (105×148 mm)', 'fly_a6',
         'A6', 'A6', 'A6', TRUE),
      -- постер A3 297x420
      ('posters', 297, 420, 'A3 (297×420 мм)', 'A3 (297×420 мм)', 'A3 (297×420 mm)', 'pos_a3',
         'A3', 'A3', 'A3', TRUE)
    ) AS v(kind_code, w, h, label_uk, label_ru, label_en, code, name_uk, name_ru, name_en, is_vertical)
    LEFT JOIN pk ON pk.code = v.kind_code
    ON CONFLICT (label_uk, width_mm, height_mm) DO NOTHING;
    """)

    # --- product_kind_print_colors (дозволені схеми) ---
    op.execute("""
    WITH kinds AS (SELECT id, code FROM product_kinds),
         schemes AS (SELECT id, code FROM print_color_schemes),
         pairs AS (
           SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0','4_4','1_0','1_1') WHERE k.code='business_cards'
           UNION ALL
           SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0','4_4') WHERE k.code='flyers'
           UNION ALL
           SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_4') WHERE k.code='brochures'
           UNION ALL
           SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0','1_0') WHERE k.code='stickers'
           UNION ALL
           SELECT k.id, s.id FROM kinds k JOIN schemes s ON s.code IN ('4_0') WHERE k.code='posters'
         )
    INSERT INTO product_kind_print_colors(product_kind_id, color_scheme_id)
    SELECT DISTINCT * FROM pairs
    ON CONFLICT DO NOTHING;
    """)

    # --- materials (мінімум, щоб адмінка відкривалась) ---
    op.execute("""
    INSERT INTO materials(code, name, price_per_unit, created_at, updated_at)
    VALUES
      ('paper_coated_250','Папір крейдований 250', 0.50, now(), now()),
      ('paper_coated_350','Папір крейдований 350', 0.75, now(), now())
    ON CONFLICT (code) DO NOTHING;
    """)


def downgrade():
    # тільки чистимо введені сид-дані (схеми/зв'язки/довідники залишаємо якщо вже використовуються)
    op.execute(
        "DELETE FROM product_kind_print_colors WHERE product_kind_id IN (SELECT id FROM product_kinds WHERE code IN ('business_cards','flyers','brochures','stickers','posters'));"
    )
    op.execute("DELETE FROM sizes WHERE code IN ('bc_90x50','fly_a6','pos_a3');")
    op.execute(
        "DELETE FROM product_kind_names WHERE product_kind_id IN (SELECT id FROM product_kinds WHERE code IN ('business_cards','flyers','brochures','stickers','posters'));"
    )
    op.execute(
        "DELETE FROM product_kinds WHERE code IN ('business_cards','flyers','brochures','stickers','posters');"
    )
    op.execute("DELETE FROM finishing_options WHERE code IN ('lam_gloss','lam_matte','uv_spot');")
    op.execute("DELETE FROM finishing_kinds WHERE code IN ('lamination','uv');")
    op.execute("DELETE FROM materials WHERE code IN ('paper_coated_250','paper_coated_350');")
    # print_color_schemes залишаємо (можуть уже використовуватись іншими зв’язками)

```

## `infra/db/alembic/versions/20251111_0006_merge_heads.py`

- packet_role: `PRIMARY`
- sha256: `7ea34525731d34f09f982772a395371b25bb41eae48f770cb544cc9f6379d63b`

```python
"""merge heads after fixing duplicate"""

# НОВИЙ id ревізії (унікальний)
revision = "20251111_0006"
# СЮДИ впиши саме ті два head-и, що показує `alembic heads -v` після кроку 1.
# Судячи з твоїх логів — це "20251111_0002" і "20251111_0005".
down_revision = ("20251111_0004", "20251111_0005")
branch_labels = None
depends_on = None


def upgrade():
    pass


def downgrade():
    pass

```

## `support/db/db_dump_select.py`

- packet_role: `PRIMARY`
- sha256: `a416d5ebc8c883e4af9e911da26460fdec2a7358319ce8e59c8050c39f6e7fec`

```python
# python app/support/db/db_dump_select.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
📄 Назва: db_dump_select.py

🧠 Призначення:
    Інтерактивно створює селективний PostgreSQL dump для вибраних таблиць public
    через Docker Compose і одразу перевіряє, що TABLE DATA реально потрапили в dump.

🔗 Залежності:
    Потрібні:
    - Docker / Docker Compose
    - контейнер postgres із compose-файла infra/docker/docker-compose.yml
    - файл конфігурації ../config/.env
    - PostgreSQL утиліти всередині контейнера: psql, pg_dump, pg_restore

    Результат використовують:
    - support/db/db_restore.py
    - ручне резервне копіювання довідників

🗂 Шляхи/налаштування:
    - APP_DIR            = .../calculator_engine/app
    - PROJECT_ROOT       = .../calculator_engine
    - COMPOSE_FILE       = APP_DIR/infra/docker/docker-compose.yml
    - ENV_FILE           = PROJECT_ROOT/config/.env
    - BACKUP_DIR         = PROJECT_ROOT/data/backups

🔍 Аудит і рекомендації:
    - Скрипт не залежить від поточної робочої директорії.
    - Усі дампи складаються в єдину теку ../data/backups.
    - Якщо DEBUG=1, друкує всі docker/psql/pg_dump команди.

✅ Актуальність:
    Працює з Python 3.11+.

📦 Пропозиція:
    Наступним кроком можна винести ці самі шляхи в єдиний config paths-модуль,
    але для поточного етапу самодостатній варіант надійніший.

▶️ Приклади запуску:
    - python app/support/db/db_dump_select.py
    - DEBUG=1 python app/support/db/db_dump_select.py
"""

from __future__ import annotations

import os
import re
import shlex
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# ============================================================================
# Базові шляхи проєкту
# ============================================================================

SCRIPT_FILE = Path(__file__).resolve()
APP_DIR = SCRIPT_FILE.parents[2]  # .../calculator_engine/app
PROJECT_ROOT = APP_DIR.parent  # .../calculator_engine
COMPOSE_FILE = APP_DIR / "infra" / "docker" / "docker-compose.yml"
ENV_FILE = PROJECT_ROOT / "config" / ".env"
BACKUP_DIR = PROJECT_ROOT / "data" / "backups"

PG_SERVICE = "postgres"
PG_SHELL = ["sh", "-lc"]
DEBUG = os.environ.get("DEBUG") == "1"


# ============================================================================
# Допоміжні функції
# ============================================================================


def validate_paths() -> None:
    """Перевіряє наявність ключових файлів і каталогів."""
    if not COMPOSE_FILE.is_file():
        print(f"❌ Не знайдено compose-файл: {COMPOSE_FILE}")
        sys.exit(1)

    if not ENV_FILE.is_file():
        print(f"❌ Не знайдено env-файл: {ENV_FILE}")
        sys.exit(1)

    BACKUP_DIR.mkdir(parents=True, exist_ok=True)


def build_dc() -> list[str]:
    """Повертає базову docker compose команду."""
    return [
        "docker",
        "compose",
        "-f",
        str(COMPOSE_FILE),
        "--env-file",
        str(ENV_FILE),
    ]


def run(
    cmd: list[str],
    *,
    stdin: bytes | None = None,
    capture: bool = False,
    check: bool = True,
) -> subprocess.CompletedProcess:
    """Виконує shell-команду.

    Args:
        cmd: Команда як список аргументів.
        stdin: Вхідні байти для процесу.
        capture: Чи збирати stdout/stderr.
        check: Чи кидати виняток при ненульовому коді завершення.

    Returns:
        subprocess.CompletedProcess

    Raises:
        subprocess.CalledProcessError: Якщо check=True і код завершення не 0.
    """
    if DEBUG:
        print("+ " + " ".join(shlex.quote(x) for x in cmd), file=sys.stderr)

    cp = subprocess.run(
        cmd,
        input=stdin,
        capture_output=capture,
        text=False,
    )

    if check and cp.returncode != 0:
        raise subprocess.CalledProcessError(
            cp.returncode,
            cmd,
            output=cp.stdout if capture else None,
            stderr=cp.stderr if capture else None,
        )
    return cp


def dc_exec_sh(
    script: str,
    *,
    capture: bool = False,
    check: bool = True,
    stdin: bytes | None = None,
) -> subprocess.CompletedProcess:
    """Виконує shell-команду всередині postgres-контейнера."""
    args = build_dc() + ["exec", "-T", PG_SERVICE] + PG_SHELL + [script]
    return run(args, stdin=stdin, capture=capture, check=check)


def dc_exec_cat_from_container(path_inside: str, host_path: Path) -> None:
    """Копіює файл з контейнера на хост через stdout."""
    cp = dc_exec_sh(f'cat "{path_inside}"', capture=True, check=True)
    host_path.write_bytes(cp.stdout)


def psql_at(query: str) -> str:
    """Виконує SQL і повертає plain-text результат без форматування."""
    cp = dc_exec_sh(
        (
            'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" '
            '-d "$POSTGRES_DB" -Atc ' + shlex.quote(query)
        ),
        capture=True,
        check=True,
    )
    return (cp.stdout or b"").decode("utf-8", "replace").strip()


def list_public_tables() -> list[str]:
    """Повертає список таблиць зі schema public."""
    rows = psql_at(
        "SELECT tablename FROM pg_catalog.pg_tables " "WHERE schemaname='public' ORDER BY 1"
    )
    if not rows:
        return []
    return [row for row in rows.splitlines() if row.strip()]


def count_rows(table: str) -> int:
    """Рахує кількість рядків у таблиці public.<table>."""
    out = psql_at(f"SELECT count(*) FROM public.{table}")
    try:
        return int(out)
    except Exception:
        return -1


def ensure_tmp_path() -> str:
    """Генерує унікальний шлях tmp dump всередині контейнера."""
    ts = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"/tmp/sel_{ts}.dump"


def copy_dump_to_container(tmp_inside: str, tables: list[str]) -> None:
    """Створює custom dump у контейнері для вказаних таблиць."""
    tflags = " ".join(f"-t public.{table}" for table in tables)
    script = (
        "set -e; "
        "pg_dump --enable-row-security "
        '-U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        f'-F c -Z 6 {tflags} -f "{tmp_inside}"'
    )
    dc_exec_sh(script, check=True)


def extract_toc_lines(tmp_inside: str) -> str:
    """Повертає TOC custom dump як текст."""
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)
    return (cp.stdout or b"").decode("utf-8", "replace")


def table_has_data_in_dump(toc_text: str, table: str) -> tuple[bool, int | None]:
    """Шукає TABLE DATA entry для public.<table> у TOC.

    Returns:
        (has_data, toc_id)
    """
    pattern = re.compile(
        rf"^(\d+);.*TABLE DATA\s+public\s+{re.escape(table)}\b",
        re.M,
    )
    match = pattern.search(toc_text)
    if not match:
        return False, None
    return True, int(match.group(1))


def count_rows_via_toc_listfile(tmp_inside: str, toc_id: int) -> int:
    """Рахує рядки в конкретному TABLE DATA через pg_restore -L."""
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)
    toc_lines = (cp.stdout or b"").decode("utf-8", "replace").splitlines()

    selected = "\n".join(line for line in toc_lines if line.startswith(f"{toc_id};"))
    if not selected:
        return 0

    listfile = f"/tmp/_list_{toc_id}.txt"
    dc_exec_sh(f'cat > "{listfile}"', stdin=selected.encode("utf-8"), check=True)

    cp2 = dc_exec_sh(
        f'pg_restore -a -L "{listfile}" -f - "{tmp_inside}"',
        capture=True,
        check=True,
    )
    text = (cp2.stdout or b"").decode("utf-8", "replace")

    in_copy = False
    rows = 0
    for line in text.splitlines():
        if not in_copy and line.startswith("COPY ") and " FROM stdin;" in line:
            in_copy = True
            continue
        if in_copy:
            if line == r"\.":
                break
            if line != "":
                rows += 1
    return rows


# ============================================================================
# Основна логіка
# ============================================================================


def main() -> int:
    """Головна точка входу скрипта."""
    validate_paths()

    tables = list_public_tables()
    print("Зчитую список таблиць з public...")

    if not tables:
        print(
            "  (нема таблиць у public — можливо, БД порожня або ви відновили тільки частину стану)."
        )
        return 1

    for index, table in enumerate(tables, 1):
        print(f" {index:2d}. {table}")
    print()

    selection = input(
        "Введи номери таблиць (напр. 1 3 5 або 1,3,5; або * / all для всіх): "
    ).strip()

    if selection.lower() in ("*", "all"):
        chosen = tables[:]
    else:
        selection = selection.replace(",", " ")
        numbers = [item for item in selection.split() if item.isdigit()]
        indexes = [int(item) for item in numbers if 1 <= int(item) <= len(tables)]
        if not indexes:
            print("❌ Нічого не вибрано — перервано.")
            return 1
        chosen = [tables[i - 1] for i in indexes]

    print("\n📊 Попередній стан (у БД перед дампом):")
    before_counts: dict[str, int] = {}
    for table in chosen:
        count = count_rows(table)
        before_counts[table] = count
        count_text = count if count >= 0 else "ERR"
        print(f"  - public.{table} : {count_text} рядків")

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    tmp_inside = ensure_tmp_path()

    short_name = "+".join(chosen)
    if len(short_name) > 60:
        short_name = short_name[:60]

    host_file = BACKUP_DIR / f"db_SEL_{short_name}_{timestamp}.dump"

    print(f"\n➡️  Дампую: {' '.join(chosen)} -> {host_file}")
    try:
        copy_dump_to_container(tmp_inside, chosen)
    except subprocess.CalledProcessError as exc:
        print("❌ Помилка під час pg_dump. Перевірте лог/права.")
        if DEBUG and exc.stderr:
            sys.stderr.write(exc.stderr.decode("utf-8", "replace"))
        return 2

    dc_exec_cat_from_container(tmp_inside, host_file)
    print(f"✅ Створено: {host_file}")

    print("\n🔎 Перевіряю вміст дампа…")
    toc_text = extract_toc_lines(tmp_inside)

    print(
        "\n{:<30} | {:>12} | {:>10} | {:>14}".format(
            "Таблиця",
            "Було(БД)",
            "DATA в dump",
            "Рядків у dump*",
        )
    )
    print("{:<30}-+-{:>12}-+-{:>10}-+-{:>14}".format("-" * 28, "-" * 12, "-" * 10, "-" * 14))

    suspect = False
    total_before = 0
    total_dump = 0

    for table in chosen:
        before = before_counts.get(table, -1)
        if before > 0:
            total_before += before

        has_data, toc_id = table_has_data_in_dump(toc_text, table)

        dump_rows = 0
        if has_data and toc_id:
            try:
                dump_rows = count_rows_via_toc_listfile(tmp_inside, toc_id)
            except subprocess.CalledProcessError:
                dump_rows = 0

        total_dump += dump_rows

        print(
            "{:<30} | {:>12} | {:>10} | {:>14}".format(
                f"public.{table}",
                before if before >= 0 else "ERR",
                "yes" if has_data else "no",
                dump_rows,
            )
        )

    if total_before > 0 and total_dump == 0:
        suspect = True
        print(
            "  \x1b[31m⚠️  ПОПЕРЕДЖЕННЯ: у БД були рядки, а в дампі пораховано 0. Перевірте RLS/права.\x1b[0m"
        )

    print("* Рядки у dump — за селективним екстрагуванням конкретних TABLE DATA (TOC -L).")

    if suspect:
        suspect_path = host_file.with_name(host_file.stem + "_SUSPECT" + host_file.suffix)
        try:
            host_file.rename(suspect_path)
            print(f"\n🏁 Готово: {suspect_path}")
        except Exception:
            print(f"\n🏁 Готово: {host_file} (не вдалося перейменувати у *_SUSPECT)")
    else:
        print(f"\n🏁 Готово: {host_file}")

    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except KeyboardInterrupt:
        print("\nПерервано користувачем.")
        sys.exit(130)

```

## `support/db/db_restore.py`

- packet_role: `PRIMARY`
- sha256: `d304ef91d290cf531c79f6070d07c9f49f7e8061ff583705a3a6a96829f656f6`

```python
# python app/support/db/db_restore.py
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
📄 Назва: db_restore.py

🧠 Призначення:
    Інтерактивне відновлення PostgreSQL з custom dump через Docker Compose.

🔗 Залежності:
    - Docker / Docker Compose
    - контейнер postgres із compose-файла infra/docker/docker-compose.yml
    - файл конфігурації ../config/.env
    - дампи у ../data/backups або в іншій директорії, яку користувач вкаже вручну

🗂 Шляхи/налаштування:
    - APP_DIR            = .../calculator_engine/app
    - PROJECT_ROOT       = .../calculator_engine
    - COMPOSE_FILE       = APP_DIR/infra/docker/docker-compose.yml
    - ENV_FILE           = PROJECT_ROOT/config/.env
    - DEFAULT_BACKUP_DIR = PROJECT_ROOT/data/backups

🔍 Аудит і рекомендації:
    - Скрипт не залежить від cwd.
    - Працює однаково і з повними, і з селективними dump.
    - Для повного відновлення попереджає, які таблиці в БД зникнуть після DROP SCHEMA.

✅ Актуальність:
    Працює з Python 3.11+.

📦 Пропозиція:
    Далі можна винести спільні docker/path helper-и в окремий модуль support/db/common.py

▶️ Приклади запуску:
    - python app/support/db/db_restore.py
    - DEBUG=1 python app/support/db/db_restore.py
"""

from __future__ import annotations

import glob
import os
import shlex
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# ============================================================================
# Базові шляхи проєкту
# ============================================================================

SCRIPT_FILE = Path(__file__).resolve()
APP_DIR = SCRIPT_FILE.parents[2]  # .../calculator_engine/app
PROJECT_ROOT = APP_DIR.parent  # .../calculator_engine
COMPOSE_FILE = APP_DIR / "infra" / "docker" / "docker-compose.yml"
ENV_FILE = PROJECT_ROOT / "config" / ".env"
DEFAULT_BACKUP_DIR = PROJECT_ROOT / "data" / "backups"

PG_SERVICE = "postgres"


# ============================================================================
# Низькорівневі утиліти
# ============================================================================


def dbg(message: str) -> None:
    """Друкує DEBUG-повідомлення."""
    if os.getenv("DEBUG"):
        print(f"[DEBUG] {message}")


def validate_paths() -> None:
    """Перевіряє наявність ключових файлів."""
    if not COMPOSE_FILE.is_file():
        print(f"❌ Не знайдено compose-файл: {COMPOSE_FILE}")
        sys.exit(1)

    if not ENV_FILE.is_file():
        print(f"❌ Не знайдено env-файл: {ENV_FILE}")
        sys.exit(1)

    DEFAULT_BACKUP_DIR.mkdir(parents=True, exist_ok=True)


def build_dc() -> list[str]:
    """Повертає базову docker compose команду."""
    return [
        "docker",
        "compose",
        "-f",
        str(COMPOSE_FILE),
        "--env-file",
        str(ENV_FILE),
    ]


def run(
    cmd: list[str],
    *,
    capture: bool = False,
    check: bool = True,
    stdin: bytes | None = None,
) -> subprocess.CompletedProcess:
    """Виконує системну команду."""
    if os.getenv("DEBUG"):
        printable = " ".join(shlex.quote(x) for x in cmd)
        print(f"+ {printable}")

    return subprocess.run(
        cmd,
        input=stdin,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
        check=check,
    )


def dc_exec_sh(
    shell_cmd: str,
    *,
    capture: bool = False,
    check: bool = True,
    stdin: bytes | None = None,
) -> subprocess.CompletedProcess:
    """Виконує shell-команду всередині postgres-контейнера."""
    args = build_dc() + ["exec", "-T", PG_SERVICE, "sh", "-lc", shell_cmd]
    return run(args, capture=capture, check=check, stdin=stdin)


def ask(prompt: str, valid: list[str]) -> str:
    """Інтерактивно читає відповідь із обмеженим набором значень."""
    valid_set = {value.lower() for value in valid}
    while True:
        value = input(prompt).strip().lower()
        if value in valid_set:
            return value
        print(f"Введи одне з: {', '.join(valid)}")


def ask_num(prompt: str, lo: int, hi: int) -> int:
    """Інтерактивно читає число в діапазоні."""
    while True:
        value = input(prompt).strip()
        if value.isdigit():
            number = int(value)
            if lo <= number <= hi:
                return number
        print(f"Введи число у діапазоні [{lo}..{hi}]")


def ask_yes_no(prompt: str, default_yes: bool = True) -> bool:
    """Повертає True/False для yes/no з коректною обробкою Enter."""
    suffix = "[Y/n]" if default_yes else "[y/N]"

    while True:
        value = input(f"{prompt} {suffix}: ").strip().lower()

        if value == "":
            return default_yes

        if value in {"y", "yes"}:
            return True

        if value in {"n", "no"}:
            return False

        print("Введи y або n")


def human_size(size_bytes: int) -> str:
    """Повертає людинозрозумілий розмір."""
    size = size_bytes
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024 or unit == "TB":
            return f"{size}{unit}"
        size //= 1024
    return f"{size_bytes}B"


# ============================================================================
# Пошук дампів
# ============================================================================


def list_dumps(search_dir: Path) -> list[Path]:
    """Повертає список *.dump, відсортований за новизною."""
    paths = [Path(p) for p in glob.glob(str(search_dir / "*.dump"))]
    paths.sort(key=lambda path: path.stat().st_mtime, reverse=True)
    return paths


def pick_dump_interactive() -> Path:
    """Інтерактивно пропонує вибрати dump-файл."""
    search_dir = DEFAULT_BACKUP_DIR

    while True:
        dumps = list_dumps(search_dir)

        if not dumps:
            print(f"❌ У {search_dir} не знайдено *.dump.")
            alt = input("Вкажи іншу директорію або Enter, щоб вийти: ").strip()
            if not alt:
                sys.exit(1)
            search_dir = Path(alt).expanduser().resolve()
            continue

        print("Доступні дампи:")
        for index, path in enumerate(dumps, 1):
            timestamp = datetime.fromtimestamp(path.stat().st_mtime).strftime("%Y-%m-%d %H:%M:%S")
            size = human_size(path.stat().st_size)
            print(f"  {index:2d}. {path}  ({timestamp}, {size})")

        chosen = ask_num("\nВибери номер дампа: ", 1, len(dumps))
        return dumps[chosen - 1]


# ============================================================================
# Інспекція дампа
# ============================================================================


def show_toc_first_lines(tmp_inside: str, lines: int = 25) -> None:
    """Показує перші рядки TOC custom dump."""
    print("\n—— Інфо про дамп (TOC, перші 25 рядків) ——")
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)
    text = cp.stdout.decode("utf-8", "replace").splitlines()
    for line in text[:lines]:
        print(line)


def parse_tables_and_data_flags(tmp_inside: str) -> dict[str, bool]:
    """Повертає словник {'public.table': has_data_bool} за TOC."""
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)
    result: dict[str, bool] = {}

    for line in cp.stdout.decode("utf-8", "replace").splitlines():
        if "; " not in line:
            continue

        body = line.split("; ", 1)[1]

        if " TABLE " in body and " public " in body:
            tokens = body.split()
            try:
                index = tokens.index("TABLE")
            except ValueError:
                index = -1

            if index >= 0 and index + 2 < len(tokens) and tokens[index + 1] == "public":
                table = tokens[index + 1] + "." + tokens[index + 2]
                result.setdefault(table, False)

        if " TABLE DATA " in body and " public " in body:
            tokens = body.split()
            try:
                index = tokens.index("TABLE")
            except ValueError:
                index = -1

            if index >= 0 and index + 3 < len(tokens) and tokens[index + 2] == "public":
                table = tokens[index + 2] + "." + tokens[index + 3]
                result[table] = True

    return {key: value for key, value in result.items() if key.startswith("public.")}


def list_dump_tables_print(dump_tables: dict[str, bool]) -> None:
    """Друкує список таблиць, знайдених у dump."""
    print("\n📦 У дампі знайдені таблиці (будуть враховані під час відновлення):")
    print("  {:<34} {:>10}".format("Таблиця", "DATA в dump"))
    print("  " + "-" * 48)
    for table in sorted(dump_tables.keys()):
        print("  {:<34} {:>10}".format(table, "yes" if dump_tables[table] else "no"))


def copy_dump_into_container(host_path: Path) -> str:
    """Копіює dump-файл у контейнер postgres."""
    tmp_inside = f'/tmp/restore_{datetime.now().strftime("%Y%m%d_%H%M%S")}.dump'
    print("▶️  Копіюю дамп у контейнер …")

    data = host_path.read_bytes()
    dc_exec_sh(f'cat > "{tmp_inside}"', check=True, stdin=data)
    return tmp_inside


# ============================================================================
# Підрахунок рядків
# ============================================================================


def count_rows_in_db(table: str) -> int:
    """Рахує кількість рядків у таблиці БД."""
    cp = dc_exec_sh(
        (
            'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" '
            '-d "$POSTGRES_DB" -Atc ' + shlex.quote(f"SELECT count(*) FROM {table}")
        ),
        capture=True,
        check=False,
    )
    output = cp.stdout.decode().strip()
    return int(output) if output.isdigit() else 0


def find_table_data_toc_id(tmp_inside: str, table: str) -> str | None:
    """Повертає TOC id для TABLE DATA public.<table>."""
    table_name = table.split(".", 1)[1]
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)

    for line in cp.stdout.decode("utf-8", "replace").splitlines():
        if " TABLE DATA " in line and f" public {table_name} " in line:
            head = line.split(";", 1)[0].strip()
            if head.isdigit():
                return head
    return None


def count_rows_in_dump(tmp_inside: str, table: str) -> int:
    """Рахує рядки для конкретної таблиці з dump через listfile (-L)."""
    toc_id = find_table_data_toc_id(tmp_inside, table)
    if not toc_id:
        return 0

    list_path = f"/tmp/_list_{toc_id}.txt"
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)

    wanted = None
    for line in cp.stdout.decode("utf-8", "replace").splitlines():
        if line.startswith(toc_id + ";"):
            wanted = line
            break

    if not wanted:
        return 0

    dc_exec_sh(
        f'cat > "{list_path}"',
        stdin=(wanted + "\n").encode("utf-8"),
        check=True,
    )

    cp2 = dc_exec_sh(
        f'pg_restore -a -L "{list_path}" -f - "{tmp_inside}"',
        capture=True,
        check=True,
    )
    data = cp2.stdout.decode("utf-8", "replace").splitlines()

    in_copy = False
    count = 0
    for line in data:
        if not in_copy:
            if line.startswith("COPY ") and line.endswith(" FROM stdin;"):
                in_copy = True
            continue

        if line == "\\.":
            break

        if line.strip() != "":
            count += 1

    return count


# ============================================================================
# Допоміжне: формування target args і listfile
# ============================================================================


def build_target_args(tables: list[str]) -> str:
    """Повертає рядок виду '-t public.a -t public.b'."""
    return " ".join(f"-t {shlex.quote(table)}" for table in tables)


def build_listfile_for_table_data(tmp_inside: str, tables: list[str]) -> str:
    """Створює listfile тільки з TABLE DATA entries для вказаних таблиць."""
    cp = dc_exec_sh(f'pg_restore -l "{tmp_inside}"', capture=True, check=True)
    lines = cp.stdout.decode("utf-8", "replace").splitlines()

    table_names = {table.split(".", 1)[1] for table in tables}
    picked: list[str] = []

    for line in lines:
        if " TABLE DATA " not in line or " public " not in line:
            continue

        parts = line.split("; ", 1)
        if len(parts) != 2:
            continue

        body = parts[1]
        tokens = body.split()
        try:
            public_index = tokens.index("public")
        except ValueError:
            continue

        if public_index + 1 < len(tokens):
            name = tokens[public_index + 1]
            if name in table_names:
                picked.append(line)

    list_path = f'/tmp/_data_list_{datetime.now().strftime("%Y%m%d_%H%M%S")}.txt'
    dc_exec_sh(
        f'cat > "{list_path}"',
        stdin=("\n".join(picked) + "\n").encode("utf-8"),
        check=True,
    )
    dbg(f"Listfile for data-only: {list_path} with {len(picked)} entries")
    return list_path


# ============================================================================
# Дії відновлення
# ============================================================================


def restore_full_drop_schema(tmp_inside: str) -> None:
    """DROP SCHEMA public і повне відновлення всього dump."""
    print("▶️  Drop & recreate schema public ...")
    dc_exec_sh(
        'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        '-v ON_ERROR_STOP=1 -c "DROP SCHEMA IF EXISTS public CASCADE; CREATE SCHEMA public;"',
        check=True,
    )

    print("▶️  Відновлюю (повністю, схема+дані, -j 4) ...")
    dc_exec_sh(
        'pg_restore -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        f'--clean --if-exists --no-owner --no-privileges -j 4 "{tmp_inside}"',
        check=True,
    )


def restore_predata_selected(tmp_inside: str, tables: list[str]) -> None:
    """Відновлює тільки pre-data для вказаних таблиць."""
    if not tables:
        return

    targets = build_target_args(tables)
    print("▶️  Відновлюю pre-data для вибраних таблиць …")
    dc_exec_sh(
        'pg_restore -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        f'--section=pre-data --schema-only --clean --if-exists {targets} "{tmp_inside}"',
        check=True,
    )


def truncate_selected(tables: list[str]) -> None:
    """TRUNCATE вибраних таблиць."""
    if not tables:
        return

    print("▶️  TRUNCATE (RESTART IDENTITY CASCADE) вибраних таблиць …")
    joined = ", ".join(tables)
    dc_exec_sh(
        'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        f'-v ON_ERROR_STOP=1 -c "TRUNCATE TABLE {joined} RESTART IDENTITY CASCADE;"',
        check=True,
    )


def restore_data_selected(tmp_inside: str, tables: list[str]) -> None:
    """Відновлює data-only для вказаних таблиць."""
    if not tables:
        return

    print("▶️  Заливаю data-only для вибраних таблиць …")
    listfile = build_listfile_for_table_data(tmp_inside, tables)
    dc_exec_sh(
        'pg_restore -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        f'--data-only --disable-triggers --no-owner --no-privileges -L "{listfile}" "{tmp_inside}"',
        check=True,
    )


def sync_sequences_for_tables(tables: list[str]) -> None:
    """Синхронізує sequence лише для таблиць, де є колонка id і прив'язана sequence."""
    if not tables:
        return

    print("▶️  Синхронізую sequence для вибраних таблиць …")

    for table in tables:
        schema, name = table.split(".", 1)

        # 1) Перевіряємо, чи є колонка id
        has_id_sql = f"""
        SELECT 1
        FROM information_schema.columns
        WHERE table_schema = '{schema}'
          AND table_name = '{name}'
          AND column_name = 'id'
        LIMIT 1;
        """
        cp_has_id = dc_exec_sh(
            'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
            "-Atc " + shlex.quote(has_id_sql),
            capture=True,
            check=False,
        )
        has_id = (cp_has_id.stdout or b"").decode("utf-8", "replace").strip() == "1"
        if not has_id:
            dbg(f"Skip sequence sync for {table}: no id column")
            continue

        # 2) Шукаємо sequence для id
        seq_sql = f"SELECT pg_get_serial_sequence('{schema}.{name}', 'id');"
        cp_seq = dc_exec_sh(
            'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
            "-Atc " + shlex.quote(seq_sql),
            capture=True,
            check=False,
        )
        seq_name = (cp_seq.stdout or b"").decode("utf-8", "replace").strip()
        if not seq_name:
            dbg(f"Skip sequence sync for {table}: no serial/identity sequence")
            continue

        # 3) Ставимо sequence на MAX(id)
        sync_sql = f"""
        SELECT setval(
            '{seq_name}',
            COALESCE((SELECT MAX(id) FROM {schema}.{name}), 1),
            true
        );
        """
        dc_exec_sh(
            'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
            "-v ON_ERROR_STOP=1 -q -c " + shlex.quote(sync_sql),
            capture=True,
            check=True,
        )


def warn_data_only_mode(before: dict[str, int]) -> None:
    """Показує розширене попередження перед data-only restore."""
    populated_tables = [table for table, rows in sorted(before.items()) if rows > 0]

    print("\n⚠️  Попередження: режим data-only НЕ очищає таблиці перед вставкою.")

    if populated_tables:
        print("🔴 У поточній БД вже є дані в таких таблицях:")
        for table in populated_tables[:10]:
            print(f"   • {table} ({before[table]} рядків)")
        if len(populated_tables) > 10:
            print(f"   • ... і ще {len(populated_tables) - 10} таблиць")

        print("🔴 Можливі duplicate key / unique constraint errors.")
        print("💡 Для перезаливки існуючих таблиць використовуйте режим 1:")
        print("   pre-data для вибраних таблиць + TRUNCATE + їхні дані")
    else:
        print("ℹ️  У вибраних таблицях зараз немає рядків — режим data-only безпечніший.")


# ============================================================================
# Головна логіка
# ============================================================================


def main() -> int:
    """Головна точка входу."""
    validate_paths()

    host_dump = pick_dump_interactive()
    tmp_inside = copy_dump_into_container(host_dump)
    show_toc_first_lines(tmp_inside, lines=25)

    dump_tables = parse_tables_and_data_flags(tmp_inside)
    list_dump_tables_print(dump_tables)
    print("\nℹ️  Буде відновлено ТІЛЬКИ перелічені вище таблиці.")

    print("\nОбсяг відновлення:")
    print("  1) Повний — використовувати весь дамп (може торкнутися всієї БД)")
    print("  2) Лише таблиці з дампа — інші таблиці не чіпаємо")
    scope = ask_num("Вибір [1/2]: ", 1, 2)

    cp = dc_exec_sh(
        'psql -U "$POSTGRES_USER" -h localhost -p "$POSTGRES_PORT" -d "$POSTGRES_DB" '
        "-Atc \"SELECT 'public.' || tablename FROM pg_catalog.pg_tables "
        "WHERE schemaname='public' ORDER BY 1\"",
        capture=True,
        check=True,
    )
    db_tables_now = [line.strip() for line in cp.stdout.decode().splitlines() if line.strip()]

    selected_tables = sorted(dump_tables.keys())

    if scope == 1:
        missing = sorted(set(db_tables_now) - set(selected_tables))
        if missing:
            print(
                "\n⚠️  УВАГА: у БД є таблиці, яких немає в дампі — після DROP SCHEMA вони зникнуть:"
            )
            for table in missing:
                print(f"   • {table}")
            if not ask_yes_no(
                "Дійсно виконати ПОВНИЙ відкат (ці таблиці буде втрачено)?", default_yes=False
            ):
                print("Перервано користувачем.")
                sys.exit(1)

    if scope == 1:
        print("\nРежим відновлення:")
        print("  1) DROP SCHEMA public + повне відновлення (схема+дані, -j 4)")
        print("  2) Лише схема (schema-only, ТІЛЬКИ pre-data — без пост-об’єктів)")
        print("  3) Лише дані (data-only)")
        mode = ask_num("Вибір [1/2/3]: ", 1, 3)
    else:
        print("\nРежим відновлення:")
        print("  1) pre-data для вибраних таблиць + TRUNCATE + їхні дані")
        print("  2) Лише схема (schema-only, ТІЛЬКИ pre-data — без пост-об’єктів)")
        print("  3) Лише дані (data-only)")
        mode = ask_num("Вибір [1/2/3]: ", 1, 3)

    before = {table: count_rows_in_db(table) for table in selected_tables}
    approx = {table: count_rows_in_dump(tmp_inside, table) for table in selected_tables}

    print(f"\nФайл: {host_dump}")

    if scope == 1:
        if mode == 1:
            if not ask_yes_no(
                "Підтвердити: ПОВНЕ відновлення (DROP SCHEMA public + схема+дані)?",
                default_yes=False,
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_full_drop_schema(tmp_inside)

        elif mode == 2:
            if not ask_yes_no(
                "Підтвердити: відновлення ЛИШЕ СХЕМИ (pre-data) для таблиць із дампа?",
                default_yes=False,
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_predata_selected(tmp_inside, selected_tables)

        else:
            warn_data_only_mode(before)
            if not ask_yes_no(
                "Підтвердити: відновлення ЛИШЕ ДАНИХ — селективний?", default_yes=False
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_data_selected(tmp_inside, selected_tables)
            sync_sequences_for_tables(selected_tables)

    else:
        if mode == 1:
            if not ask_yes_no(
                "Підтвердити: pre-data для вибраних таблиць + TRUNCATE + їхні дані?",
                default_yes=False,
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_predata_selected(tmp_inside, selected_tables)
            truncate_selected(selected_tables)
            restore_data_selected(tmp_inside, selected_tables)
            sync_sequences_for_tables(selected_tables)

        elif mode == 2:
            if not ask_yes_no(
                "Підтвердити: відновлення ЛИШЕ СХЕМИ (pre-data) — селективний?", default_yes=False
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_predata_selected(tmp_inside, selected_tables)

        else:
            warn_data_only_mode(before)
            if not ask_yes_no(
                "Підтвердити: відновлення ЛИШЕ ДАНИХ для таблиць із дампа?", default_yes=False
            ):
                print("Перервано користувачем.")
                sys.exit(1)
            restore_data_selected(tmp_inside, selected_tables)
            sync_sequences_for_tables(selected_tables)

    after = {table: count_rows_in_db(table) for table in selected_tables}

    print("\n📑 ЗВІТ")
    print("{:<34} {:>6} {:>8} {:>6}".format("Таблиця", "Було", "У dump", "Стало"))
    print("-" * 60)

    changed = 0
    sum_before = 0
    sum_dump = 0
    sum_after = 0

    for table in sorted(selected_tables):
        before_rows = before.get(table, 0)
        dump_rows = approx.get(table, 0)
        after_rows = after.get(table, 0)

        if after_rows != before_rows:
            changed += 1

        sum_before += before_rows
        sum_dump += dump_rows
        sum_after += after_rows

        print(f"{table:<34} {before_rows:>6} {dump_rows:>8} {after_rows:>6}")

    print("-" * 60)
    print(f"Таблиць опрацьовано: {len(selected_tables)}, змінених: {changed}")
    print(f"Рядків: було={sum_before}, у dump≈{sum_dump}, стало={sum_after}")
    print("✅ Restore done.")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except subprocess.CalledProcessError as exc:
        if exc.stderr:
            sys.stderr.write(exc.stderr.decode("utf-8", "replace"))
        print("❌ Помилка виконання команди. Відновлення перервано.")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nПерервано користувачем.")
        sys.exit(130)

```

# Supporting dependency/reference evidence

Included only through direct local import or exact path/filename/revision reference. These files remain primary evidence for their own packets where applicable.

## `Makefile`

- packet_role: `SUPPORTING_EXACT_REFERENCE`
- sha256: `e9fbc04864840b34e2da31da040150cfb8785533e1dd5a2ab254c522b6c86ccc`

```text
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

## `apps/api/backend/calculator_engine/adapters/db/base.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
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

## `docs/README.md`

- packet_role: `SUPPORTING_EXACT_REFERENCE`
- sha256: `aad5d91abd3677042590d4c6120874fd8af701b1c1af862cbb74505738ccdd1f`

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

## `docs/architecture/project_tree.md`

- packet_role: `SUPPORTING_EXACT_REFERENCE`
- sha256: `316bbd6ed0bdf417598c913ef481c5202a66f4b381965b15f37d1c899b09e77f`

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

- packet_role: `SUPPORTING_EXACT_REFERENCE`
- sha256: `8a7696fde5df88f16839b62f8d6a1644df138dca9f4dd963d049771905b4db9d`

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

## `settings/app_settings.py`

- packet_role: `SUPPORTING_DIRECT_IMPORT`
- sha256: `37c8554007e78c9a4bf4f31ced42022ec033c603479c01b30ab30527ade74940`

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
