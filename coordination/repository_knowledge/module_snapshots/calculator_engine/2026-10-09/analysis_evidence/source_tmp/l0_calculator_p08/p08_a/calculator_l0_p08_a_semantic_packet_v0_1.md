# Calculator Engine L0 — P08-A Semantic Packet v0.1

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-A django_project_shell_and_admin_operator_surface`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **21**
- Supporting dependencies: **34**

## Semantic review questions

1. What exact role does the Django project shell play in Calculator runtime versus operator/admin tooling?
2. Is Django admin a management UI over Calculator-local persistence, or does any admin surface claim canonical cross-module authority?
3. Which models are registered in admin and which operator actions/edits are exposed?
4. Do admin surfaces modify Calculator-local projections/snapshots only, or can they mutate data that should be owned by Library/CRM/Accounting/Warehouse/Prepress?
5. Are any admin registrations duplicated, shadowed, stale, or dependent on compatibility imports?
6. What DB/backend configuration is selected by settings.py and is it clearly Calculator-local persistence substrate?
7. Are there environment-dependent fallbacks/defaults that can silently switch persistence mode?
8. Do urls.py/asgi.py/wsgi.py expose only Django admin/operator surfaces, or are there extra runtime endpoints?
9. Does Django project startup activate external sync, seed, background work, or live integrations implicitly?
10. Are admin-side behaviors protected from being mistaken for public API/runtime authority?
11. What current code is REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Django deploy check

- return_code: `0`

```text
System check identified some issues:

WARNINGS:
?: (security.W004) You have not set a value for the SECURE_HSTS_SECONDS setting. If your entire site is served only over SSL, you may want to consider setting a value and enabling HTTP Strict Transport Security. Be sure to read the documentation first; enabling HSTS carelessly can cause serious, irreversible problems.
?: (security.W008) Your SECURE_SSL_REDIRECT setting is not set to True. Unless your site should be available over both SSL and non-SSL connections, you may want to either set this setting True or configure a load balancer or reverse-proxy server to redirect all connections to HTTPS.
?: (security.W009) Your SECRET_KEY has less than 50 characters, less than 5 unique characters, or it's prefixed with 'django-insecure-' indicating that it was generated automatically by Django. Please generate a long and random value, otherwise many of Django's security-critical features will be vulnerable to attack.
?: (security.W012) SESSION_COOKIE_SECURE is not set to True. Using a secure-only session cookie makes it more difficult for network traffic sniffers to hijack user sessions.
?: (security.W016) You have 'django.middleware.csrf.CsrfViewMiddleware' in your MIDDLEWARE, but you have not set CSRF_COOKIE_SECURE to True. Using a secure-only CSRF cookie makes it more difficult for network traffic sniffers to steal the CSRF token.
?: (security.W018) You should not have DEBUG set to True in deployment.

System check identified 6 issues (0 silenced).
```

This check is evidence only. It performs no migrations or DB writes.

## Supporting-symbol discovery

### `admin.site.register`

- `apps/admin/catalog/admin/__init__.py`
- `apps/admin/catalog/admin/admin_sizes.py`
- `apps/admin/catalog/apps.py`

### `@admin.register`

- `apps/admin/catalog/admin/__init__.py`
- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_material_categories.py`
- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/admin/admin_operation_types.py`
- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/admin/admin_product_types.py`
- `apps/admin/catalog/admin/admin_ui.py`

### `INSTALLED_APPS`

- `apps/admin/calc_admin/settings.py`

### `DATABASES`

- `apps/admin/calc_admin/settings.py`

### `ROOT_URLCONF`

- `apps/admin/calc_admin/settings.py`

### `WSGI_APPLICATION`

- `apps/admin/calc_admin/settings.py`

### `ASGI_APPLICATION`

- no tracked hit

### `catalog`

- `apps/admin/calc_admin/settings.py`
- `apps/admin/catalog/admin/__init__.py`
- `apps/admin/catalog/admin/admin_sizes.py`
- `apps/admin/catalog/apps.py`
- `apps/admin/catalog/management/commands/diag_admin.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
- `apps/admin/catalog/management/commands/seed_ui_demo.py`
- `apps/admin/catalog/management/commands/sync_catalog_from_library.py`
- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`
- `apps/admin/catalog/migrations/0003_material_name_i18n_materialcategory_description_i18n_and_more.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/migrations/0007_configuratordraft.py`
- `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`
- `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`
- `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py`
- `apps/admin/catalog/models.py`
- `apps/admin/catalog/models_catalog/__init__.py`
- `apps/admin/catalog/models_catalog/model_catalog_sync.py`
- `apps/admin/catalog/models_catalog/model_finishing_kind.py`
- `apps/admin/catalog/models_catalog/model_material_aliases.py`
- `apps/admin/catalog/models_catalog/model_material_categories.py`
- `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`
- `apps/admin/catalog/models_catalog/model_materials.py`
- `apps/admin/catalog/models_catalog/model_operation_types.py`
- `apps/admin/catalog/models_catalog/model_pricing.py`
- `apps/admin/catalog/models_catalog/model_product_template_operations.py`
- `apps/admin/catalog/models_catalog/model_product_templates.py`
- `apps/admin/catalog/models_catalog/model_product_types.py`
- `apps/admin/catalog/models_catalog/model_sizes.py`
- `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`
- `apps/admin/catalog/models_catalog/model_ui_brands.py`
- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/brand_projection.py`
- `apps/admin/catalog/services/brand_runtime.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/catalog_sync_alerts.py`
- `apps/admin/catalog/services/imposition_service.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/projection_boundaries.py`
- `apps/admin/catalog/services/report_projection.py`
- `apps/admin/catalog/services/route_builder.py`

### `CalculationJob`

- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/migrations/0006_calculationjob.py`
- `apps/admin/catalog/models_catalog/model_calculation_jobs.py`
- `apps/admin/catalog/services/calculation_processor.py`

### `ConfiguratorDraft`

- `apps/admin/catalog/migrations/0007_configuratordraft.py`
- `apps/admin/catalog/models_catalog/__init__.py`
- `apps/admin/catalog/models_catalog/model_configurator_draft.py`

### `Material`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_material_categories.py`
- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`
- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/models_catalog/model_material_aliases.py`
- `apps/admin/catalog/models_catalog/model_material_categories.py`
- `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`
- `apps/admin/catalog/models_catalog/model_materials.py`
- `apps/admin/catalog/models_catalog/model_pricing.py`
- `apps/admin/catalog/services/__init__.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/material_consumption.py`
- `apps/admin/catalog/services/material_consumption_contracts.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`

### `ProductTemplate`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/management/commands/seed_catalog_foundation.py`
- `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`
- `apps/admin/catalog/management/commands/seed_ui_demo.py`
- `apps/admin/catalog/migrations/0001_initial.py`
- `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`
- `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`
- `apps/admin/catalog/models_catalog/model_product_template_operations.py`
- `apps/admin/catalog/models_catalog/model_product_templates.py`
- `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/imposition_service.py`
- `apps/admin/catalog/services/library_client.py`
- `apps/admin/catalog/services/library_client_fake.py`
- `apps/admin/catalog/services/library_client_http.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`

## Primary P08-A files

## `apps/admin/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/admin/calc_admin/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/admin/calc_admin/asgi.py`

- packet_role: `PRIMARY`
- sha256: `38f4e8ad6c9411924862d74db7e463aa3eeffd841724277a59277bcb7e694306`

```python
"""
ASGI config for calc_admin project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "calc_admin.settings")

application = get_asgi_application()

```

## `apps/admin/calc_admin/settings.py`

- packet_role: `PRIMARY`
- sha256: `5c00cc8c3593ed9faf1031dd3477b2f7cb3defc90fd4df6c15d7251c6f971de0`

```python
import os
from pathlib import Path

# --- База
BASE_DIR = Path(__file__).resolve().parent.parent

# --- Env
try:
    from dotenv import load_dotenv

    load_dotenv(BASE_DIR.parent / ".env")
except Exception:
    pass

# --- Безпека / дебаг
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY", "dev-secret-key-change-me")
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
CSRF_TRUSTED_ORIGINS = [
    "http://127.0.0.1:8001",
    "http://localhost:8001",
]
# У dev НЕ використовуємо secure-куки, бо в нас HTTP
CSRF_COOKIE_SECURE = False
SESSION_COOKIE_SECURE = False


# --- Додатки
INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "import_export",
    "catalog.apps.CatalogConfig",
]
IMPORT_EXPORT_USE_TRANSACTIONS = True  # щоб імпорт був атомарним

# --- Middleware
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "calc_admin.urls"

# --- Шаблони
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "calc_admin.wsgi.application"

# --- Postgres з .env
DB_NAME = os.getenv("POSTGRES_DB", "calculator")
DB_USER = os.getenv("POSTGRES_USER", "calc_user")
DB_PASS = os.getenv("POSTGRES_PASSWORD", "calc_pass")
DB_HOST = os.getenv("POSTGRES_HOST", "127.0.0.1")
DB_PORT = os.getenv("POSTGRES_PORT", "5432")

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": DB_NAME,
        "USER": DB_USER,
        "PASSWORD": DB_PASS,
        "HOST": DB_HOST,
        "PORT": DB_PORT,
    }
}

# --- Інше
AUTH_PASSWORD_VALIDATORS = []  # у деві спростимо

LANGUAGE_CODE = "uk"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Django не має створювати міграції для віддзеркалення таблиць
MIGRATION_MODULES = {
   
}

```

## `apps/admin/calc_admin/urls.py`

- packet_role: `PRIMARY`
- sha256: `e4c3a1ae2debb7d9401137f54aff98c16cb0d6fb1494268387ad088660d6a48f`

```python
"""
URL configuration for calc_admin project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.urls import path

urlpatterns = [
    path("admin/", admin.site.urls),
]

```

## `apps/admin/calc_admin/wsgi.py`

- packet_role: `PRIMARY`
- sha256: `ee664decc42ef809c24ef02e29b85bc292bf96bac2251bf3d13c840cf814d4e3`

```python
"""
WSGI config for calc_admin project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "calc_admin.settings")

application = get_wsgi_application()

```

## `apps/admin/catalog/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

## `apps/admin/catalog/admin.py`

- packet_role: `PRIMARY`
- sha256: `8500afe9a10a6107ceb0dd7961c75ec4157fa742853d99bbfdfa585df37fe652`

```python
"""Catalog admin entrypoint."""

from .admin import *  # noqa: F401,F403
```

## `apps/admin/catalog/admin/__init__.py`

- packet_role: `PRIMARY`
- sha256: `3a19711c39dca7a8e03be8cf3514c9ce332e7d0589cb7ffec924b89d81ac1f9e`

```python
# python apps/admin/manage.py runserver 127.0.0.1:8001
"""
📄 Назва: catalog.admin (autoloader)
🧠 Призначення: імпортує всі модулі всередині пакета admin/*,
   щоби відпрацювали @admin.register(...) або admin.site.register(...).
"""

from __future__ import annotations

import importlib
import pkgutil

# __path__ вказує на теку цього пакета (admin/)
for _info in pkgutil.iter_modules(__path__, __name__ + "."):
    # Імпортуємо кожен admin_*.py, що лежить поряд
    importlib.import_module(_info.name)

del importlib, pkgutil, _info

from .admin_material_categories import *
from .admin_operation_types import *
from .admin_materials import *
from .admin_product_types import *
from .admin_product_templates import *
from .admin_capabilities import *
from .admin_pricing import *
from .admin_ui import *
from .admin_calculation_jobs import *

```

## `apps/admin/catalog/admin/admin_calculation_jobs.py`

- packet_role: `PRIMARY`
- sha256: `b47a23a930c35a1a5944bc55cfc27844fc44c5ab645548ba43c562351d0e0c70`

```python
from django.contrib import admin

from ..models import CalculationJob


@admin.register(CalculationJob)
class CalculationJobAdmin(admin.ModelAdmin):
    list_display = (
        "public_id",
        "source",
        "status",
        "brand_code",
        "external_order_id",
        "product_template_code",
        "material_code",
        "quantity",
        "currency",
        "total",
        "created_at",
        "finished_at",
    )
    list_filter = ("source", "status", "brand_code", "currency", "locale")
    search_fields = (
        "public_id",
        "external_order_id",
        "external_customer_id",
        "customer_ref",
        "product_template_code",
        "material_code",
        "idempotency_key",
    )
    ordering = ("-created_at",)
    readonly_fields = (
        "public_id",
        "created_at",
        "finished_at",
        "request_payload_json",
        "normalized_request_json",
        "human_report_json",
        "external_report_json",
        "error_message",
    )
```

