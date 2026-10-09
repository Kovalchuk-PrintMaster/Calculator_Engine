# Calculator Engine L0 — P08-C Semantic Packet v0.1

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-C django_migration_lineage_and_schema_history`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **11**
- Migration modules: **10**
- Package markers: **1**
- Supporting current-model files: **22**

## Important boundary

This packet reconstructs migration lineage statically from tracked source. It does not query `django_migrations`, run `migrate`, or infer production DB state.

## Semantic review questions

1. What chronological schema generations exist from 0001 through the current migration head?
2. Which current models originated in 0001 and which were added later?
3. Which migrations are schema-only, data migrations, backfills, or compatibility transitions?
4. Does the migration lineage explain current legacy candidates such as FinishingKind, ProductKindName, MaterialAlias and Size?
5. Which historical models/fields survived into the current P08-B effective model registry and which were replaced or renamed?
6. When were current pricing models introduced and did later migrations add version/history semantics?
7. When were CalculationJob, ConfiguratorDraft, sync metadata/catalog-sync, and ImpositionJob introduced?
8. Does migration history explain the current ConfiguratorDraft status mismatch found in P03/P08-B?
9. Do any migrations create unmanaged/mirrored-table semantics, despite all current models being managed=True?
10. Are there destructive schema operations (DeleteModel/RemoveField/Rename*) that require special lineage interpretation?
11. Do RunPython/RunSQL operations encode important semantic state not visible in current model definitions?
12. Is there migration branching, merge history, dependency ambiguity, or a single linear chain?
13. Which P08-B retirement candidates are demonstrably historical residue versus still intentional current schema?
14. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after migration-lineage reconciliation?

## Static migration graph

```json
{
  "local_nodes": [
    "0001_initial",
    "0002_materialprice_operationprice",
    "0003_material_name_i18n_materialcategory_description_i18n_and_more",
    "0004_backfill_i18n_fields",
    "0005_uiskin_uibrand_uibrandproducttemplatevisibility",
    "0006_calculationjob",
    "0007_configuratordraft",
    "0008_catalogsyncrun_material_external_id_and_more",
    "0009_impositionjob_and_more",
    "0010_alter_configuratordraft_status"
  ],
  "local_edges": [
    [
      "0001_initial",
      "0002_materialprice_operationprice"
    ],
    [
      "0002_materialprice_operationprice",
      "0003_material_name_i18n_materialcategory_description_i18n_and_more"
    ],
    [
      "0003_material_name_i18n_materialcategory_description_i18n_and_more",
      "0004_backfill_i18n_fields"
    ],
    [
      "0004_backfill_i18n_fields",
      "0005_uiskin_uibrand_uibrandproducttemplatevisibility"
    ],
    [
      "0005_uiskin_uibrand_uibrandproducttemplatevisibility",
      "0006_calculationjob"
    ],
    [
      "0006_calculationjob",
      "0007_configuratordraft"
    ],
    [
      "0007_configuratordraft",
      "0008_catalogsyncrun_material_external_id_and_more"
    ],
    [
      "0008_catalogsyncrun_material_external_id_and_more",
      "0009_impositionjob_and_more"
    ],
    [
      "0009_impositionjob_and_more",
      "0010_alter_configuratordraft_status"
    ]
  ],
  "external_dependencies": [],
  "roots": [
    "0001_initial"
  ],
  "leaves": [
    "0010_alter_configuratordraft_status"
  ],
  "branch_points": [],
  "merge_points": [],
  "dangling_local_dependencies": []
}
```

## Operation totals

```json
{
  "AddConstraint": 3,
  "AddField": 31,
  "AddIndex": 7,
  "AlterField": 1,
  "CreateModel": 21,
  "RunPython": 1
}
```

## Migration summaries

### `apps/admin/catalog/migrations/0001_initial.py`

- migration_module: `true`
- dependencies: `[]`
- operation_counts: `{"AddConstraint": 3, "AddField": 1, "AddIndex": 7, "CreateModel": 11}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`FinishingKind`
- `CreateModel` name=`MaterialCategory`
- `CreateModel` name=`OperationType`
- `CreateModel` name=`ProductKindName`
- `CreateModel` name=`ProductTemplate`
- `CreateModel` name=`ProductType`
- `CreateModel` name=`Material`
- `CreateModel` name=`MaterialOperationCapability`
- `CreateModel` name=`ProductTemplateOperation`
- `AddField` model=`producttemplate` name=`product_type`
- `CreateModel` name=`Size`
- `CreateModel` name=`MaterialAlias`
- `AddIndex` model=`material`
- `AddIndex` model=`material`
- `AddIndex` model=`materialoperationcapability`
- `AddIndex` model=`materialoperationcapability`
- `AddConstraint` model=`materialoperationcapability`
- `AddIndex` model=`producttemplateoperation`
- `AddIndex` model=`producttemplateoperation`
- `AddConstraint` model=`producttemplateoperation`
- `AddIndex` model=`producttemplate`
- `AddConstraint` model=`size`

