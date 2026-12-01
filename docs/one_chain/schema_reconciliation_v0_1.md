# Одна схема бази — звірка Alembic і Django (крок 2 «один ланцюжок»)

30.11.2026, доглядачка (BP-Keeper). Факти — з коду модуля й з дампу таблиць цін бази `calc_pg`, який власник зняв
30.11 о 10:32 пакетом `calc_pg_price_tables_dump_v0_4` (лише читання; дамп лежить у теці виконання модуля, не в git).

## Що кажуть дві схеми

| Таблиця | Alembic (`infra/db/alembic`, листопад 2025) | Django (`apps/admin/catalog`) | У живій базі (дамп) |
|---|---|---|---|
| `materials` | `id, code, name, price_per_unit, created_at, updated_at` | `name_uk`, `category_id`, щільність, розміри, `external_id` … | **форма Django** |
| `material_aliases` | є | є (`alias`, `material_id`) | форма Django |
| `product_kind_names` | `product_kind_id, lang, name` | `code, name_uk` | **форма Django** |
| `sizes` | `kind_id, width_mm, height_mm, label_*` | ще `code`, `name_*`, `is_vertical`, часові мітки | **форма Django** |
| `product_kinds`, `print_color_schemes`, `product_kind_print_colors`, `finishing_kinds`, `finishing_options` | лише Alembic | — | дамп їх не брав — невідомо |
| решта 17 таблиць (ціни, операції, шаблони, бренди, задачі, синхронізація) | — | лише Django | ціни й каталог — є |

**Висновок.** Таблиці зі спільними назвами в живій базі мають форму Django: схемою володіє Django. Шар SQLAlchemy з
таблицею `materials` (`name`, `price_per_unit`) читав би таблицю, якої в такій формі немає. Цим шаром користувався
лише маршрут `GET /materials` (і службовий `db_ping`); маршрут лише перевіряв, що таблиця є, і віддавав `[]`.

**Ціни в базі — демо.** У таблицях цін рівно засів `seed_catalog_pricing_demo` (один папір по 6 грн за аркуш і дев'ять
цін операцій), каталог — від підставного клієнта бібліотеки. Робочих цін для перенесення немає; справжні дані —
у бібліотеці (K97), рушій `pricing_v1` читає їхню копію.

## Що зроблено на цьому кроці

- `GET /materials` віддає матеріали бібліотеки з даних `pricing_v1` (ідентифікатор, назва, родина, щільність, одиниця,
  ревізія джерела) — без бази й без цін.

## Крок 2, решта — зроблено (01.12.2026)

- **Живий `calc_pg` має `alembic_version`** (сухий прогін дампу v0_4 власником, рядок `never dumped (19)`; рев'ю
  аналітикині 01.12 09:10). Історія Alembic колись там виконувалась, але схемою володіє Django.
- **Шар SQLAlchemy (`adapters/db`), `db_ping` і Alembic (`infra/db/alembic`, `alembic.ini`)** — в архіві модуля
  `archive/2026-12-01__sqlalchemy_alembic_layer/` з описом (`ARCHIVE.yaml`, K264, перегляд 2027-03-01); нічого не видалено.
  `db_ping` не переписувала: перевірка бази — Django (`make admin-migrate` / `manage.py check`).
- Тест маршруту `GET /materials` тепер перевіряє, що шару бази немає взагалі, а маршрут відповідає.

## Що було в плані (крок 2, решта)

1. Шар SQLAlchemy (`adapters/db`) і Alembic — в архів модуля (K264, 90 днів), не видаляти. Перед цим —
   **питання**: чи є в живій базі таблиці лише-Alembic і `alembic_version` (потрібен ще один погляд у базу лише на
   читання — назви таблиць, без даних).
2. `db_ping` — переписати на Django або прибрати разом з шаром.