## `apps/admin/catalog/admin/admin_capabilities.py`

- packet_role: `PRIMARY`
- sha256: `01cbfa6d05704cbe99bf99fe6bfa3ecb9665c679e673fb83fe950cc58a240788`

```python
from django.contrib import admin

from ..models import MaterialOperationCapability, ProductTemplateOperation


@admin.register(MaterialOperationCapability)
class MaterialOperationCapabilityAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "material",
        "operation_type",
        "is_allowed",
        "priority",
        "active",
    )
    list_filter = ("is_allowed", "active", "operation_type")
    search_fields = ("material__code", "material__name_uk", "operation_type__code", "operation_type__name_uk")
    autocomplete_fields = ("material", "operation_type")
    ordering = ("material", "priority", "operation_type")


@admin.register(ProductTemplateOperation)
class ProductTemplateOperationAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "product_template",
        "operation_type",
        "is_required",
        "is_optional",
        "default_enabled",
        "sequence_order",
        "active",
    )
    list_filter = ("is_required", "is_optional", "default_enabled", "active")
    search_fields = (
        "product_template__code",
        "product_template__name_uk",
        "operation_type__code",
        "operation_type__name_uk",
    )
    autocomplete_fields = ("product_template", "operation_type")
    ordering = ("product_template", "sequence_order", "operation_type")
```

## `apps/admin/catalog/admin/admin_material_categories.py`

- packet_role: `PRIMARY`
- sha256: `b3583cb5be5f872fe04e2bed2c88061b1a881257f192d2846c60894fe497d95d`

```python
from django.contrib import admin

from ..models import MaterialCategory


@admin.register(MaterialCategory)
class MaterialCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name_uk", "form_factor", "active", "sort_order")
    list_filter = ("form_factor", "active")
    search_fields = ("code", "name_uk")
    ordering = ("sort_order", "name_uk")
```

## `apps/admin/catalog/admin/admin_materials.py`

- packet_role: `PRIMARY`
- sha256: `32e7a66dc2bc9d773f2f7aae4126fc025a91d837a24a11b339462e8938483508`

```python
from django.contrib import admin

from ..models import Material, MaterialOperationCapability


class MaterialOperationCapabilityInline(admin.TabularInline):
    model = MaterialOperationCapability
    extra = 1
    autocomplete_fields = ("operation_type",)
    fields = (
        "operation_type",
        "is_allowed",
        "priority",
        "active",
        "constraints_json",
        "notes",
    )


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name_uk",
        "category",
        "form_factor",
        "density_gsm",
        "is_printable",
        "active",
    )
    list_filter = ("category", "form_factor", "is_printable", "active")
    search_fields = ("code", "name_uk", "vendor_name")
    ordering = ("name_uk",)
    autocomplete_fields = ("category",)
    inlines = [MaterialOperationCapabilityInline]
```

## `apps/admin/catalog/admin/admin_operation_types.py`

- packet_role: `PRIMARY`
- sha256: `89e912dbd1230afd020097e843d84270ad4dd544cb219421e9538998c1582be0`

```python
from django.contrib import admin

from ..models import OperationType


@admin.register(OperationType)
class OperationTypeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name_uk",
        "group",
        "handler_code",
        "requires_setup",
        "active",
        "sort_order",
    )
    list_filter = ("group", "requires_setup", "active")
    search_fields = ("code", "name_uk", "handler_code")
    ordering = ("group", "sort_order", "name_uk")
```

## `apps/admin/catalog/admin/admin_pricing.py`

- packet_role: `PRIMARY`
- sha256: `ac07990b055bba4a607acd63977022d374a4147b88f5d6048f97772e2912f867`

```python
from django.contrib import admin

from ..models import MaterialPrice, OperationPrice


@admin.register(MaterialPrice)
class MaterialPriceAdmin(admin.ModelAdmin):
    list_display = ("id", "material", "price", "unit", "waste_percent", "active")
    list_filter = ("unit", "active")
    search_fields = ("material__code", "material__name_uk")
    autocomplete_fields = ("material",)
    ordering = ("material__name_uk",)


@admin.register(OperationPrice)
class OperationPriceAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "operation_type",
        "setup_price",
        "unit_price",
        "unit",
        "active",
    )
    list_filter = ("unit", "active", "operation_type__group")
    search_fields = ("operation_type__code", "operation_type__name_uk")
    autocomplete_fields = ("operation_type",)
    ordering = ("operation_type__group", "operation_type__sort_order", "operation_type__name_uk")
```

## `apps/admin/catalog/admin/admin_product_templates.py`

- packet_role: `PRIMARY`
- sha256: `b1c5440a5bdb9c8977c3f8a265aea808252e750dd5e1da602ff27f032ed12d4d`

```python
from django.contrib import admin

from ..models import ProductTemplate, ProductTemplateOperation


class ProductTemplateOperationInline(admin.TabularInline):
    model = ProductTemplateOperation
    extra = 1
    autocomplete_fields = ("operation_type",)
    fields = (
        "operation_type",
        "is_required",
        "is_optional",
        "default_enabled",
        "sequence_order",
        "active",
        "constraints_json",
    )


@admin.register(ProductTemplate)
class ProductTemplateAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name_uk",
        "product_type",
        "active",
        "sort_order",
        "route_profile",
        "pricing_profile",
    )
    list_filter = ("product_type", "active")
    search_fields = ("code", "name_uk")
    ordering = ("sort_order", "name_uk")
    autocomplete_fields = ("product_type",)
    inlines = [ProductTemplateOperationInline]
```

## `apps/admin/catalog/admin/admin_product_types.py`

- packet_role: `PRIMARY`
- sha256: `aab75d5367cbf22665cac93f17db9ea6ab0e122b1156d33ebef62cf2aa2f8842`

```python
from django.contrib import admin

from ..models import ProductType


@admin.register(ProductType)
class ProductTypeAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name_uk", "active", "sort_order")
    list_filter = ("active",)
    search_fields = ("code", "name_uk")
    ordering = ("sort_order", "name_uk")
```

## `apps/admin/catalog/admin/admin_sizes.py`

- packet_role: `PRIMARY`
- sha256: `9d63af4736584bbcad9ab28c9e3b39b7d3cc403ba6a6944c2e4fa56b0687d406`

```python
# apps/admin/catalog/admin/admin_sizes.py
from django.contrib import admin
from import_export import fields, resources
from import_export.admin import ImportExportModelAdmin

from ..models import ProductKind, Size


class SizeResource(resources.ModelResource):
    # простий lookup по коду виду (замість FK id) — зручно для XLSX
    kind_code = fields.Field(column_name="kind_code")

    class Meta:
        model = Size
        import_id_fields = ("code",)  # upsert по code
        fields = (
            "code",
            "kind_code",
            "width_mm",
            "height_mm",
            "label_uk",
            "label_ru",
            "label_en",
            "name_uk",
            "name_ru",
            "name_en",
            "is_vertical",
        )
        skip_unchanged = True
        report_skipped = True
        use_bulk = True

    def dehydrate_kind_code(self, obj):
        return obj.kind.code if obj.kind else ""

    def before_import_row(self, row, **kwargs):
        # мапимо kind_code → FK
        k = row.get("kind_code")
        if k:
            try:
                row["kind"] = ProductKind.objects.get(code=k).pk
            except ProductKind.DoesNotExist as exc:
                raise ValueError(f"ProductKind with code '{k}' not found") from exc


class SizeAdmin(ImportExportModelAdmin):
    resource_class = SizeResource
    list_display = ("id", "code", "label_uk", "width_mm", "height_mm", "is_vertical")
    search_fields = ("code", "label_uk", "name_uk", "name_en", "name_ru")
    list_filter = ("is_vertical", "kind")


admin.site.register(Size, SizeAdmin)

```

## `apps/admin/catalog/admin/admin_ui.py`

- packet_role: `PRIMARY`
- sha256: `6883995a3b92da5ff9cc691d60bbb0fb03fedebc2eeda6e095ddad55f92056cf`

```python
from django.contrib import admin

from ..models import UiBrand, UiBrandProductTemplateVisibility, UiSkin


class UiBrandProductTemplateVisibilityInline(admin.TabularInline):
    model = UiBrandProductTemplateVisibility
    extra = 1
    autocomplete_fields = ("product_template",)
    fields = (
        "product_template",
        "is_visible",
        "default_enabled",
        "active",
        "sort_order",
    )


@admin.register(UiSkin)
class UiSkinAdmin(admin.ModelAdmin):
    list_display = ("id", "code", "name", "active", "sort_order")
    list_filter = ("active",)
    search_fields = ("code", "name")
    ordering = ("sort_order", "name")


@admin.register(UiBrand)
class UiBrandAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "code",
        "name",
        "region_code",
        "default_locale",
        "default_currency",
        "default_skin",
        "active",
        "sort_order",
    )
    list_filter = ("active", "region_code", "default_locale", "default_currency")
    search_fields = ("code", "name", "region_code")
    autocomplete_fields = ("default_skin",)
    ordering = ("sort_order", "name")
    inlines = [UiBrandProductTemplateVisibilityInline]


@admin.register(UiBrandProductTemplateVisibility)
class UiBrandProductTemplateVisibilityAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "brand",
        "product_template",
        "is_visible",
        "default_enabled",
        "active",
        "sort_order",
    )
    list_filter = ("brand", "is_visible", "default_enabled", "active")
    search_fields = (
        "brand__code",
        "brand__name",
        "product_template__code",
        "product_template__name_uk",
    )
    autocomplete_fields = ("brand", "product_template")
    ordering = ("brand", "sort_order", "product_template")
```

## `apps/admin/catalog/apps.py`

- packet_role: `PRIMARY`
- sha256: `1303b95542213d54521b400febca08f0b0f94aaa4e6b9afcf3412b9f0db51de7`

```python
# python apps/admin/manage.py check
"""
📄 Назва: CatalogConfig (AppConfig)
🧠 Призначення: під час старту імпортує моделі та адмін-модулі.
   Якщо якісь моделі ще не зареєстровані в admin — реєструє «дефолтно».
"""

from __future__ import annotations

from django.apps import AppConfig


class CatalogConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "catalog"
    label = "catalog"
    verbose_name = "Catalog"

    def ready(self) -> None:
        # 1) Імпорт catalog.models запускає автолоадер із п.1
        from django.apps import apps as dj_apps

        # 3) Зареєструємо все, що ще не зареєстроване (дефолтний адмін)
        from django.contrib import admin as dj_admin

        # 2) Імпорт catalog.admin запускає автолоадер із п.2
        from . import (
            admin as _catalog_admin,  # noqa: F401
            models as _catalog_models,  # noqa: F401
        )

        try:
            from import_export.admin import ImportExportModelAdmin as BaseAdmin
            from import_export.resources import modelresource_factory

            _with_ie = True
        except Exception:
            from django.contrib.admin import ModelAdmin as BaseAdmin

            _with_ie = False

        app_cfg = dj_apps.get_app_config(self.label)
        for model in app_cfg.get_models():
            if model in dj_admin.site._registry:
                continue  # уже є кастомний або раніше зареєстрований

            attrs = {
                "__module__": __name__,
                "list_display": tuple(f.name for f in model._meta.concrete_fields[:5]),
                "search_fields": tuple(
                    f.name
                    for f in model._meta.fields
                    if f.get_internal_type() in ("CharField", "TextField")
                )[:3],
            }
            if _with_ie:
                Resource = modelresource_factory(model)
                attrs["resource_classes"] = [Resource]

            AutoAdmin = type(f"{model.__name__}Admin", (BaseAdmin,), attrs)
            dj_admin.site.register(model, AutoAdmin)

```

## `apps/admin/manage.py`

- packet_role: `PRIMARY`
- sha256: `e4cc9a46b95d79142af3f68fc6061a6ab75dc08bdc265bf99abe840c6f386d07`

```python
#!/usr/bin/env python
import os
import sys
from pathlib import Path

if __name__ == "__main__":
    admin_dir = Path(__file__).resolve().parent  # .../app/apps/admin
    repo_root = admin_dir.parents[1]  # .../app

    for path in (str(admin_dir), str(repo_root)):
        if path not in sys.path:
            sys.path.insert(0, path)

    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "calc_admin.settings")

    from django.core.management import execute_from_command_line

    execute_from_command_line(sys.argv)

```

# Supporting dependencies

Included only to interpret Django shell/admin registration semantics. These remain primary evidence for their own P08 subpackets.

## `apps/admin/catalog/management/commands/diag_admin.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `32c45b664e4bc998e4ad73ce8db9b7758c4565abf61c74c50b0485b68832b372`