### `apps/admin/catalog/migrations/0002_materialprice_operationprice.py`

- migration_module: `true`
- dependencies: `[["catalog", "0001_initial"]]`
- operation_counts: `{"CreateModel": 2}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`MaterialPrice`
- `CreateModel` name=`OperationPrice`

### `apps/admin/catalog/migrations/0003_material_name_i18n_materialcategory_description_i18n_and_more.py`

- migration_module: `true`
- dependencies: `[["catalog", "0002_materialprice_operationprice"]]`
- operation_counts: `{"AddField": 9}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `AddField` model=`material` name=`name_i18n`
- `AddField` model=`materialcategory` name=`description_i18n`
- `AddField` model=`materialcategory` name=`name_i18n`
- `AddField` model=`operationtype` name=`description_i18n`
- `AddField` model=`operationtype` name=`name_i18n`
- `AddField` model=`producttemplate` name=`description_i18n`
- `AddField` model=`producttemplate` name=`name_i18n`
- `AddField` model=`producttype` name=`description_i18n`
- `AddField` model=`producttype` name=`name_i18n`

### `apps/admin/catalog/migrations/0004_backfill_i18n_fields.py`

- migration_module: `true`
- dependencies: `[["catalog", "0003_material_name_i18n_materialcategory_description_i18n_and_more"]]`
- operation_counts: `{"RunPython": 1}`
- RunPython: `true`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `["backfill_i18n_fields"]`

- `RunPython`

### `apps/admin/catalog/migrations/0005_uiskin_uibrand_uibrandproducttemplatevisibility.py`

- migration_module: `true`
- dependencies: `[["catalog", "0004_backfill_i18n_fields"]]`
- operation_counts: `{"CreateModel": 3}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`UiSkin`
- `CreateModel` name=`UiBrand`
- `CreateModel` name=`UiBrandProductTemplateVisibility`

### `apps/admin/catalog/migrations/0006_calculationjob.py`

- migration_module: `true`
- dependencies: `[["catalog", "0005_uiskin_uibrand_uibrandproducttemplatevisibility"]]`
- operation_counts: `{"CreateModel": 1}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`CalculationJob`

### `apps/admin/catalog/migrations/0007_configuratordraft.py`

- migration_module: `true`
- dependencies: `[["catalog", "0006_calculationjob"]]`
- operation_counts: `{"CreateModel": 1}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`ConfiguratorDraft`

### `apps/admin/catalog/migrations/0008_catalogsyncrun_material_external_id_and_more.py`

- migration_module: `true`
- dependencies: `[["catalog", "0007_configuratordraft"]]`
- operation_counts: `{"AddField": 18, "CreateModel": 2}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`CatalogSyncRun`
- `AddField` model=`material` name=`external_id`
- `AddField` model=`material` name=`source_system`
- `AddField` model=`material` name=`source_updated_at`
- `AddField` model=`materialcategory` name=`external_id`
- `AddField` model=`materialcategory` name=`source_system`
- `AddField` model=`materialcategory` name=`source_updated_at`
- `AddField` model=`operationtype` name=`external_id`
- `AddField` model=`operationtype` name=`source_system`
- `AddField` model=`operationtype` name=`source_updated_at`
- `AddField` model=`producttemplate` name=`external_id`
- `AddField` model=`producttemplate` name=`source_system`
- `AddField` model=`producttemplate` name=`source_updated_at`
- `AddField` model=`producttype` name=`external_id`
- `AddField` model=`producttype` name=`source_system`
- `AddField` model=`producttype` name=`source_updated_at`
- `AddField` model=`uibrand` name=`external_id`
- `AddField` model=`uibrand` name=`source_system`
- `AddField` model=`uibrand` name=`source_updated_at`
- `CreateModel` name=`CatalogSyncIssue`

### `apps/admin/catalog/migrations/0009_impositionjob_and_more.py`

- migration_module: `true`
- dependencies: `[["catalog", "0008_catalogsyncrun_material_external_id_and_more"]]`
- operation_counts: `{"AddField": 3, "CreateModel": 1}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `CreateModel` name=`ImpositionJob`
- `AddField` model=`producttemplate` name=`allowed_layout_modes_json`
- `AddField` model=`producttemplate` name=`layout_profile`
- `AddField` model=`producttemplate` name=`requires_imposition`

### `apps/admin/catalog/migrations/0010_alter_configuratordraft_status.py`

- migration_module: `true`
- dependencies: `[["catalog", "0009_impositionjob_and_more"]]`
- operation_counts: `{"AlterField": 1}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`

- `AlterField` model=`configuratordraft` name=`status`

### `apps/admin/catalog/migrations/__init__.py`

- migration_module: `false`
- dependencies: `[]`
- operation_counts: `{}`
- RunPython: `false`
- RunSQL: `false`
- destructive_or_rename: `false`
- defined_functions: `[]`


# Primary migration sources

## `apps/admin/catalog/migrations/0001_initial.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