```python
from django.apps import apps
from django.contrib import admin as dj
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Діагностика адмінки: які додатки/моделі підхоплені"

    def handle(self, *args, **opts):
        self.stdout.write("📦 INSTALLED APPS:")
        for a in apps.get_app_configs():
            self.stdout.write(f"  - {a.label} ({a.name})")

        dj.autodiscover()
        regs = sorted([m.__name__ for m in dj.site._registry])
        self.stdout.write("\n🧾 Зареєстровано в admin.site:")
        for r in regs:
            self.stdout.write(f"  - {r}")

        try:
            import catalog

            self.stdout.write(f"\n✅ catalog loaded from: {catalog.__file__}")
            import catalog.admin as cadmin

            self.stdout.write(f"✅ catalog.admin loaded from: {cadmin.__file__}")
            import catalog.models as cmodels

            upper = [x for x in dir(cmodels) if x[:1].isupper()]
            self.stdout.write(f"✅ catalog.models exported symbols: {upper}")
        except Exception as e:
            self.stderr.write(f"❌ Import error: {e}")

```

## `apps/admin/catalog/management/commands/seed_catalog_foundation.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `ca9587e025657d288da589036af5ce8a3a7e1276e31c8331fbf8cba4717ae6ff`

```python
from __future__ import annotations

from dataclasses import dataclass

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import (
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductTemplateOperation,
    ProductType,
)
from catalog.utils import make_i18n_value


@dataclass(frozen=True, slots=True)
class CategorySeed:
    code: str
    name_uk: str
    description: str
    form_factor: str
    sort_order: int


@dataclass(frozen=True, slots=True)
class OperationSeed:
    code: str
    name_uk: str
    group: str
    handler_code: str
    description: str
    requires_setup: bool
    sort_order: int


@dataclass(frozen=True, slots=True)
class ProductTypeSeed:
    code: str
    name_uk: str
    description: str
    sort_order: int


@dataclass(frozen=True, slots=True)
class TemplateOperationSeed:
    operation_code: str
    is_required: bool
    is_optional: bool
    default_enabled: bool
    sequence_order: int


@dataclass(frozen=True, slots=True)
class ProductTemplateSeed:
    code: str
    name_uk: str
    product_type_code: str
    description: str
    sort_order: int
    allowed_material_categories_json: list[str]
    parameter_schema_json: dict
    ui_schema_json: dict
    route_profile: str
    pricing_profile: str
    operations: tuple[TemplateOperationSeed, ...]


CATEGORIES: tuple[CategorySeed, ...] = (
    CategorySeed(
        code="sheet_paper",
        name_uk="Листовий папір",
        description="Базові листові папери для друку.",
        form_factor="sheet",
        sort_order=10,
    ),
    CategorySeed(
        code="designer_cardstock",
        name_uk="Дизайнерський картон",
        description="Преміальні дизайнерські картони.",
        form_factor="sheet",
        sort_order=20,
    ),
    CategorySeed(
        code="self_adhesive_paper",
        name_uk="Самоклейний папір",
        description="Самоклейні паперові матеріали.",
        form_factor="sheet",
        sort_order=30,
    ),
    CategorySeed(
        code="self_adhesive_film",
        name_uk="Самоклейна плівка",
        description="Самоклейні плівки для друку та порізки.",
        form_factor="roll",
        sort_order=40,
    ),
    CategorySeed(
        code="banner",
        name_uk="Банер",
        description="Рулонні банерні матеріали.",
        form_factor="roll",
        sort_order=50,
    ),
)

OPERATIONS: tuple[OperationSeed, ...] = (
    OperationSeed(
        code="digital_print",
        name_uk="Цифровий друк",
        group="print",
        handler_code="digital_print",
        description="Базовий цифровий друк на листових матеріалах.",
        requires_setup=False,
        sort_order=10,
    ),
    OperationSeed(
        code="uv_print",
        name_uk="UV-друк",
        group="print",
        handler_code="uv_print",
        description="УФ-друк на твердих та спеціальних матеріалах.",
        requires_setup=True,
        sort_order=20,
    ),
    OperationSeed(
        code="eco_solvent_print",
        name_uk="Екосольвентний друк",
        group="print",
        handler_code="eco_solvent_print",
        description="Широкоформатний друк по рулонних матеріалах.",
        requires_setup=True,
        sort_order=30,
    ),
    OperationSeed(
        code="guillotine_cut",
        name_uk="Гільйотинна порізка",
        group="cutting",
        handler_code="guillotine_cut",
        description="Пряма листова порізка.",
        requires_setup=False,
        sort_order=40,
    ),
    OperationSeed(
        code="contour_cut",
        name_uk="Фігурна порізка",
        group="cutting",
        handler_code="contour_cut",
        description="Контурна/фігурна порізка.",
        requires_setup=True,
        sort_order=50,
    ),
    OperationSeed(
        code="lamination",
        name_uk="Ламінація",
        group="finishing",
        handler_code="lamination",
        description="Глянцева або матова ламінація.",
        requires_setup=False,
        sort_order=60,
    ),
    OperationSeed(
        code="foil",
        name_uk="Фольгування",
        group="finishing",
        handler_code="foil",
        description="Нанесення фольги на матеріал.",
        requires_setup=True,
        sort_order=70,
    ),
    OperationSeed(
        code="emboss",
        name_uk="Тиснення",
        group="finishing",
        handler_code="emboss",
        description="Конгревне або блинтове тиснення.",
        requires_setup=True,
        sort_order=80,
    ),
    OperationSeed(
        code="crease",
        name_uk="Біговка",
        group="finishing",
        handler_code="crease",
        description="Підготовка до згину.",
        requires_setup=False,
        sort_order=90,
    ),
)

PRODUCT_TYPES: tuple[ProductTypeSeed, ...] = (
    ProductTypeSeed(
        code="business_card",
        name_uk="Візитка",
        description="Базовий тип для візиток.",
        sort_order=10,
    ),
    ProductTypeSeed(
        code="flyer",
        name_uk="Флаєр",
        description="Листовий рекламний виріб.",
        sort_order=20,
    ),
    ProductTypeSeed(
        code="poster",
        name_uk="Постер",
        description="Плакат або афіша.",
        sort_order=30,
    ),
    ProductTypeSeed(
        code="sticker",
        name_uk="Наклейка",
        description="Самоклейний виріб.",
        sort_order=40,
    ),
)

PRODUCT_TEMPLATES: tuple[ProductTemplateSeed, ...] = (
    ProductTemplateSeed(
        code="business_card_standard",
        name_uk="Візитка стандарт",
        product_type_code="business_card",
        description="Базова конфігурація візитки.",
        sort_order=10,
        allowed_material_categories_json=["sheet_paper", "designer_cardstock"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "cards"},
        route_profile="flat_sheet_print",
        pricing_profile="flat_sheet_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
            TemplateOperationSeed("foil", False, True, False, 50),
            TemplateOperationSeed("emboss", False, True, False, 60),
        ),
    ),
    ProductTemplateSeed(
        code="flyer_standard",
        name_uk="Флаєр стандарт",
        product_type_code="flyer",
        description="Базова конфігурація флаєра.",
        sort_order=20,
        allowed_material_categories_json=["sheet_paper"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "leaflets"},
        route_profile="flat_sheet_print",
        pricing_profile="flat_sheet_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
        ),
    ),
    ProductTemplateSeed(
        code="poster_standard",
        name_uk="Постер стандарт",
        product_type_code="poster",
        description="Базова конфігурація постера.",
        sort_order=30,
        allowed_material_categories_json=["sheet_paper", "banner", "self_adhesive_film"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "wide_format"},
        route_profile="poster_print",
        pricing_profile="poster_simple",
        operations=(
            TemplateOperationSeed("guillotine_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, False, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("eco_solvent_print", False, True, True, 40),
            TemplateOperationSeed("lamination", False, True, False, 50),
        ),
    ),
    ProductTemplateSeed(
        code="sticker_sheet_standard",
        name_uk="Наклейка листова стандарт",
        product_type_code="sticker",
        description="Базова конфігурація наклейки.",
        sort_order=40,
        allowed_material_categories_json=["self_adhesive_paper", "self_adhesive_film"],
        parameter_schema_json={
            "quantity": {"type": "integer", "min": 1},
            "print_mode": {"type": "string"},
        },
        ui_schema_json={"group": "stickers"},
        route_profile="sticker_sheet",
        pricing_profile="sticker_simple",
        operations=(
            TemplateOperationSeed("contour_cut", True, False, True, 10),
            TemplateOperationSeed("digital_print", False, True, True, 20),
            TemplateOperationSeed("uv_print", False, True, False, 30),
            TemplateOperationSeed("lamination", False, True, False, 40),
        ),
    ),
)


class Command(BaseCommand):
    help = "Seed base catalog foundation: categories, operation types, product types, templates."

    @transaction.atomic
    def handle(self, *args, **options):
        created_categories = self._seed_categories()
        created_operations = self._seed_operations()
        created_product_types = self._seed_product_types()
        created_templates, created_template_operations = self._seed_product_templates()

        self.stdout.write(self.style.SUCCESS("✅ Catalog foundation seeded"))
        self.stdout.write(
            f"   Categories: {created_categories} created/updated\n"
            f"   Operations: {created_operations} created/updated\n"
            f"   Product types: {created_product_types} created/updated\n"
            f"   Templates: {created_templates} created/updated\n"
            f"   Template operations: {created_template_operations} created/updated"
        )

    def _seed_categories(self) -> int:
        counter = 0
        for item in CATEGORIES:
            MaterialCategory.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "form_factor": item.form_factor,
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_operations(self) -> int:
        counter = 0
        for item in OPERATIONS:
            OperationType.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "group": item.group,
                    "handler_code": item.handler_code,
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "requires_setup": item.requires_setup,
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_product_types(self) -> int:
        counter = 0
        for item in PRODUCT_TYPES:
            ProductType.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "active": True,
                    "sort_order": item.sort_order,
                },
            )
            counter += 1
        return counter

    def _seed_product_templates(self) -> tuple[int, int]:
        template_counter = 0
        template_operation_counter = 0

        operations_by_code = {
            item.code: item
            for item in OperationType.objects.filter(active=True)
        }
        product_types_by_code = {
            item.code: item
            for item in ProductType.objects.filter(active=True)
        }

        for item in PRODUCT_TEMPLATES:
            product_type = product_types_by_code[item.product_type_code]

            template, _ = ProductTemplate.objects.update_or_create(
                code=item.code,
                defaults={
                    "name_uk": item.name_uk,
                    "name_i18n": make_i18n_value("uk", item.name_uk),
                    "product_type": product_type,
                    "description": item.description,
                    "description_i18n": make_i18n_value("uk", item.description),
                    "active": True,
                    "sort_order": item.sort_order,
                    "allowed_material_categories_json": item.allowed_material_categories_json,
                    "parameter_schema_json": item.parameter_schema_json,
                    "ui_schema_json": item.ui_schema_json,
                    "route_profile": item.route_profile,
                    "pricing_profile": item.pricing_profile,
                },
            )
            template_counter += 1

            operation_codes: list[str] = []
            for op_item in item.operations:
                operation = operations_by_code[op_item.operation_code]
                operation_codes.append(op_item.operation_code)

                ProductTemplateOperation.objects.update_or_create(
                    product_template=template,
                    operation_type=operation,
                    defaults={
                        "is_required": op_item.is_required,
                        "is_optional": op_item.is_optional,
                        "default_enabled": op_item.default_enabled,
                        "sequence_order": op_item.sequence_order,
                        "constraints_json": {},
                        "active": True,
                    },
                )
                template_operation_counter += 1

            ProductTemplateOperation.objects.filter(
                product_template=template
            ).exclude(
                operation_type__code__in=operation_codes
            ).update(active=False)

        return template_counter, template_operation_counter
```

## `apps/admin/catalog/management/commands/seed_catalog_i18n_demo.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `5c9822af6a859eb1687efcacbe2ac0a90dc8d1b3f98a98fca7f97446d7c46a62`

```python
from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Material, MaterialCategory, OperationType, ProductTemplate, ProductType


PRODUCT_TYPE_I18N = {
    "business_card": {
        "name_i18n": {
            "uk": "Візитка",
            "en": "Business Card",
            "pl": "Wizytówka",
            "de": "Visitenkarte",
        },
        "description_i18n": {
            "uk": "Базовий тип для візиток.",
            "en": "Base type for business cards.",
            "pl": "Bazowy typ dla wizytówek.",
            "de": "Basistyp für Visitenkarten.",
        },
    },
    "flyer": {
        "name_i18n": {
            "uk": "Флаєр",
            "en": "Flyer",
            "pl": "Ulotka",
            "de": "Flyer",
        },
        "description_i18n": {
            "uk": "Листовий рекламний виріб.",
            "en": "Leaf advertising product.",
            "pl": "Arkuszowy produkt reklamowy.",
            "de": "Werbeprodukt im Bogenformat.",
        },
    },
    "poster": {
        "name_i18n": {
            "uk": "Постер",
            "en": "Poster",
            "pl": "Plakat",
            "de": "Poster",
        },
        "description_i18n": {
            "uk": "Плакат або афіша.",
            "en": "Poster or billboard print.",
            "pl": "Plakat lub afisz.",
            "de": "Poster oder Aushang.",
        },
    },
    "sticker": {
        "name_i18n": {
            "uk": "Наклейка",
            "en": "Sticker",
            "pl": "Naklejka",
            "de": "Aufkleber",
        },
        "description_i18n": {
            "uk": "Самоклейний виріб.",
            "en": "Self-adhesive product.",
            "pl": "Produkt samoprzylepny.",
            "de": "Selbstklebendes Produkt.",
        },
    },
}

MATERIAL_CATEGORY_I18N = {
    "sheet_paper": {
        "name_i18n": {
            "uk": "Листовий папір",
            "en": "Sheet Paper",
            "pl": "Papier arkuszowy",
            "de": "Bogenpapier",
        },
        "description_i18n": {
            "uk": "Базові листові папери для друку.",
            "en": "Basic sheet papers for printing.",
            "pl": "Podstawowe papiery arkuszowe do druku.",
            "de": "Grundlegende Bogenpapiere zum Drucken.",
        },
    },
    "designer_cardstock": {
        "name_i18n": {
            "uk": "Дизайнерський картон",
            "en": "Designer Cardstock",
            "pl": "Karton ozdobny",
            "de": "Designer-Karton",
        },
        "description_i18n": {
            "uk": "Преміальні дизайнерські картони.",
            "en": "Premium designer cardstocks.",
            "pl": "Premium kartony ozdobne.",
            "de": "Premium-Designer-Kartons.",
        },
    },
    "self_adhesive_paper": {
        "name_i18n": {
            "uk": "Самоклейний папір",
            "en": "Self-Adhesive Paper",
            "pl": "Papier samoprzylepny",
            "de": "Selbstklebendes Papier",
        },
        "description_i18n": {
            "uk": "Самоклейні паперові матеріали.",
            "en": "Self-adhesive paper materials.",
            "pl": "Samoprzylepne materiały papierowe.",
            "de": "Selbstklebende Papiermaterialien.",
        },
    },
    "self_adhesive_film": {
        "name_i18n": {
            "uk": "Самоклейна плівка",
            "en": "Self-Adhesive Film",
            "pl": "Folia samoprzylepna",
            "de": "Selbstklebefolie",
        },
        "description_i18n": {
            "uk": "Самоклейні плівки для друку та порізки.",
            "en": "Self-adhesive films for printing and cutting.",
            "pl": "Folie samoprzylepne do druku i cięcia.",
            "de": "Selbstklebefolien für Druck und Zuschnitt.",
        },
    },
    "banner": {
        "name_i18n": {
            "uk": "Банер",
            "en": "Banner",
            "pl": "Baner",
            "de": "Banner",
        },
        "description_i18n": {
            "uk": "Рулонні банерні матеріали.",
            "en": "Roll banner materials.",
            "pl": "Materiały banerowe w rolkach.",
            "de": "Banner-Materialien auf Rollen.",
        },
    },
}

OPERATION_TYPE_I18N = {
    "digital_print": {
        "name_i18n": {
            "uk": "Цифровий друк",
            "en": "Digital Print",
            "pl": "Druk cyfrowy",
            "de": "Digitaldruck",
        },
        "description_i18n": {
            "uk": "Базовий цифровий друк на листових матеріалах.",
            "en": "Basic digital printing on sheet materials.",
            "pl": "Podstawowy druk cyfrowy na materiałach arkuszowych.",
            "de": "Grundlegender Digitaldruck auf Bogenmaterialien.",
        },
    },
    "uv_print": {
        "name_i18n": {
            "uk": "UV-друк",
            "en": "UV Print",
            "pl": "Druk UV",
            "de": "UV-Druck",
        },
        "description_i18n": {
            "uk": "УФ-друк на твердих та спеціальних матеріалах.",
            "en": "UV printing on rigid and specialty materials.",
            "pl": "Druk UV na materiałach sztywnych i specjalnych.",
            "de": "UV-Druck auf starren und Spezialmaterialien.",
        },
    },
    "eco_solvent_print": {
        "name_i18n": {
            "uk": "Екосольвентний друк",
            "en": "Eco-Solvent Print",
            "pl": "Druk ekosolwentowy",
            "de": "Eco-Solvent-Druck",
        },
        "description_i18n": {
            "uk": "Широкоформатний друк по рулонних матеріалах.",
            "en": "Wide-format printing on roll materials.",
            "pl": "Druk wielkoformatowy na materiałach rolowych.",
            "de": "Großformatdruck auf Rollenmaterialien.",
        },
    },
    "guillotine_cut": {
        "name_i18n": {
            "uk": "Гільйотинна порізка",
            "en": "Guillotine Cut",
            "pl": "Cięcie gilotynowe",
            "de": "Guillotineschnitt",
        },
        "description_i18n": {
            "uk": "Пряма листова порізка.",
            "en": "Straight sheet cutting.",
            "pl": "Proste cięcie arkuszy.",
            "de": "Gerader Bogenschnitt.",
        },
    },
    "contour_cut": {
        "name_i18n": {
            "uk": "Фігурна порізка",
            "en": "Contour Cut",
            "pl": "Cięcie konturowe",
            "de": "Konturschnitt",
        },
        "description_i18n": {
            "uk": "Контурна/фігурна порізка.",
            "en": "Contour or shape cutting.",
            "pl": "Cięcie konturowe lub kształtowe.",
            "de": "Kontur- oder Formschnitt.",
        },
    },
    "lamination": {
        "name_i18n": {
            "uk": "Ламінація",
            "en": "Lamination",
            "pl": "Laminacja",
            "de": "Laminierung",
        },
        "description_i18n": {
            "uk": "Глянцева або матова ламінація.",
            "en": "Gloss or matte lamination.",
            "pl": "Laminacja błyszcząca lub matowa.",
            "de": "Glanz- oder Mattlaminierung.",
        },
    },
    "foil": {
        "name_i18n": {
            "uk": "Фольгування",
            "en": "Foil Stamping",
            "pl": "Złocenie folią",
            "de": "Folienprägung",
        },
        "description_i18n": {
            "uk": "Нанесення фольги на матеріал.",
            "en": "Applying foil to material.",
            "pl": "Nakładanie folii na materiał.",
            "de": "Aufbringen von Folie auf das Material.",
        },
    },
    "emboss": {
        "name_i18n": {
            "uk": "Тиснення",
            "en": "Embossing",
            "pl": "Tłoczenie",
            "de": "Prägung",
        },
        "description_i18n": {
            "uk": "Конгревне або блинтове тиснення.",
            "en": "Raised or blind embossing.",
            "pl": "Tłoczenie wypukłe lub ślepe.",
            "de": "Relief- oder Blindprägung.",
        },
    },
    "crease": {
        "name_i18n": {
            "uk": "Біговка",
            "en": "Creasing",
            "pl": "Bigowanie",
            "de": "Rillen",
        },
        "description_i18n": {
            "uk": "Підготовка до згину.",
            "en": "Preparation for folding.",
            "pl": "Przygotowanie do składania.",
            "de": "Vorbereitung zum Falzen.",
        },
    },
}

PRODUCT_TEMPLATE_I18N = {
    "business_card_standard": {
        "name_i18n": {
            "uk": "Візитка стандарт",
            "en": "Business Card Standard",
            "pl": "Wizytówka standard",
            "de": "Visitenkarte Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація візитки.",
            "en": "Basic business card configuration.",
            "pl": "Podstawowa konfiguracja wizytówki.",
            "de": "Grundkonfiguration der Visitenkarte.",
        },
    },
    "flyer_standard": {
        "name_i18n": {
            "uk": "Флаєр стандарт",
            "en": "Flyer Standard",
            "pl": "Ulotka standard",
            "de": "Flyer Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація флаєра.",
            "en": "Basic flyer configuration.",
            "pl": "Podstawowa konfiguracja ulotki.",
            "de": "Grundkonfiguration des Flyers.",
        },
    },
    "poster_standard": {
        "name_i18n": {
            "uk": "Постер стандарт",
            "en": "Poster Standard",
            "pl": "Plakat standard",
            "de": "Poster Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація постера.",
            "en": "Basic poster configuration.",
            "pl": "Podstawowa konfiguracja plakatu.",
            "de": "Grundkonfiguration des Posters.",
        },
    },
    "sticker_sheet_standard": {
        "name_i18n": {
            "uk": "Наклейка листова стандарт",
            "en": "Sheet Sticker Standard",
            "pl": "Naklejka arkuszowa standard",
            "de": "Bogenaufkleber Standard",
        },
        "description_i18n": {
            "uk": "Базова конфігурація наклейки.",
            "en": "Basic sticker configuration.",
            "pl": "Podstawowa konfiguracja naklejki.",
            "de": "Grundkonfiguration des Aufklebers.",
        },
    },
}

MATERIAL_I18N = {
    "tintoretto_neve_300": {
        "name_i18n": {
            "uk": "Tintoretto Neve 300",
            "en": "Tintoretto Neve 300",
            "pl": "Tintoretto Neve 300",
            "de": "Tintoretto Neve 300",
        },
    },
}


class Command(BaseCommand):
    help = "Seed demo i18n translations for catalog foundation entities."

    @transaction.atomic
    def handle(self, *args, **options):
        updated = 0

        updated += self._apply(ProductType, PRODUCT_TYPE_I18N)
        updated += self._apply(MaterialCategory, MATERIAL_CATEGORY_I18N)
        updated += self._apply(OperationType, OPERATION_TYPE_I18N)
        updated += self._apply(ProductTemplate, PRODUCT_TEMPLATE_I18N)
        updated += self._apply(Material, MATERIAL_I18N)

        self.stdout.write(self.style.SUCCESS(f"✅ Catalog i18n demo seeded: {updated} updated"))

    def _apply(self, model, data: dict[str, dict]) -> int:
        counter = 0
        for code, payload in data.items():
            obj = model.objects.filter(code=code).first()
            if obj is None:
                continue

            for field_name, field_value in payload.items():
                setattr(obj, field_name, field_value)

            obj.save(update_fields=list(payload.keys()))
            counter += 1
        return counter
```

## `apps/admin/catalog/management/commands/seed_catalog_pricing_demo.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `52aeab9937d7f0483b1a6740d9121cfe5acc2a3615d74edb0601908504044901`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import Material, MaterialPrice, OperationPrice, OperationType


@dataclass(frozen=True, slots=True)
class OperationPriceSeed:
    code: str
    setup_price: Decimal
    unit_price: Decimal
    unit: str
    notes: str = ""


OPERATION_PRICES: tuple[OperationPriceSeed, ...] = (
    OperationPriceSeed("digital_print", Decimal("0.00"), Decimal("1.50"), "item"),
    OperationPriceSeed("uv_print", Decimal("80.00"), Decimal("2.20"), "item"),
    OperationPriceSeed("eco_solvent_print", Decimal("120.00"), Decimal("3.00"), "item"),
    OperationPriceSeed("guillotine_cut", Decimal("0.00"), Decimal("0.20"), "item"),
    OperationPriceSeed("contour_cut", Decimal("50.00"), Decimal("0.80"), "item"),
    OperationPriceSeed("lamination", Decimal("0.00"), Decimal("0.70"), "item"),
    OperationPriceSeed("foil", Decimal("150.00"), Decimal("1.50"), "item"),
    OperationPriceSeed("emboss", Decimal("120.00"), Decimal("1.20"), "item"),
    OperationPriceSeed("crease", Decimal("0.00"), Decimal("0.15"), "item"),
)