## `apps/admin/catalog/migrations/__init__.py`

- packet_role: `PRIMARY`
- sha256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

```python

```

# Supporting current model sources

These are the accepted P08-B current model contracts used only to reconcile historical migrations against present state.

## `apps/admin/catalog/models.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
- sha256: `51b8d39220df40787dfb4420d1c70de9cd123605f260e6602a4c7c9406555ef1`

```python
from .model_configurator_draft import ConfiguratorDraft
from .model_catalog_sync import CatalogSyncIssue, CatalogSyncRun
from .model_sync_metadata import SyncSourceSystem
from .model_imposition_job import ImpositionJob
```

## `apps/admin/catalog/models_catalog/model_calculation_jobs.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

## `apps/admin/catalog/models_catalog/model_imposition_job.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
- sha256: `467f4535d1245638218c65cc56436b8d0ece3ddad588cd1d2d8280a3ba3634cb`

```python
from __future__ import annotations

import uuid

from django.db import models


class ImpositionJob(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        COMPLETED = "completed", "Completed"
        FAILED = "failed", "Failed"
        MANUAL_REQUIRED = "manual_required", "Manual Required"

    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False, db_index=True)

    status = models.CharField(
        max_length=32,
        choices=Status.choices,
        default=Status.PENDING,
        db_index=True,
    )

    engine_code = models.CharField(max_length=64, blank=True, default="mock")
    layout_mode = models.CharField(max_length=32, blank=True, default="none")

    product_template_code = models.CharField(max_length=128, blank=True, default="")
    material_code = models.CharField(max_length=128, blank=True, default="")
    quantity = models.PositiveIntegerField(default=0)

    request_json = models.JSONField(default=dict, blank=True)
    result_json = models.JSONField(default=dict, blank=True)

    input_file_path = models.TextField(blank=True, default="")
    output_file_path = models.TextField(blank=True, default="")
    message = models.TextField(blank=True, default="")

    created_at = models.DateTimeField(auto_now_add=True)
    finished_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "imposition_jobs"
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return f"{self.public_id} ({self.status})"
```

## `apps/admin/catalog/models_catalog/model_material_aliases.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

## `apps/admin/catalog/models_catalog/model_product_kind_name.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
- sha256: `5484f867aec23fa2762b437e39e5747338d275417883eeb6324862ef21d172b7`

```python
from django.db import models


class ProductKindName(models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name_uk = models.CharField(max_length=255)

    class Meta:
        db_table = "product_kind_names"
        verbose_name = "Product kind name"
        verbose_name_plural = "Product kind names"

    def __str__(self):
        return self.name_uk

```

## `apps/admin/catalog/models_catalog/model_product_template_operations.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

## `apps/admin/catalog/models_catalog/model_sync_metadata.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
- sha256: `06a2b3f4020d3143316a1264b5fcd4da28e4228b96fd3fc165d845ca45e7a87e`

```python
from __future__ import annotations

from django.db import models


class SyncSourceSystem(models.TextChoices):
    LOCAL = "local", "Local"
    LIBRARY = "library", "Library"


class SyncMetadataMixin(models.Model):
    external_id = models.CharField(max_length=128, blank=True, default="", db_index=True)
    source_system = models.CharField(
        max_length=16,
        choices=SyncSourceSystem.choices,
        default=SyncSourceSystem.LOCAL,
        db_index=True,
    )
    source_updated_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        abstract = True
```

## `apps/admin/catalog/models_catalog/model_ui_brand_product_template_visibility.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

- packet_role: `SUPPORTING_CURRENT_MODEL`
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

## `apps/admin/catalog/models_catalog/model_ui_skins.py`

- packet_role: `SUPPORTING_CURRENT_MODEL`
- sha256: `9c4cbc6dc4d30caf57381559fa907b70417950a76d7c5647c8ce74ec4e09ebb5`

```python
from django.db import models


class UiSkin(models.Model):
    code = models.CharField(max_length=64, unique=True, db_index=True)
    name = models.CharField(max_length=255)
    theme_json = models.JSONField(default=dict, blank=True)
    active = models.BooleanField(default=True, db_index=True)
    sort_order = models.PositiveIntegerField(default=100, db_index=True)

    class Meta:
        db_table = "ui_skins"
        verbose_name = "UI skin"
        verbose_name_plural = "UI skins"
        ordering = ["sort_order", "name"]

    def __str__(self) -> str:
        return self.name
```