class Command(BaseCommand):
    help = "Seed demo pricing for operations and sample material."

    @transaction.atomic
    def handle(self, *args, **options):
        operation_counter = 0

        for item in OPERATION_PRICES:
            operation = OperationType.objects.get(code=item.code)
            OperationPrice.objects.update_or_create(
                operation_type=operation,
                defaults={
                    "setup_price": item.setup_price,
                    "unit_price": item.unit_price,
                    "unit": item.unit,
                    "active": True,
                    "notes": item.notes,
                },
            )
            operation_counter += 1

        material_counter = 0
        material = Material.objects.filter(code="tintoretto_neve_300").first()
        if material is not None:
            MaterialPrice.objects.update_or_create(
                material=material,
                defaults={
                    "price": Decimal("6.00"),
                    "unit": "sheet",
                    "waste_percent": Decimal("5.00"),
                    "active": True,
                    "notes": "Demo price for pricing foundation v1.",
                },
            )
            material_counter += 1
            self.stdout.write(
                self.style.SUCCESS("✅ Demo material price seeded for tintoretto_neve_300")
            )
        else:
            self.stdout.write(
                self.style.WARNING("⚠️ Material tintoretto_neve_300 not found, material price skipped")
            )

        self.stdout.write(
            self.style.SUCCESS(
                f"✅ Pricing demo seeded: operations={operation_counter}, materials={material_counter}"
            )
        )
```

## `apps/admin/catalog/management/commands/seed_ui_demo.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `f07ac600b5c1326c969ea768fdceef40be12e97de75dade3e4a53d91669d6693`

```python
from __future__ import annotations

from django.core.management.base import BaseCommand
from django.db import transaction

from catalog.models import ProductTemplate, UiBrand, UiBrandProductTemplateVisibility, UiSkin


SKINS = (
    {
        "code": "light_default",
        "name": "Light Default",
        "theme_json": {"mode": "light", "accent": "blue"},
        "sort_order": 10,
    },
    {
        "code": "light_poland",
        "name": "Light Poland",
        "theme_json": {"mode": "light", "accent": "red"},
        "sort_order": 20,
    },
)

BRANDS = (
    {
        "code": "printmaster_global",
        "name": "PrintMaster Global",
        "region_code": "GLOBAL",
        "default_locale": "en",
        "default_currency": "USD",
        "default_skin_code": "light_default",
        "sort_order": 10,
    },
    {
        "code": "printmaster_ua",
        "name": "PrintMaster Ukraine",
        "region_code": "UA",
        "default_locale": "uk",
        "default_currency": "EUR",
        "default_skin_code": "light_default",
        "sort_order": 20,
    },
    {
        "code": "printmaster_pl",
        "name": "PrintMaster Poland",
        "region_code": "PL",
        "default_locale": "pl",
        "default_currency": "EUR",
        "default_skin_code": "light_poland",
        "sort_order": 30,
    },
)

VISIBILITIES = (
    ("printmaster_global", "business_card_standard", True, True, 10),
    ("printmaster_global", "flyer_standard", True, True, 20),
    ("printmaster_global", "poster_standard", True, True, 30),
    ("printmaster_ua", "business_card_standard", True, True, 10),
    ("printmaster_ua", "flyer_standard", True, True, 20),
    ("printmaster_ua", "sticker_sheet_standard", True, True, 30),
    ("printmaster_pl", "business_card_standard", True, True, 10),
    ("printmaster_pl", "flyer_standard", True, True, 20),
)


class Command(BaseCommand):
    help = "Seed demo UI skins, brands, and brand template visibility."

    @transaction.atomic
    def handle(self, *args, **options):
        self._seed_skins()
        self._seed_brands()
        self._seed_visibilities()
        self.stdout.write(self.style.SUCCESS("✅ UI demo seeded"))

    def _seed_skins(self) -> None:
        for item in SKINS:
            UiSkin.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "theme_json": item["theme_json"],
                    "active": True,
                    "sort_order": item["sort_order"],
                },
            )

    def _seed_brands(self) -> None:
        for item in BRANDS:
            skin = UiSkin.objects.get(code=item["default_skin_code"])
            UiBrand.objects.update_or_create(
                code=item["code"],
                defaults={
                    "name": item["name"],
                    "region_code": item["region_code"],
                    "default_locale": item["default_locale"],
                    "default_currency": item["default_currency"],
                    "default_skin": skin,
                    "settings_json": {},
                    "active": True,
                    "sort_order": item["sort_order"],
                },
            )

    def _seed_visibilities(self) -> None:
        for brand_code, template_code, is_visible, default_enabled, sort_order in VISIBILITIES:
            brand = UiBrand.objects.get(code=brand_code)
            template = ProductTemplate.objects.get(code=template_code)

            UiBrandProductTemplateVisibility.objects.update_or_create(
                brand=brand,
                product_template=template,
                defaults={
                    "is_visible": is_visible,
                    "default_enabled": default_enabled,
                    "active": True,
                    "sort_order": sort_order,
                },
            )
```

## `apps/admin/catalog/management/commands/sync_catalog_from_library.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `e9b2586af2ec16a9121d2b2d323eb1fd2b5078e7c99a3fb97cbb4b53a5b70598`

```python
from __future__ import annotations

from datetime import datetime

from django.core.management.base import BaseCommand

from catalog.services.catalog_sync import run_catalog_sync
from catalog.services.catalog_sync_alerts import notify_catalog_sync_issues
from catalog.services.library_client_fake import FakeLibraryCatalogClient
from catalog.services.library_client_http import LibraryHttpClient


class Command(BaseCommand):
    help = "Sync catalog reference data from Library service"

    def add_arguments(self, parser):
        parser.add_argument(
            "--source",
            default="fake",
            choices=["fake", "http"],
            help="Library source adapter",
        )
        parser.add_argument(
            "--mode",
            default="full",
            choices=["full", "incremental"],
            help="Sync mode",
        )
        parser.add_argument(
            "--since",
            default="",
            help="ISO datetime for incremental sync, e.g. 2026-05-19T10:00:00+00:00",
        )

    def handle(self, *args, **options):
        source = options["source"]
        mode = options["mode"]
        since_raw = options["since"].strip()

        since = datetime.fromisoformat(since_raw) if since_raw else None

        if source == "fake":
            client = FakeLibraryCatalogClient()
        elif source == "http":
            client = LibraryHttpClient()
        else:
            raise ValueError(f"Unsupported source: {source}")

        run = run_catalog_sync(client=client, sync_mode=mode, since=since)
        notify_catalog_sync_issues(run)

        self.stdout.write(self.style.SUCCESS("✅ Catalog sync completed"))
        self.stdout.write(
            f"Run: {run.public_id} | status={run.status} | "
            f"created={run.created_count} updated={run.updated_count} "
            f"skipped={run.skipped_count} errors={run.error_count}"
        )
```

## `apps/admin/catalog/migrations/0001_initial.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `1e482ab1cd4ea8453799be7c6caca0b53c002bb7dc948767836710924be3d7d9`

```python
# Generated by Django 5.2.13 on 2026-05-09 13:28

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="FinishingKind",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
            ],
            options={
                "verbose_name": "Finishing Kind",
                "verbose_name_plural": "Finishing Kind",
                "db_table": "finishing_kind",
            },
        ),
        migrations.CreateModel(
            name="MaterialCategory",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                (
                    "form_factor",
                    models.CharField(
                        choices=[("sheet", "Sheet"), ("roll", "Roll"), ("other", "Other")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Material category",
                "verbose_name_plural": "Material categories",
                "db_table": "material_categories",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="OperationType",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                (
                    "group",
                    models.CharField(
                        choices=[
                            ("print", "Print"),
                            ("finishing", "Finishing"),
                            ("cutting", "Cutting"),
                            ("assembly", "Assembly"),
                            ("service", "Service"),
                        ],
                        db_index=True,
                        max_length=32,
                    ),
                ),
                ("handler_code", models.CharField(max_length=64, unique=True)),
                ("description", models.TextField(blank=True, default="")),
                ("requires_setup", models.BooleanField(default=False)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Operation type",
                "verbose_name_plural": "Operation types",
                "db_table": "operation_types",
                "ordering": ["group", "sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="ProductKindName",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
            ],
            options={
                "verbose_name": "Product kind name",
                "verbose_name_plural": "Product kind names",
                "db_table": "product_kind_names",
            },
        ),
        migrations.CreateModel(
            name="ProductTemplate",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                ("allowed_material_categories_json", models.JSONField(blank=True, default=list)),
                ("parameter_schema_json", models.JSONField(blank=True, default=dict)),
                ("ui_schema_json", models.JSONField(blank=True, default=dict)),
                ("route_profile", models.CharField(blank=True, default="", max_length=64)),
                ("pricing_profile", models.CharField(blank=True, default="", max_length=64)),
            ],
            options={
                "verbose_name": "Product template",
                "verbose_name_plural": "Product templates",
                "db_table": "product_templates",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="ProductType",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                ("description", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "Product type",
                "verbose_name_plural": "Product types",
                "db_table": "product_types",
                "ordering": ["sort_order", "name_uk"],
            },
        ),
        migrations.CreateModel(
            name="Material",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name_uk", models.CharField(max_length=255)),
                (
                    "form_factor",
                    models.CharField(
                        choices=[("sheet", "Sheet"), ("roll", "Roll"), ("other", "Other")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                ("density_gsm", models.PositiveIntegerField(blank=True, null=True)),
                ("thickness_um", models.PositiveIntegerField(blank=True, null=True)),
                (
                    "width_mm",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
                ),
                (
                    "height_mm",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=10, null=True),
                ),
                ("vendor_name", models.CharField(blank=True, default="", max_length=255)),
                ("is_printable", models.BooleanField(db_index=True, default=True)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("metadata_json", models.JSONField(blank=True, default=dict)),
                (
                    "category",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="materials",
                        to="catalog.materialcategory",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material",
                "verbose_name_plural": "Materials",
                "db_table": "materials",
                "ordering": ["name_uk"],
            },
        ),
        migrations.CreateModel(
            name="MaterialOperationCapability",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_allowed", models.BooleanField(db_index=True, default=True)),
                ("priority", models.PositiveIntegerField(db_index=True, default=100)),
                ("constraints_json", models.JSONField(blank=True, default=dict)),
                ("notes", models.TextField(blank=True, default="")),
                ("active", models.BooleanField(db_index=True, default=True)),
                (
                    "material",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="operation_capabilities",
                        to="catalog.material",
                    ),
                ),
                (
                    "operation_type",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="material_capabilities",
                        to="catalog.operationtype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material operation capability",
                "verbose_name_plural": "Material operation capabilities",
                "db_table": "material_operation_capabilities",
                "ordering": ["material_id", "priority", "operation_type_id"],
            },
        ),
        migrations.CreateModel(
            name="ProductTemplateOperation",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_required", models.BooleanField(db_index=True, default=False)),
                ("is_optional", models.BooleanField(db_index=True, default=True)),
                ("default_enabled", models.BooleanField(default=False)),
                ("sequence_order", models.PositiveIntegerField(db_index=True, default=100)),
                ("constraints_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                (
                    "operation_type",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_operations",
                        to="catalog.operationtype",
                    ),
                ),
                (
                    "product_template",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_operations",
                        to="catalog.producttemplate",
                    ),
                ),
            ],
            options={
                "verbose_name": "Product template operation",
                "verbose_name_plural": "Product template operations",
                "db_table": "product_template_operations",
                "ordering": ["product_template_id", "sequence_order", "operation_type_id"],
            },
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="product_type",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="templates",
                to="catalog.producttype",
            ),
        ),
        migrations.CreateModel(
            name="Size",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("width_mm", models.PositiveIntegerField()),
                ("height_mm", models.PositiveIntegerField()),
                ("label_uk", models.CharField(max_length=255)),
                ("label_ru", models.CharField(blank=True, default="", max_length=255)),
                ("label_en", models.CharField(blank=True, default="", max_length=255)),
                ("name_uk", models.CharField(blank=True, default="", max_length=255)),
                ("name_ru", models.CharField(blank=True, default="", max_length=255)),
                ("name_en", models.CharField(blank=True, default="", max_length=255)),
                ("is_vertical", models.BooleanField(default=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                (
                    "kind",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="sizes",
                        to="catalog.producttype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Size",
                "verbose_name_plural": "Sizes",
                "db_table": "sizes",
            },
        ),
        migrations.CreateModel(
            name="MaterialAlias",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("alias", models.CharField(db_index=True, max_length=255)),
                (
                    "material",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="aliases",
                        to="catalog.material",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material alias",
                "verbose_name_plural": "Material aliases",
                "db_table": "material_aliases",
                "unique_together": {("material", "alias")},
            },
        ),
        migrations.AddIndex(
            model_name="material",
            index=models.Index(fields=["category", "active"], name="materials_categor_b1430c_idx"),
        ),
        migrations.AddIndex(
            model_name="material",
            index=models.Index(
                fields=["form_factor", "active"], name="materials_form_fa_5fe84b_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="materialoperationcapability",
            index=models.Index(
                fields=["material", "active"], name="material_op_materia_98926c_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="materialoperationcapability",
            index=models.Index(
                fields=["operation_type", "active"], name="material_op_operati_db50c0_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="materialoperationcapability",
            constraint=models.UniqueConstraint(
                fields=("material", "operation_type"), name="uq_material_operation_capability"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplateoperation",
            index=models.Index(
                fields=["product_template", "active"], name="product_tem_product_f4b456_idx"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplateoperation",
            index=models.Index(
                fields=["operation_type", "active"], name="product_tem_operati_97354b_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="producttemplateoperation",
            constraint=models.UniqueConstraint(
                fields=("product_template", "operation_type"), name="uq_product_template_operation"
            ),
        ),
        migrations.AddIndex(
            model_name="producttemplate",
            index=models.Index(
                fields=["product_type", "active"], name="product_tem_product_fe1ff5_idx"
            ),
        ),
        migrations.AddConstraint(
            model_name="size",
            constraint=models.UniqueConstraint(fields=("code",), name="uq_sizes_code"),
        ),
    ]

```

## `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `584c82987608be09b19a0e09cb294da9d93ae82e180529db28084d9eec8a4101`

```python
# Generated by Django 5.2.13 on 2026-05-13 11:28

import django.db.models.deletion
from decimal import Decimal
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0001_initial"),
    ]

    operations = [
        migrations.CreateModel(
            name="MaterialPrice",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("price", models.DecimalField(decimal_places=2, max_digits=12)),
                (
                    "unit",
                    models.CharField(
                        choices=[("item", "Item"), ("sheet", "Sheet"), ("order", "Order")],
                        db_index=True,
                        default="sheet",
                        max_length=16,
                    ),
                ),
                (
                    "waste_percent",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=5),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("notes", models.TextField(blank=True, default="")),
                (
                    "material",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="price",
                        to="catalog.material",
                    ),
                ),
            ],
            options={
                "verbose_name": "Material price",
                "verbose_name_plural": "Material prices",
                "db_table": "material_prices",
                "ordering": ["material__name_uk"],
            },
        ),
        migrations.CreateModel(
            name="OperationPrice",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "setup_price",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=12),
                ),
                (
                    "unit_price",
                    models.DecimalField(decimal_places=2, default=Decimal("0.00"), max_digits=12),
                ),
                (
                    "unit",
                    models.CharField(
                        choices=[("item", "Item"), ("sheet", "Sheet"), ("order", "Order")],
                        db_index=True,
                        default="item",
                        max_length=16,
                    ),
                ),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("notes", models.TextField(blank=True, default="")),
                (
                    "operation_type",
                    models.OneToOneField(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="price",
                        to="catalog.operationtype",
                    ),
                ),
            ],
            options={
                "verbose_name": "Operation price",
                "verbose_name_plural": "Operation prices",
                "db_table": "operation_prices",
                "ordering": [
                    "operation_type__group",
                    "operation_type__sort_order",
                    "operation_type__name_uk",
                ],
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0003_material_name_i18n_materialcategory_description_i18n_and_more.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `8e305f36a6e4746b365ec544e169888050825b49e2da128f594b39abecd7d1b8`

```python
# Generated by Django 5.2.13 on 2026-05-14 08:12

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0002_materialprice_operationprice"),
    ]

    operations = [
        migrations.AddField(
            model_name="material",
            name="name_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="description_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="name_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="description_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="name_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="description_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="name_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="producttype",
            name="description_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
        migrations.AddField(
            model_name="producttype",
            name="name_i18n",
            field=models.JSONField(blank=True, default=dict),
        ),
    ]

```

## `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `14e666e8e07b29d77f23c56dfcf46fa6c128cb7e6af66979f732c8bfe40da500`

```python
# Generated by Django 5.2.13 on 2026-05-14 08:12

from __future__ import annotations

from django.db import migrations


def backfill_i18n_fields(apps, schema_editor):
    specs = [
        ("catalog", "ProductType", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "MaterialCategory", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "Material", "name_uk", "name_i18n", None, None),
        ("catalog", "OperationType", "name_uk", "name_i18n", "description", "description_i18n"),
        ("catalog", "ProductTemplate", "name_uk", "name_i18n", "description", "description_i18n"),
    ]

    for app_label, model_name, old_name_field, new_name_field, old_desc_field, new_desc_field in specs:
        model = apps.get_model(app_label, model_name)

        for obj in model.objects.all():
            update_fields: list[str] = []

            current_name_i18n = getattr(obj, new_name_field, None) or {}
            old_name_value = getattr(obj, old_name_field, "") or ""
            if not current_name_i18n and old_name_value:
                setattr(obj, new_name_field, {"uk": old_name_value})
                update_fields.append(new_name_field)

            if old_desc_field and new_desc_field:
                current_desc_i18n = getattr(obj, new_desc_field, None) or {}
                old_desc_value = getattr(obj, old_desc_field, "") or ""
                if not current_desc_i18n and old_desc_value:
                    setattr(obj, new_desc_field, {"uk": old_desc_value})
                    update_fields.append(new_desc_field)

            if update_fields:
                obj.save(update_fields=update_fields)


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0003_material_name_i18n_materialcategory_description_i18n_and_more"),  # <- тут постав generated migration з AddField
    ]

    operations = [
        migrations.RunPython(backfill_i18n_fields, migrations.RunPython.noop),
    ]

```

## `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `9a68ce9ee34b4dd23159e3f7993879306d4947989c40a12abb66f66e1a27bd31`

```python
# Generated by Django 5.2.13 on 2026-05-14 14:11

import django.db.models.deletion
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0004_backfill_i18n_fields"),
    ]

    operations = [
        migrations.CreateModel(
            name="UiSkin",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name", models.CharField(max_length=255)),
                ("theme_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
            ],
            options={
                "verbose_name": "UI skin",
                "verbose_name_plural": "UI skins",
                "db_table": "ui_skins",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="UiBrand",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("code", models.CharField(db_index=True, max_length=64, unique=True)),
                ("name", models.CharField(max_length=255)),
                (
                    "region_code",
                    models.CharField(blank=True, db_index=True, default="", max_length=16),
                ),
                ("default_locale", models.CharField(default="en", max_length=16)),
                ("default_currency", models.CharField(default="USD", max_length=8)),
                ("settings_json", models.JSONField(blank=True, default=dict)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                (
                    "default_skin",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="brands",
                        to="catalog.uiskin",
                    ),
                ),
            ],
            options={
                "verbose_name": "UI brand",
                "verbose_name_plural": "UI brands",
                "db_table": "ui_brands",
                "ordering": ["sort_order", "name"],
            },
        ),
        migrations.CreateModel(
            name="UiBrandProductTemplateVisibility",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("is_visible", models.BooleanField(db_index=True, default=True)),
                ("default_enabled", models.BooleanField(db_index=True, default=True)),
                ("active", models.BooleanField(db_index=True, default=True)),
                ("sort_order", models.PositiveIntegerField(db_index=True, default=100)),
                (
                    "brand",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="template_visibilities",
                        to="catalog.uibrand",
                    ),
                ),
                (
                    "product_template",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="brand_visibilities",
                        to="catalog.producttemplate",
                    ),
                ),
            ],
            options={
                "verbose_name": "UI brand product template visibility",
                "verbose_name_plural": "UI brand product template visibilities",
                "db_table": "ui_brand_product_template_visibilities",
                "ordering": ["brand_id", "sort_order", "product_template_id"],
                "indexes": [
                    models.Index(fields=["brand", "active"], name="ui_brand_pr_brand_i_6b1cee_idx"),
                    models.Index(
                        fields=["product_template", "active"], name="ui_brand_pr_product_5fd2fc_idx"
                    ),
                ],
                "constraints": [
                    models.UniqueConstraint(
                        fields=("brand", "product_template"),
                        name="uq_ui_brand_product_template_visibility",
                    )
                ],
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0006_calculationjob.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `1ab3d06eaa44afa678d54746dffcb9e2c25a9a2b74fba66ac1105c73188a30ef`

```python
# Generated by Django 5.2.13 on 2026-05-14 14:48

import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0005_uiskin_uibrand_uibrandproducttemplatevisibility"),
    ]

    operations = [
        migrations.CreateModel(
            name="CalculationJob",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "source",
                    models.CharField(
                        choices=[("manual", "Manual"), ("external", "External")],
                        db_index=True,
                        default="manual",
                        max_length=16,
                    ),
                ),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("pending", "Pending"),
                            ("completed", "Completed"),
                            ("failed", "Failed"),
                        ],
                        db_index=True,
                        default="pending",
                        max_length=16,
                    ),
                ),
                (
                    "brand_code",
                    models.CharField(blank=True, db_index=True, default="", max_length=64),
                ),
                (
                    "customer_ref",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "external_order_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "external_customer_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                (
                    "idempotency_key",
                    models.CharField(
                        blank=True, db_index=True, max_length=128, null=True, unique=True
                    ),
                ),
                ("product_template_code", models.CharField(db_index=True, max_length=64)),
                ("material_code", models.CharField(db_index=True, max_length=64)),
                ("quantity", models.PositiveIntegerField()),
                ("selected_operation_codes_json", models.JSONField(blank=True, default=list)),
                ("locale", models.CharField(default="en", max_length=16)),
                ("currency", models.CharField(default="USD", max_length=8)),
                ("request_payload_json", models.JSONField(blank=True, default=dict)),
                ("normalized_request_json", models.JSONField(blank=True, default=dict)),
                ("human_report_json", models.JSONField(blank=True, default=dict)),
                ("external_report_json", models.JSONField(blank=True, default=dict)),
                (
                    "subtotal",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
                ),
                (
                    "total",
                    models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True),
                ),
                ("error_message", models.TextField(blank=True, default="")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
                ("finished_at", models.DateTimeField(blank=True, db_index=True, null=True)),
            ],
            options={
                "verbose_name": "Calculation job",
                "verbose_name_plural": "Calculation jobs",
                "db_table": "calculation_jobs",
                "ordering": ["-created_at"],
                "indexes": [
                    models.Index(
                        fields=["source", "status", "created_at"],
                        name="calculation_source_1409b8_idx",
                    ),
                    models.Index(
                        fields=["external_order_id", "created_at"],
                        name="calculation_externa_21e649_idx",
                    ),
                    models.Index(
                        fields=["brand_code", "created_at"], name="calculation_brand_c_fe5117_idx"
                    ),
                ],
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0007_configuratordraft.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `66453bbd0c93533ec243f9a12d571ff4ad29d1aa797b04607ecf2e80ae58acde`

```python
# Generated by Django 5.2.13 on 2026-05-18 15:10

import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0006_calculationjob"),
    ]

    operations = [
        migrations.CreateModel(
            name="ConfiguratorDraft",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("draft", "Draft"),
                            ("quoted", "Quoted"),
                            ("submitted", "Submitted"),
                        ],
                        db_index=True,
                        default="draft",
                        max_length=16,
                    ),
                ),
                ("brand_code", models.CharField(blank=True, default="", max_length=64)),
                ("product_template_code", models.CharField(blank=True, default="", max_length=128)),
                ("material_code", models.CharField(blank=True, default="", max_length=128)),
                ("quantity", models.PositiveIntegerField(blank=True, null=True)),
                ("selected_operation_codes_json", models.JSONField(blank=True, default=list)),
                ("locale", models.CharField(blank=True, default="", max_length=16)),
                ("currency", models.CharField(blank=True, default="", max_length=8)),
                ("client_meta_json", models.JSONField(blank=True, default=dict)),
                ("state_json", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "db_table": "configurator_drafts",
                "ordering": ("-updated_at",),
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c36b204c7bf75b7b1b63d72bf97530ec5a05b796cc5632e796bca9a80154dde2`

```python
# Generated by Django 5.2.13 on 2026-05-18 16:12

import django.db.models.deletion
import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0007_configuratordraft"),
    ]

    operations = [
        migrations.CreateModel(
            name="CatalogSyncRun",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "source_system",
                    models.CharField(db_index=True, default="library", max_length=32),
                ),
                ("sync_mode", models.CharField(default="full", max_length=32)),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("started", "Started"),
                            ("success", "Success"),
                            ("partial", "Partial"),
                            ("failed", "Failed"),
                        ],
                        db_index=True,
                        default="started",
                        max_length=16,
                    ),
                ),
                ("created_count", models.PositiveIntegerField(default=0)),
                ("updated_count", models.PositiveIntegerField(default=0)),
                ("skipped_count", models.PositiveIntegerField(default=0)),
                ("error_count", models.PositiveIntegerField(default=0)),
                ("started_at", models.DateTimeField(auto_now_add=True)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
                ("meta_json", models.JSONField(blank=True, default=dict)),
            ],
            options={
                "db_table": "catalog_sync_runs",
                "ordering": ("-started_at",),
            },
        ),
        migrations.AddField(
            model_name="material",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="material",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="material",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="materialcategory",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="operationtype",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="producttype",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="producttype",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="producttype",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="external_id",
            field=models.CharField(blank=True, db_index=True, default="", max_length=128),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="source_system",
            field=models.CharField(
                choices=[("local", "Local"), ("library", "Library")],
                db_index=True,
                default="local",
                max_length=16,
            ),
        ),
        migrations.AddField(
            model_name="uibrand",
            name="source_updated_at",
            field=models.DateTimeField(blank=True, null=True),
        ),
        migrations.CreateModel(
            name="CatalogSyncIssue",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                ("entity_type", models.CharField(db_index=True, max_length=64)),
                (
                    "external_id",
                    models.CharField(blank=True, db_index=True, default="", max_length=128),
                ),
                ("code", models.CharField(db_index=True, max_length=64)),
                ("message", models.TextField()),
                ("payload_json", models.JSONField(blank=True, default=dict)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                (
                    "run",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.CASCADE,
                        related_name="issues",
                        to="catalog.catalogsyncrun",
                    ),
                ),
            ],
            options={
                "db_table": "catalog_sync_issues",
                "ordering": ("-created_at",),
            },
        ),
    ]

```

## `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a88f552c740bb7b95f3aed33e14492b6d955645f2de0d43ece4248d812cca4c9`

```python
# Generated by Django 5.2.13 on 2026-05-19 15:33

import uuid
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0008_catalogsyncrun_material_external_id_and_more"),
    ]

    operations = [
        migrations.CreateModel(
            name="ImpositionJob",
            fields=[
                (
                    "id",
                    models.BigAutoField(
                        auto_created=True, primary_key=True, serialize=False, verbose_name="ID"
                    ),
                ),
                (
                    "public_id",
                    models.UUIDField(
                        db_index=True, default=uuid.uuid4, editable=False, unique=True
                    ),
                ),
                (
                    "status",
                    models.CharField(
                        choices=[
                            ("pending", "Pending"),
                            ("completed", "Completed"),
                            ("failed", "Failed"),
                            ("manual_required", "Manual Required"),
                        ],
                        db_index=True,
                        default="pending",
                        max_length=32,
                    ),
                ),
                ("engine_code", models.CharField(blank=True, default="mock", max_length=64)),
                ("layout_mode", models.CharField(blank=True, default="none", max_length=32)),
                ("product_template_code", models.CharField(blank=True, default="", max_length=128)),
                ("material_code", models.CharField(blank=True, default="", max_length=128)),
                ("quantity", models.PositiveIntegerField(default=0)),
                ("request_json", models.JSONField(blank=True, default=dict)),
                ("result_json", models.JSONField(blank=True, default=dict)),
                ("input_file_path", models.TextField(blank=True, default="")),
                ("output_file_path", models.TextField(blank=True, default="")),
                ("message", models.TextField(blank=True, default="")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("finished_at", models.DateTimeField(blank=True, null=True)),
            ],
            options={
                "db_table": "imposition_jobs",
                "ordering": ("-created_at",),
            },
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="allowed_layout_modes_json",
            field=models.JSONField(blank=True, default=list),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="layout_profile",
            field=models.CharField(
                choices=[
                    ("none", "None"),
                    ("n_up", "N-up"),
                    ("step_repeat", "Step & Repeat"),
                    ("manual", "Manual"),
                ],
                default="none",
                max_length=32,
            ),
        ),
        migrations.AddField(
            model_name="producttemplate",
            name="requires_imposition",
            field=models.BooleanField(default=False),
        ),
    ]

```

## `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `33509c212058b53f99fc58ae02253b80d281ddee22b346b08ec0f16e287ba777`

```python
# Generated by Django 5.2.13 on 2026-06-02 09:02

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("catalog", "0009_impositionjob_and_more"),
    ]

    operations = [
        migrations.AlterField(
            model_name="configuratordraft",
            name="status",
            field=models.CharField(
                choices=[("draft", "Draft"), ("quoted", "Quoted"), ("submitted", "Submitted")],
                db_index=True,
                default="draft",
                max_length=32,
            ),
        ),
    ]

```

## `apps/admin/catalog/models.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `166e5fb1c595ea98834dc2dcbc19eadffb22aa07f31125f1e712e6280a13991a`

```python
"""
Єдина точка входу для моделей каталогу.

Автоматично імпортує всі модулі з `models_catalog`
і експортує всі Django-моделі в namespace `catalog.models`.

Після цього в admin-модулях можна робити:
    from ..models import Size, ProductKind
"""

from __future__ import annotations

import importlib
import inspect
import pkgutil

from django.db import models as django_models

from . import models_catalog as _models_catalog

__all__: list[str] = []


def _is_django_model(obj: object) -> bool:
    """Перевіряє, чи об'єкт є класом Django-моделі."""
    return (
        inspect.isclass(obj)
        and issubclass(obj, django_models.Model)
        and obj is not django_models.Model
    )


for _info in pkgutil.iter_modules(
    _models_catalog.__path__,
    _models_catalog.__name__ + ".",
):
    _module = importlib.import_module(_info.name)

    for _name, _value in vars(_module).items():
        if not _is_django_model(_value):
            continue

        if _name in globals() and globals()[_name] is not _value:
            raise RuntimeError(f"Duplicate model export detected in catalog.models: {_name}")

        globals()[_name] = _value
        __all__.append(_name)

```

## `apps/admin/catalog/models_catalog/__init__.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `51b8d39220df40787dfb4420d1c70de9cd123605f260e6602a4c7c9406555ef1`

```python
from .model_configurator_draft import ConfiguratorDraft
from .model_catalog_sync import CatalogSyncIssue, CatalogSyncRun
from .model_sync_metadata import SyncSourceSystem
from .model_imposition_job import ImpositionJob
```

## `apps/admin/catalog/models_catalog/model_calculation_jobs.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `92bbd56497f2ffae45152cc721595f3f657e9bbe9a6cebc02496cf5314abfac8`

```python
from __future__ import annotations

from uuid import uuid4

from django.db import models


class CalculationSource(models.TextChoices):
    MANUAL = "manual", "Manual"
    EXTERNAL = "external", "External"


class CalculationStatus(models.TextChoices):
    PENDING = "pending", "Pending"
    COMPLETED = "completed", "Completed"
    FAILED = "failed", "Failed"


class CalculationJob(models.Model):
    public_id = models.UUIDField(default=uuid4, unique=True, editable=False, db_index=True)

    source = models.CharField(
        max_length=16,
        choices=CalculationSource.choices,
        default=CalculationSource.MANUAL,
        db_index=True,
    )
    status = models.CharField(
        max_length=16,
        choices=CalculationStatus.choices,
        default=CalculationStatus.PENDING,
        db_index=True,
    )

    brand_code = models.CharField(max_length=64, blank=True, default="", db_index=True)
    customer_ref = models.CharField(max_length=128, blank=True, default="", db_index=True)

    external_order_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    external_customer_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    idempotency_key = models.CharField(
        max_length=128,
        null=True,
        blank=True,
        unique=True,
        db_index=True,
    )

    product_template_code = models.CharField(max_length=64, db_index=True)
    material_code = models.CharField(max_length=64, db_index=True)
    quantity = models.PositiveIntegerField()

    selected_operation_codes_json = models.JSONField(default=list, blank=True)

    locale = models.CharField(max_length=16, default="en")
    currency = models.CharField(max_length=8, default="USD")

    request_payload_json = models.JSONField(default=dict, blank=True)
    normalized_request_json = models.JSONField(default=dict, blank=True)

    human_report_json = models.JSONField(default=dict, blank=True)
    external_report_json = models.JSONField(default=dict, blank=True)

    subtotal = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    total = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)

    error_message = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    finished_at = models.DateTimeField(null=True, blank=True, db_index=True)

    class Meta:
        db_table = "calculation_jobs"
        verbose_name = "Calculation job"
        verbose_name_plural = "Calculation jobs"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["source", "status", "created_at"]),
            models.Index(fields=["external_order_id", "created_at"]),
            models.Index(fields=["brand_code", "created_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.public_id} [{self.source}:{self.status}]"
```

## `apps/admin/catalog/models_catalog/model_catalog_sync.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `93a34825a5c2ba3a228f65ac56edf552441ba2ad07a9560cc06fccc9a5a35fc2`

```python
from __future__ import annotations

import uuid

from django.db import models


class CatalogSyncRun(models.Model):
    class Status(models.TextChoices):
        STARTED = "started", "Started"
        SUCCESS = "success", "Success"
        PARTIAL = "partial", "Partial"
        FAILED = "failed", "Failed"

    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)
    source_system = models.CharField(max_length=32, default="library", db_index=True)
    sync_mode = models.CharField(max_length=32, default="full")
    status = models.CharField(
        max_length=16,
        choices=Status.choices,
        default=Status.STARTED,
        db_index=True,
    )

    created_count = models.PositiveIntegerField(default=0)
    updated_count = models.PositiveIntegerField(default=0)
    skipped_count = models.PositiveIntegerField(default=0)
    error_count = models.PositiveIntegerField(default=0)

    started_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    meta_json = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "catalog_sync_runs"
        ordering = ("-started_at",)

    def __str__(self) -> str:
        return f"{self.public_id} ({self.status})"


class CatalogSyncIssue(models.Model):
    run = models.ForeignKey(
        CatalogSyncRun,
        on_delete=models.CASCADE,
        related_name="issues",
    )

    entity_type = models.CharField(max_length=64, db_index=True)
    external_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    code = models.CharField(max_length=64, db_index=True)
    message = models.TextField()
    payload_json = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "catalog_sync_issues"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.entity_type}:{self.external_id} [{self.code}]"
```

## `apps/admin/catalog/models_catalog/model_configurator_draft.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `18d56dbc3593f97a80c475ceb7c2bed7b0ae643561b0422a0a3b8b18927c11d1`

```python
from __future__ import annotations

import uuid

from django.db import models


class ConfiguratorDraft(models.Model):
    class Status(models.TextChoices):
        DRAFT = "draft", "Draft"
        QUOTED = "quoted", "Quoted"
        SUBMITTED = "submitted", "Submitted"

    public_id = models.UUIDField(
        default=uuid.uuid4,
        unique=True,
        editable=False,
        db_index=True,
    )

    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.DRAFT,
        db_index=True,
    )

    brand_code = models.CharField(max_length=64, blank=True, default="")
    product_template_code = models.CharField(max_length=128, blank=True, default="")
    material_code = models.CharField(max_length=128, blank=True, default="")

    quantity = models.PositiveIntegerField(null=True, blank=True)

    selected_operation_codes_json = models.JSONField(default=list, blank=True)

    locale = models.CharField(max_length=16, blank=True, default="")
    currency = models.CharField(max_length=8, blank=True, default="")

    client_meta_json = models.JSONField(default=dict, blank=True)
    state_json = models.JSONField(default=dict, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "configurator_drafts"
        ordering = ("-updated_at",)

    def __str__(self) -> str:
        return f"{self.public_id} ({self.status})"
```

## `apps/admin/catalog/models_catalog/model_finishing_kind.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `be2206f16d2ff2344cd2ceecbf355784c9fac5edca63f76a82c3667e80aea449`

```python
# apps/admin/models_catalog/model_finishing_kind.py
from django.db import models


class FinishingKind(models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)

    class Meta:
        db_table = "finishing_kind"
        verbose_name = "Finishing Kind"
        verbose_name_plural = "Finishing Kind"

    def __str__(self):
        return self.name_uk

```

## `apps/admin/catalog/models_catalog/model_material_aliases.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `3ee8ee8291448dbd42c4c6db01ab93f2140d8a34e1e4b782edd559cd9f927cc7`

```python
# apps/admin/catalog/models/model_material_aliases.py
from django.db import models


class MaterialAlias(models.Model):
    material = models.ForeignKey(
        "catalog.Material", on_delete=models.CASCADE, related_name="aliases"
    )
    alias = models.CharField(max_length=255, db_index=True)

    class Meta:
        db_table = "material_aliases"
        verbose_name = "Material alias"
        verbose_name_plural = "Material aliases"
        unique_together = [("material", "alias")]

    def __str__(self):
        return f"{self.material} → {self.alias}"

```

## `apps/admin/catalog/models_catalog/model_material_categories.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `64085adebc8870a1a6b103b39f46d27fdfd43df4a8bb4a9601d94aa028cfa906`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin

class FormFactor(models.TextChoices):
    SHEET = "sheet", "Sheet"
    ROLL = "roll", "Roll"
    OTHER = "other", "Other"


class MaterialCategory(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    form_factor = models.CharField(
        max_length=16,
        choices=FormFactor.choices,
        default=FormFactor.SHEET,
        db_index=True,
    )
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "material_categories"
        verbose_name = "Material category"
        verbose_name_plural = "Material categories"
        ordering = ["sort_order", "name_uk"]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_material_operation_capabilities.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2e0c6bd1a51a7a0d13c9a6632aab95b1fe9a5eb291bf85becb547730f7211eb4`

```python
from django.db import models


class MaterialOperationCapability(models.Model):
    material = models.ForeignKey(
        "catalog.Material",
        on_delete=models.CASCADE,
        related_name="operation_capabilities",
    )
    operation_type = models.ForeignKey(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="material_capabilities",
    )

    is_allowed = models.BooleanField(default=True, db_index=True)
    priority = models.PositiveIntegerField(default=100, db_index=True)
    constraints_json = models.JSONField(default=dict, blank=True)
    notes = models.TextField(blank=True, default="")
    active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "material_operation_capabilities"
        verbose_name = "Material operation capability"
        verbose_name_plural = "Material operation capabilities"
        ordering = ["material_id", "priority", "operation_type_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["material", "operation_type"],
                name="uq_material_operation_capability",
            )
        ]
        indexes = [
            models.Index(fields=["material", "active"]),
            models.Index(fields=["operation_type", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.material} -> {self.operation_type}"
```

## `apps/admin/catalog/models_catalog/model_materials.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `199fbb02603992efcd11d4259d95328c2ec1bb616ea960f19c0c158598a2875b`

```python
from django.db import models

from catalog.utils import get_i18n_value

from .model_material_categories import FormFactor
from .model_sync_metadata import SyncMetadataMixin


class Material(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    category = models.ForeignKey(
        "catalog.MaterialCategory",
        on_delete=models.PROTECT,
        related_name="materials",
        null=True,
        blank=True,
    )

    form_factor = models.CharField(
        max_length=16,
        choices=FormFactor.choices,
        default=FormFactor.SHEET,
        db_index=True,
    )

    density_gsm = models.PositiveIntegerField(null=True, blank=True)
    thickness_um = models.PositiveIntegerField(null=True, blank=True)
    width_mm = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    height_mm = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    vendor_name = models.CharField(max_length=255, blank=True, default="")
    is_printable = models.BooleanField(default=True, db_index=True)
    active = models.BooleanField(default=True, db_index=True)

    metadata_json = models.JSONField(default=dict, blank=True)

    class Meta:
        db_table = "materials"
        verbose_name = "Material"
        verbose_name_plural = "Materials"
        ordering = ["name_uk"]
        indexes = [
            models.Index(fields=["category", "active"]),
            models.Index(fields=["form_factor", "active"]),
        ]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_operation_types.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `3ebb7c0f35ed0024bdd33135c58f5e817010636c97a42719d9eeffa12f86731e`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin


class OperationGroup(models.TextChoices):
    PRINT = "print", "Print"
    FINISHING = "finishing", "Finishing"
    CUTTING = "cutting", "Cutting"
    ASSEMBLY = "assembly", "Assembly"
    SERVICE = "service", "Service"


class OperationType(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    group = models.CharField(
        max_length=32,
        choices=OperationGroup.choices,
        db_index=True,
    )
    handler_code = models.CharField(max_length=64, unique=True)

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    requires_setup = models.BooleanField(default=False)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "operation_types"
        verbose_name = "Operation type"
        verbose_name_plural = "Operation types"
        ordering = ["group", "sort_order", "name_uk"]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_pricing.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `37551314066cacb02850d69113d6bdf479a3e02af10b4843ca11328ae9495e3f`

```python
from __future__ import annotations

from decimal import Decimal

from django.db import models


class PriceUnit(models.TextChoices):
    ITEM = "item", "Item"
    SHEET = "sheet", "Sheet"
    ORDER = "order", "Order"


class MaterialPrice(models.Model):
    material = models.OneToOneField(
        "catalog.Material",
        on_delete=models.CASCADE,
        related_name="price",
    )
    price = models.DecimalField(max_digits=12, decimal_places=2)
    unit = models.CharField(
        max_length=16,
        choices=PriceUnit.choices,
        default=PriceUnit.SHEET,
        db_index=True,
    )
    waste_percent = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    active = models.BooleanField(default=True, db_index=True)
    notes = models.TextField(blank=True, default="")

    class Meta:
        db_table = "material_prices"
        verbose_name = "Material price"
        verbose_name_plural = "Material prices"
        ordering = ["material__name_uk"]

    def __str__(self) -> str:
        return f"{self.material} / {self.price} {self.unit}"


class OperationPrice(models.Model):
    operation_type = models.OneToOneField(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="price",
    )
    setup_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    unit_price = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
    )
    unit = models.CharField(
        max_length=16,
        choices=PriceUnit.choices,
        default=PriceUnit.ITEM,
        db_index=True,
    )
    active = models.BooleanField(default=True, db_index=True)
    notes = models.TextField(blank=True, default="")

    class Meta:
        db_table = "operation_prices"
        verbose_name = "Operation price"
        verbose_name_plural = "Operation prices"
        ordering = ["operation_type__group", "operation_type__sort_order", "operation_type__name_uk"]

    def __str__(self) -> str:
        return f"{self.operation_type} / {self.unit_price} {self.unit}"
```

## `apps/admin/catalog/models_catalog/model_product_template_operations.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `8aa4448df880084093dd8c61419b91d0876c92354ee9487196a28118369e6958`

```python
from django.db import models


class ProductTemplateOperation(models.Model):
    product_template = models.ForeignKey(
        "catalog.ProductTemplate",
        on_delete=models.CASCADE,
        related_name="template_operations",
    )
    operation_type = models.ForeignKey(
        "catalog.OperationType",
        on_delete=models.CASCADE,
        related_name="template_operations",
    )

    is_required = models.BooleanField(default=False, db_index=True)
    is_optional = models.BooleanField(default=True, db_index=True)
    default_enabled = models.BooleanField(default=False)
    sequence_order = models.PositiveIntegerField(default=100, db_index=True)

    constraints_json = models.JSONField(default=dict, blank=True)
    active = models.BooleanField(default=True, db_index=True)

    class Meta:
        db_table = "product_template_operations"
        verbose_name = "Product template operation"
        verbose_name_plural = "Product template operations"
        ordering = ["product_template_id", "sequence_order", "operation_type_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["product_template", "operation_type"],
                name="uq_product_template_operation",
            )
        ]
        indexes = [
            models.Index(fields=["product_template", "active"]),
            models.Index(fields=["operation_type", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.product_template} -> {self.operation_type}"
```

## `apps/admin/catalog/models_catalog/model_product_templates.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `58c2b00a837cf062caf75a30d692b9a0a2a3c2ed021b65f8520d88fc4693c0ff`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin

LAYOUT_PROFILE_CHOICES = (
    ("none", "None"),
    ("n_up", "N-up"),
    ("step_repeat", "Step & Repeat"),
    ("manual", "Manual"),
)


class ProductTemplate(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    product_type = models.ForeignKey(
        "catalog.ProductType",
        on_delete=models.PROTECT,
        related_name="templates",
    )

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    allowed_material_categories_json = models.JSONField(default=list, blank=True)
    parameter_schema_json = models.JSONField(default=dict, blank=True)
    ui_schema_json = models.JSONField(default=dict, blank=True)

    route_profile = models.CharField(max_length=64, blank=True, default="")
    pricing_profile = models.CharField(max_length=64, blank=True, default="")
        
    layout_profile = models.CharField(
        max_length=32,
        choices=LAYOUT_PROFILE_CHOICES,
        default="none",
    )
    allowed_layout_modes_json = models.JSONField(default=list, blank=True)
    requires_imposition = models.BooleanField(default=False)


    class Meta:
        db_table = "product_templates"
        verbose_name = "Product template"
        verbose_name_plural = "Product templates"
        ordering = ["sort_order", "name_uk"]
        indexes = [
            models.Index(fields=["product_type", "active"]),
        ]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")
```

## `apps/admin/catalog/models_catalog/model_product_types.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `ef76bf2a360a4f5ed846083b72983efca882076344b9e58287ae0d09ae242993`

```python
from django.db import models

from catalog.utils import get_i18n_value
from .model_sync_metadata import SyncMetadataMixin


class ProductType(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)
    name_i18n = models.JSONField(default=dict, blank=True)

    description = models.TextField(blank=True, default="")
    description_i18n = models.JSONField(default=dict, blank=True)

    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "product_types"
        verbose_name = "Product type"
        verbose_name_plural = "Product types"
        ordering = ["sort_order", "name_uk"]

    def get_name(self, locale: str = "uk") -> str:
        return get_i18n_value(self.name_i18n, locale) or self.name_uk

    def get_description(self, locale: str = "uk") -> str:
        return get_i18n_value(self.description_i18n, locale) or self.description

    def __str__(self) -> str:
        return self.get_name("uk")


ProductKind = ProductType
```

## `apps/admin/catalog/models_catalog/model_sizes.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `dc0e138fb33fd605ef223da4500d4b86815e5073ffe01c943780fb3e06b3f0fe`

```python
# apps/admin/catalog/models/model_sizes.py
from django.db import models


class Size(models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    kind = models.ForeignKey(
        "catalog.ProductType",  # FK на сутність довідника видів
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name="sizes",
    )
    width_mm = models.PositiveIntegerField()
    height_mm = models.PositiveIntegerField()
    label_uk = models.CharField(max_length=255)
    label_ru = models.CharField(max_length=255, blank=True, default="")
    label_en = models.CharField(max_length=255, blank=True, default="")
    name_uk = models.CharField(max_length=255, blank=True, default="")
    name_ru = models.CharField(max_length=255, blank=True, default="")
    name_en = models.CharField(max_length=255, blank=True, default="")
    is_vertical = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "sizes"
        verbose_name = "Size"
        verbose_name_plural = "Sizes"
        constraints = [models.UniqueConstraint(fields=("code",), name="uq_sizes_code")]

    def __str__(self):
        return f"{self.code} ({self.width_mm}×{self.height_mm} мм)"

```

## `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c51da35d56357666c095fa2fe75fb239799b350107bcd55393861b8411c75e8d`

```python
from django.db import models


class UiBrandProductTemplateVisibility(models.Model):
    brand = models.ForeignKey(
        "catalog.UiBrand",
        on_delete=models.CASCADE,
        related_name="template_visibilities",
    )
    product_template = models.ForeignKey(
        "catalog.ProductTemplate",
        on_delete=models.CASCADE,
        related_name="brand_visibilities",
    )

    is_visible = models.BooleanField(default=True, db_index=True)
    default_enabled = models.BooleanField(default=True, db_index=True)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "ui_brand_product_template_visibilities"
        verbose_name = "UI brand product template visibility"
        verbose_name_plural = "UI brand product template visibilities"
        ordering = ["brand_id", "sort_order", "product_template_id"]
        constraints = [
            models.UniqueConstraint(
                fields=["brand", "product_template"],
                name="uq_ui_brand_product_template_visibility",
            )
        ]
        indexes = [
            models.Index(fields=["brand", "active"]),
            models.Index(fields=["product_template", "active"]),
        ]

    def __str__(self) -> str:
        return f"{self.brand} -> {self.product_template}"
```

## `apps/admin/catalog/models_catalog/model_ui_brands.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `a56ce8e23d35b78b0db4d66d4b2173993430fa7576b64f2670d49f0a7dcb3d59`

```python
from django.db import models
from .model_sync_metadata import SyncMetadataMixin


class UiBrand(SyncMetadataMixin, models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name = models.CharField(max_length=255)

    region_code = models.CharField(max_length=16, blank=True, default="", db_index=True)

    default_locale = models.CharField(max_length=16, default="en")
    default_currency = models.CharField(max_length=8, default="USD")

    default_skin = models.ForeignKey(
        "catalog.UiSkin",
        on_delete=models.PROTECT,
        related_name="brands",
        null=True,
        blank=True,
    )

    settings_json = models.JSONField(default=dict, blank=True)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "ui_brands"
        verbose_name = "UI brand"
        verbose_name_plural = "UI brands"
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name
```
