# Calculator Engine L0 — P08-B Semantic Packet v0.1

## Packet identity

- Parent: `P08 django_admin_persistence_and_database_substrate`
- Packet: `P08-B django_catalog_models_and_current_persistence_contracts`
- Branch: `main`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Canonical mutation performed: `false`
- Primary files: **22**
- Source model classes: **22**
- Effective catalog models: **21**
- Supporting dependencies: **35**

## Semantic rule

A locally persisted row is not automatically canonical domain truth. This review must distinguish Calculator-owned persistence, local projections/cache, audit/execution snapshots and external-reference snapshots.

## Semantic review questions

1. Which Django models are Calculator-owned durable truth, which are local projections/cache, and which are audit/execution snapshots?
2. Which model fields hold external/canonical references rather than Calculator-owned identity?
3. Do any catalog models claim canonical Library ownership instead of local projection semantics?
4. Does CalculationJob persistence match the durable snapshot semantics established in P02/P06?
5. Does ConfiguratorDraft persistence match the lifecycle semantics established in P03?
6. Does ImpositionJob persistence match the Calculator-local execution-evidence semantics established in P05?
7. Do CatalogSyncRun/CatalogSyncIssue represent sync audit evidence rather than Library truth?
8. Which pricing models are Calculator-owned policy data and what uniqueness/effective-period constraints exist?
9. Are material/product/operation/UI projection models versioned sufficiently to reconstruct exact source provenance?
10. Which external refs are strings, FKs, or snapshots, and where can referential drift occur?
11. Are model status choices aligned with runtime transitions from earlier packets?
12. Are there duplicated model generations, compatibility aliases, unmanaged/mirrored tables, or legacy persistence forms?
13. Which constraints/indexes enforce invariants and which invariants live only in service code?
14. Do any models create authority leakage into CRM, Accounting, Warehouse, Prepress, Operational Registry, Integration Gateway or Library?
15. What should be REUSE / EXTEND / ADAPT / REPLACE / NEW after semantic reconciliation?

## Effective Django model metadata

```json
{
  "model_count": 21,
  "models": [
    {
      "model": "CalculationJob",
      "module": "catalog.models_catalog.model_calculation_jobs",
      "db_table": "calculation_jobs",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [
        {
          "class": "Index",
          "name": "calculation_source_1409b8_idx",
          "fields": [
            "source",
            "status",
            "created_at"
          ]
        },
        {
          "class": "Index",
          "name": "calculation_externa_21e649_idx",
          "fields": [
            "external_order_id",
            "created_at"
          ]
        },
        {
          "class": "Index",
          "name": "calculation_brand_c_fe5117_idx",
          "fields": [
            "brand_code",
            "created_at"
          ]
        }
      ],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "public_id",
          "class": "UUIDField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": false,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "status",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "brand_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "customer_ref",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "external_order_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "external_customer_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "idempotency_key",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "product_template_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "material_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "quantity",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "selected_operation_codes_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "locale",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "currency",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "request_payload_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "normalized_request_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "human_report_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_report_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "subtotal",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "total",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "error_message",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "created_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": true,
          "relation": false
        },
        {
          "name": "finished_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "CatalogSyncIssue",
      "module": "catalog.models_catalog.model_catalog_sync",
      "db_table": "catalog_sync_issues",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "run",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.CatalogSyncRun"
        },
        {
          "name": "entity_type",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "message",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "payload_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "created_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "CatalogSyncRun",
      "module": "catalog.models_catalog.model_catalog_sync",
      "db_table": "catalog_sync_runs",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "issues",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.CatalogSyncIssue"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "public_id",
          "class": "UUIDField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": false,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sync_mode",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "status",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "created_count",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "updated_count",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "skipped_count",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "error_count",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "started_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        },
        {
          "name": "finished_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "meta_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "ConfiguratorDraft",
      "module": "catalog.models_catalog.model_configurator_draft",
      "db_table": "configurator_drafts",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "public_id",
          "class": "UUIDField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": false,
          "db_index": true,
          "relation": false
        },
        {
          "name": "status",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "brand_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "product_template_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "material_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "quantity",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "selected_operation_codes_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "locale",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "currency",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "client_meta_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "state_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "created_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        },
        {
          "name": "updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "FinishingKind",
      "module": "catalog.models_catalog.model_finishing_kind",
      "db_table": "finishing_kind",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "ImpositionJob",
      "module": "catalog.models_catalog.model_imposition_job",
      "db_table": "imposition_jobs",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "public_id",
          "class": "UUIDField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": false,
          "db_index": true,
          "relation": false
        },
        {
          "name": "status",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "engine_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "layout_mode",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "product_template_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "material_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "quantity",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "request_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "result_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "input_file_path",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "output_file_path",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "message",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "created_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        },
        {
          "name": "finished_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "Material",
      "module": "catalog.models_catalog.model_materials",
      "db_table": "materials",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [
        {
          "class": "Index",
          "name": "materials_categor_b1430c_idx",
          "fields": [
            "category",
            "active"
          ]
        },
        {
          "class": "Index",
          "name": "materials_form_fa_5fe84b_idx",
          "fields": [
            "form_factor",
            "active"
          ]
        }
      ],
      "fields": [
        {
          "name": "aliases",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.MaterialAlias"
        },
        {
          "name": "operation_capabilities",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.MaterialOperationCapability"
        },
        {
          "name": "price",
          "class": "OneToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.MaterialPrice"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "category",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.MaterialCategory"
        },
        {
          "name": "form_factor",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "density_gsm",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "thickness_um",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "width_mm",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "height_mm",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "vendor_name",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "is_printable",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "metadata_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "MaterialAlias",
      "module": "catalog.models_catalog.model_material_aliases",
      "db_table": "material_aliases",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [
        [
          "material",
          "alias"
        ]
      ],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "material",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.Material"
        },
        {
          "name": "alias",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "MaterialCategory",
      "module": "catalog.models_catalog.model_material_categories",
      "db_table": "material_categories",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "materials",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.Material"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "form_factor",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "MaterialOperationCapability",
      "module": "catalog.models_catalog.model_material_operation_capabilities",
      "db_table": "material_operation_capabilities",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [
        {
          "class": "UniqueConstraint",
          "name": "uq_material_operation_capability",
          "fields": [
            "material",
            "operation_type"
          ],
          "condition": null
        }
      ],
      "indexes": [
        {
          "class": "Index",
          "name": "material_op_materia_98926c_idx",
          "fields": [
            "material",
            "active"
          ]
        },
        {
          "class": "Index",
          "name": "material_op_operati_db50c0_idx",
          "fields": [
            "operation_type",
            "active"
          ]
        }
      ],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "material",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.Material"
        },
        {
          "name": "operation_type",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.OperationType"
        },
        {
          "name": "is_allowed",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "priority",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "constraints_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "notes",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "MaterialPrice",
      "module": "catalog.models_catalog.model_pricing",
      "db_table": "material_prices",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "material",
          "class": "OneToOneField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.Material"
        },
        {
          "name": "price",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "unit",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "waste_percent",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "notes",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "OperationPrice",
      "module": "catalog.models_catalog.model_pricing",
      "db_table": "operation_prices",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "operation_type",
          "class": "OneToOneField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.OperationType"
        },
        {
          "name": "setup_price",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "unit_price",
          "class": "DecimalField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "unit",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "notes",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "OperationType",
      "module": "catalog.models_catalog.model_operation_types",
      "db_table": "operation_types",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "material_capabilities",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.MaterialOperationCapability"
        },
        {
          "name": "price",
          "class": "OneToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.OperationPrice"
        },
        {
          "name": "template_operations",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.ProductTemplateOperation"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "group",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "handler_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "requires_setup",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "ProductKindName",
      "module": "catalog.models_catalog.model_product_kind_name",
      "db_table": "product_kind_names",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "ProductTemplate",
      "module": "catalog.models_catalog.model_product_templates",
      "db_table": "product_templates",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [
        {
          "class": "Index",
          "name": "product_tem_product_fe1ff5_idx",
          "fields": [
            "product_type",
            "active"
          ]
        }
      ],
      "fields": [
        {
          "name": "template_operations",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.ProductTemplateOperation"
        },
        {
          "name": "brand_visibilities",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.UiBrandProductTemplateVisibility"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "product_type",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.ProductType"
        },
        {
          "name": "description",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "allowed_material_categories_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "parameter_schema_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "ui_schema_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "route_profile",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "pricing_profile",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "layout_profile",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "allowed_layout_modes_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "requires_imposition",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "ProductTemplateOperation",
      "module": "catalog.models_catalog.model_product_template_operations",
      "db_table": "product_template_operations",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [
        {
          "class": "UniqueConstraint",
          "name": "uq_product_template_operation",
          "fields": [
            "product_template",
            "operation_type"
          ],
          "condition": null
        }
      ],
      "indexes": [
        {
          "class": "Index",
          "name": "product_tem_product_f4b456_idx",
          "fields": [
            "product_template",
            "active"
          ]
        },
        {
          "class": "Index",
          "name": "product_tem_operati_97354b_idx",
          "fields": [
            "operation_type",
            "active"
          ]
        }
      ],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "product_template",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.ProductTemplate"
        },
        {
          "name": "operation_type",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.OperationType"
        },
        {
          "name": "is_required",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "is_optional",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "default_enabled",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "sequence_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "constraints_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "ProductType",
      "module": "catalog.models_catalog.model_product_types",
      "db_table": "product_types",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "templates",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.ProductTemplate"
        },
        {
          "name": "sizes",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.Size"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description",
          "class": "TextField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "description_i18n",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "Size",
      "module": "catalog.models_catalog.model_sizes",
      "db_table": "sizes",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [
        {
          "class": "UniqueConstraint",
          "name": "uq_sizes_code",
          "fields": [
            "code"
          ],
          "condition": null
        }
      ],
      "indexes": [],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "kind",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.ProductType"
        },
        {
          "name": "width_mm",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "height_mm",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "label_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "label_ru",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "label_en",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_uk",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_ru",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "name_en",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "is_vertical",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "created_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        },
        {
          "name": "updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": false,
          "db_index": false,
          "relation": false
        }
      ]
    },
    {
      "model": "UiBrand",
      "module": "catalog.models_catalog.model_ui_brands",
      "db_table": "ui_brands",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "template_visibilities",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.UiBrandProductTemplateVisibility"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "external_id",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_system",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "source_updated_at",
          "class": "DateTimeField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "region_code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "default_locale",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "default_currency",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "default_skin",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": true,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.UiSkin"
        },
        {
          "name": "settings_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "UiBrandProductTemplateVisibility",
      "module": "catalog.models_catalog.model_ui_brand_product_template_visibility",
      "db_table": "ui_brand_product_template_visibilities",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [
        {
          "class": "UniqueConstraint",
          "name": "uq_ui_brand_product_template_visibility",
          "fields": [
            "brand",
            "product_template"
          ],
          "condition": null
        }
      ],
      "indexes": [
        {
          "class": "Index",
          "name": "ui_brand_pr_brand_i_6b1cee_idx",
          "fields": [
            "brand",
            "active"
          ]
        },
        {
          "class": "Index",
          "name": "ui_brand_pr_product_5fd2fc_idx",
          "fields": [
            "product_template",
            "active"
          ]
        }
      ],
      "fields": [
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "brand",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.UiBrand"
        },
        {
          "name": "product_template",
          "class": "ForeignKey",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": true,
          "remote_model": "catalog.ProductTemplate"
        },
        {
          "name": "is_visible",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "default_enabled",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    },
    {
      "model": "UiSkin",
      "module": "catalog.models_catalog.model_ui_skins",
      "db_table": "ui_skins",
      "managed": true,
      "proxy": false,
      "abstract": false,
      "unique_together": [],
      "constraints": [],
      "indexes": [],
      "fields": [
        {
          "name": "brands",
          "class": "ManyToOneRel",
          "concrete": false,
          "primary_key": false,
          "unique": false,
          "null": true,
          "blank": null,
          "editable": false,
          "db_index": null,
          "relation": true,
          "remote_model": "catalog.UiBrand"
        },
        {
          "name": "id",
          "class": "BigAutoField",
          "concrete": true,
          "primary_key": true,
          "unique": true,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "code",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": true,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "name",
          "class": "CharField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "theme_json",
          "class": "JSONField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": true,
          "editable": true,
          "db_index": false,
          "relation": false
        },
        {
          "name": "active",
          "class": "BooleanField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        },
        {
          "name": "sort_order",
          "class": "PositiveIntegerField",
          "concrete": true,
          "primary_key": false,
          "unique": false,
          "null": false,
          "blank": false,
          "editable": true,
          "db_index": true,
          "relation": false
        }
      ]
    }
  ]
}
```

## Supporting-symbol discovery

### `CalculationJob`

- `apps/admin/catalog/admin/admin_calculation_jobs.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_reports_api.py`

### `CatalogSyncIssue`

- `apps/admin/catalog/services/catalog_sync.py`
- `support/tests/unit/test_catalog_sync.py`
- `support/tests/unit/test_catalog_sync_alerts.py`

### `CatalogSyncRun`

- `apps/admin/catalog/services/catalog_sync.py`
- `apps/api/backend/calculator_engine/app/routers/catalog_sync.py`
- `support/tests/unit/test_catalog_sync_alerts.py`

### `ConfiguratorDraft`

- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/configurator_drafts.py`
- `apps/api/backend/calculator_engine/app/services/configurator_submit.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`

### `FinishingKind`

- no bounded supporting hit

### `ImpositionJob`

- `apps/admin/catalog/services/imposition_service.py`
- `support/tests/unit/test_imposition_service.py`

### `Material`

- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/routers/reports.py`
- `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_catalog_sync.py`
- `support/tests/unit/test_material_consumption.py`

### `MaterialAlias`

- no bounded supporting hit

### `MaterialCategory`

- `apps/admin/catalog/admin/admin_material_categories.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `support/tests/unit/test_catalog_sync.py`

### `MaterialOperationCapability`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_materials.py`
- `apps/admin/catalog/services/availability.py`

### `MaterialPrice`

- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/services/pricing.py`

### `OperationPrice`

- `apps/admin/catalog/admin/admin_pricing.py`
- `apps/admin/catalog/services/pricing.py`

### `OperationType`

- `apps/admin/catalog/admin/admin_operation_types.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `support/tests/unit/test_catalog_sync.py`

### `ProductKindName`

- no bounded supporting hit

### `ProductTemplate`

- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/services/availability.py`
- `apps/admin/catalog/services/calculation_processor.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/admin/catalog/services/imposition_service.py`
- `apps/admin/catalog/services/pricing.py`
- `apps/admin/catalog/services/projection.py`
- `apps/admin/catalog/services/route_builder.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/configuration_preview.py`
- `apps/api/backend/calculator_engine/app/routers/quote_preview.py`
- `apps/api/backend/calculator_engine/app/services/configurator_context.py`
- `apps/api/backend/calculator_engine/app/services/material_consumption_projection.py`
- `support/tests/unit/test_catalog_sync.py`
- `support/tests/unit/test_imposition_service.py`
- `support/tests/unit/test_material_consumption.py`

### `ProductTemplateOperation`

- `apps/admin/catalog/admin/admin_capabilities.py`
- `apps/admin/catalog/admin/admin_product_templates.py`
- `apps/admin/catalog/services/availability.py`

### `ProductType`

- `apps/admin/catalog/admin/admin_product_types.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `support/tests/unit/test_catalog_sync.py`

### `Size`

- `apps/admin/catalog/admin/admin_sizes.py`

### `SyncMetadataMixin`

- no bounded supporting hit

### `UiBrand`

- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/services/brand_projection.py`
- `apps/admin/catalog/services/brand_runtime.py`
- `apps/admin/catalog/services/catalog_sync.py`
- `apps/api/backend/calculator_engine/app/api_errors.py`
- `apps/api/backend/calculator_engine/app/routers/brands.py`
- `support/tests/unit/test_catalog_sync.py`

### `UiBrandProductTemplateVisibility`

- `apps/admin/catalog/admin/admin_ui.py`

### `UiSkin`

- `apps/admin/catalog/admin/admin_ui.py`
- `apps/admin/catalog/services/catalog_sync.py`

## Source classes not present in effective catalog registry

- `SyncMetadataMixin`

## Primary P08-B files

## `apps/admin/catalog/models.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
- sha256: `51b8d39220df40787dfb4420d1c70de9cd123605f260e6602a4c7c9406555ef1`

```python
from .model_configurator_draft import ConfiguratorDraft
from .model_catalog_sync import CatalogSyncIssue, CatalogSyncRun
from .model_sync_metadata import SyncSourceSystem
from .model_imposition_job import ImpositionJob
```

## `apps/admin/catalog/models_catalog/model_calculation_jobs.py`

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

- packet_role: `PRIMARY`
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

# Supporting dependencies

Included only because they directly reference one or more current P08-B model classes. They remain primary evidence for their own semantic packets where applicable.

## `apps/admin/catalog/admin/admin_calculation_jobs.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/admin/catalog/services/availability.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c156306fe511dacde1bfb9e9c44ea4ab062a688bc218ee1e128a4f19d5d2b1b6`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import (
    Material,
    MaterialOperationCapability,
    OperationType,
    ProductTemplate,
    ProductTemplateOperation,
)


@dataclass(frozen=True, slots=True)
class AvailableOperation:
    operation_type: OperationType
    is_required: bool
    is_optional: bool
    default_enabled: bool
    sequence_order: int
    material_priority: int
    material_constraints: dict
    template_constraints: dict


def is_material_allowed_for_template(
    product_template: ProductTemplate,
    material: Material,
) -> bool:
    """Check whether material category is allowed by template."""

    allowed_categories = product_template.allowed_material_categories_json or []
    if not allowed_categories:
        return True

    if material.category_id is None:
        return False

    return material.category.code in allowed_categories


def get_available_operations(
    product_template: ProductTemplate,
    material: Material,
) -> list[AvailableOperation]:
    """Return operations allowed both by template and by material."""

    if not product_template.active or not material.active:
        return []

    if not is_material_allowed_for_template(product_template, material):
        return []

    material_capabilities = (
        MaterialOperationCapability.objects.select_related("operation_type")
        .filter(
            material=material,
            active=True,
            is_allowed=True,
            operation_type__active=True,
        )
        .order_by("priority", "operation_type__sort_order", "operation_type__name_uk")
    )

    template_operations = (
        ProductTemplateOperation.objects.select_related("operation_type")
        .filter(
            product_template=product_template,
            active=True,
            operation_type__active=True,
        )
        .order_by("sequence_order", "operation_type__sort_order", "operation_type__name_uk")
    )

    material_by_operation_id = {
        cap.operation_type_id: cap
        for cap in material_capabilities
    }

    result: list[AvailableOperation] = []
    for template_op in template_operations:
        material_cap = material_by_operation_id.get(template_op.operation_type_id)
        if material_cap is None:
            continue

        result.append(
            AvailableOperation(
                operation_type=template_op.operation_type,
                is_required=template_op.is_required,
                is_optional=template_op.is_optional,
                default_enabled=template_op.default_enabled,
                sequence_order=template_op.sequence_order,
                material_priority=material_cap.priority,
                material_constraints=material_cap.constraints_json or {},
                template_constraints=template_op.constraints_json or {},
            )
        )

    return result
```

## `apps/admin/catalog/services/brand_projection.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `2109729abba7efbae7cf9942a13ef5e3082dfeb7ee4d225b466264923829977c`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import UiBrand


@dataclass(frozen=True, slots=True)
class BrandTemplateOption:
    code: str
    name: str
    product_type_code: str
    product_type_name: str
    default_enabled: bool
    sort_order: int


@dataclass(frozen=True, slots=True)
class BrandCatalogProjection:
    brand_code: str
    brand_name: str
    region_code: str
    default_locale: str
    default_currency: str
    default_skin_code: str | None
    templates: list[BrandTemplateOption]


def build_brand_catalog_projection(
    brand: UiBrand,
    *,
    locale: str,
) -> BrandCatalogProjection:
    visibilities = (
        brand.template_visibilities.select_related(
            "product_template",
            "product_template__product_type",
        )
        .filter(
            active=True,
            is_visible=True,
            product_template__active=True,
            product_template__product_type__active=True,
        )
        .order_by("sort_order", "product_template__sort_order", "product_template__name_uk")
    )

    templates: list[BrandTemplateOption] = []
    for item in visibilities:
        template = item.product_template
        product_type = template.product_type

        templates.append(
            BrandTemplateOption(
                code=template.code,
                name=template.get_name(locale),
                product_type_code=product_type.code,
                product_type_name=product_type.get_name(locale),
                default_enabled=item.default_enabled,
                sort_order=item.sort_order,
            )
        )

    return BrandCatalogProjection(
        brand_code=brand.code,
        brand_name=brand.name,
        region_code=brand.region_code,
        default_locale=brand.default_locale,
        default_currency=brand.default_currency,
        default_skin_code=brand.default_skin.code if brand.default_skin else None,
        templates=templates,
    )
```

## `apps/admin/catalog/services/brand_runtime.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `0b3581aa9171ece3fb754b7a5c78205a2caa634c2c30d1c7486ab4490bb2993e`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import UiBrand


@dataclass(frozen=True, slots=True)
class BrandRuntimeDefaults:
    brand_code: str
    locale: str
    currency: str
    source_locale: str
    source_currency: str


def resolve_brand_runtime_defaults(
    *,
    brand_code: str,
    explicit_locale: str | None,
    explicit_currency: str | None,
    fallback_locale: str,
    fallback_currency: str,
) -> BrandRuntimeDefaults:
    """Resolve effective locale/currency for intake flow.

    Priority:
        locale: explicit -> brand default -> fallback
        currency: explicit -> brand default -> fallback
    """
    brand = UiBrand.objects.filter(code=brand_code, active=True).first()
    if brand is None:
        raise ValueError(f"UiBrand not found: {brand_code}")

    if explicit_locale:
        locale = explicit_locale
        source_locale = "explicit"
    elif brand.default_locale:
        locale = brand.default_locale
        source_locale = "brand-default"
    else:
        locale = fallback_locale
        source_locale = "request-context"

    if explicit_currency:
        currency = explicit_currency.upper()
        source_currency = "explicit"
    elif brand.default_currency:
        currency = brand.default_currency
        source_currency = "brand-default"
    else:
        currency = fallback_currency
        source_currency = "request-context"

    return BrandRuntimeDefaults(
        brand_code=brand.code,
        locale=locale,
        currency=currency,
        source_locale=source_locale,
        source_currency=source_currency,
    )
```

## `apps/admin/catalog/services/calculation_processor.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `23937824dbb687db2c75db2b8eac6356eeaf7a9eb42a846b6310fb03f0cce08a`

```python
from __future__ import annotations

from decimal import Decimal

from django.db import transaction
from django.utils import timezone

from catalog.models import CalculationJob, Material, ProductTemplate
from catalog.services.calculation_contracts import CalculationRequest, CalculationResult
from catalog.services.pricing import PricingDataError, build_price_quote
from catalog.services.report_projection import (
    build_external_quote_response,
    build_human_quote_report,
)
from catalog.services.route_builder import RouteValidationError


class CalculationProcessingError(ValueError):
    """Raised when calculation request cannot be processed."""


class CalculationIdempotencyConflictError(CalculationProcessingError):
    """Raised when idempotency key is reused with different payload."""


VALID_CALCULATION_SOURCES = {"manual", "external"}


def build_calculation_result_from_job(job: CalculationJob) -> CalculationResult:
    human_report = job.human_report_json or {}
    external_report = job.external_report_json or {}

    return CalculationResult(
        calculation_id=str(job.public_id),
        source=job.source,
        template_code=job.product_template_code,
        material_code=job.material_code,
        quantity=job.quantity,
        selected_operation_codes=tuple(job.selected_operation_codes_json or []),
        locale=job.locale,
        currency=job.currency,
        route=human_report.get("route", []),
        lines=human_report.get("lines", []),
        subtotal=job.subtotal or Decimal("0.00"),
        total=job.total or Decimal("0.00"),
        human_report_json=human_report,
        external_report_json=external_report,
    )


def create_calculation_job(request: CalculationRequest) -> CalculationJob:
    return CalculationJob.objects.create(
        source=request.source,
        status="pending",
        brand_code=request.brand_code,
        customer_ref=request.customer_ref,
        external_order_id=request.external_order_id or "",
        external_customer_id=request.external_customer_id or "",
        idempotency_key=request.idempotency_key,
        product_template_code=request.product_template_code,
        material_code=request.material_code,
        quantity=request.quantity,
        selected_operation_codes_json=list(request.selected_operation_codes),
        locale=request.locale,
        currency=request.currency,
        request_payload_json=request.input_payload_json,
        normalized_request_json=request.to_normalized_payload(),
    )


def finalize_calculation_job(
    job: CalculationJob,
    result: CalculationResult,
) -> CalculationJob:
    job.status = "completed"
    job.subtotal = result.subtotal
    job.total = result.total
    job.human_report_json = result.human_report_json
    job.external_report_json = result.external_report_json
    job.finished_at = timezone.now()
    job.save(
        update_fields=[
            "status",
            "subtotal",
            "total",
            "human_report_json",
            "external_report_json",
            "finished_at",
        ]
    )
    return job


def fail_calculation_job(
    job: CalculationJob,
    exc: Exception,
) -> CalculationJob:
    job.status = "failed"
    job.error_message = str(exc)
    job.finished_at = timezone.now()
    job.save(update_fields=["status", "error_message", "finished_at"])
    return job


def run_calculation_request(
    request: CalculationRequest,
    *,
    calculation_id: str | None = None,
) -> CalculationResult:
    if request.source not in VALID_CALCULATION_SOURCES:
        raise CalculationProcessingError(
            f"Unsupported calculation source: {request.source}"
        )

    if request.quantity <= 0:
        raise CalculationProcessingError("Quantity must be greater than zero.")

    try:
        template = ProductTemplate.objects.get(
            code=request.product_template_code,
            active=True,
        )
    except ProductTemplate.DoesNotExist as exc:
        raise CalculationProcessingError(
            f"ProductTemplate not found: {request.product_template_code}"
        ) from exc

    try:
        material = Material.objects.get(
            code=request.material_code,
            active=True,
        )
    except Material.DoesNotExist as exc:
        raise CalculationProcessingError(
            f"Material not found: {request.material_code}"
        ) from exc

    try:
        quote = build_price_quote(
            product_template=template,
            material=material,
            quantity=request.quantity,
            selected_operation_codes=list(request.selected_operation_codes),
            strict=True,
            locale=request.locale,
        )
    except (PricingDataError, RouteValidationError) as exc:
        raise CalculationProcessingError(str(exc)) from exc

    human_report_json = build_human_quote_report(
        request=request,
        quote=quote,
        calculation_id=calculation_id,
    )
    external_report_json = build_external_quote_response(
        request=request,
        quote=quote,
        calculation_id=calculation_id,
    )

    return CalculationResult(
        calculation_id=calculation_id,
        source=request.source,
        template_code=request.product_template_code,
        material_code=request.material_code,
        quantity=request.quantity,
        selected_operation_codes=request.selected_operation_codes,
        locale=request.locale,
        currency=request.currency,
        route=quote.route,
        lines=quote.lines,
        subtotal=quote.subtotal,
        total=quote.total,
        human_report_json=human_report_json,
        external_report_json=external_report_json,
    )


def get_reused_calculation_job(
    request: CalculationRequest,
) -> tuple[CalculationJob, CalculationResult] | None:
    if not request.idempotency_key:
        return None

    job = CalculationJob.objects.filter(
        idempotency_key=request.idempotency_key
    ).first()

    if job is None:
        return None

    expected_payload = request.to_normalized_payload()
    actual_payload = job.normalized_request_json or {}

    if actual_payload != expected_payload:
        raise CalculationIdempotencyConflictError(
            "Idempotency key already exists for different request payload."
        )

    if job.status == "completed":
        return job, build_calculation_result_from_job(job)

    if job.status == "failed":
        raise CalculationProcessingError(
            "Idempotency key belongs to failed calculation job."
        )

    raise CalculationProcessingError(
        "Idempotency key belongs to unfinished calculation job."
    )


@transaction.atomic
def process_calculation_request(
    request: CalculationRequest,
) -> tuple[CalculationJob, CalculationResult, bool]:
    reused = get_reused_calculation_job(request)
    if reused is not None:
        job, result = reused
        return job, result, True

    job = create_calculation_job(request)

    try:
        result = run_calculation_request(
            request=request,
            calculation_id=str(job.public_id),
        )
    except Exception as exc:
        fail_calculation_job(job, exc)
        raise

    finalize_calculation_job(job, result)
    return job, result, False
```

## `apps/admin/catalog/services/catalog_sync.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `f56d252f28ce2dea90c48289402d10500adf016e92632353e9752fd4bc3988a4`

```python
from __future__ import annotations

from dataclasses import dataclass
from pdb import run
from django.utils import timezone
from datetime import datetime

from catalog.models import (
    CatalogSyncIssue,
    CatalogSyncRun,
    Material,
    MaterialCategory,
    OperationType,
    ProductTemplate,
    ProductType,
    UiBrand,
    UiSkin,
)
from catalog.models_catalog.model_sync_metadata import SyncSourceSystem


@dataclass(frozen=True, slots=True)
class CatalogSyncStats:
    created: int = 0
    updated: int = 0
    skipped: int = 0
    errors: int = 0


def _merge_name_uk(name_i18n: dict, fallback: str) -> str:
    return name_i18n.get("uk") or name_i18n.get("en") or fallback


def sync_material_categories(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_material_categories(since=since):
        try:
            obj = MaterialCategory.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "form_factor": item.form_factor,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                MaterialCategory.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="material_category",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_operation_types(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_operation_types():
        try:
            obj = OperationType.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "group": item.group,
                "handler_code": item.handler_code,
                "requires_setup": item.requires_setup,
                "active": item.active,
                "sort_order": item.sort_order,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                OperationType.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="operation_type",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_materials(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_materials(since=since):
        try:
            category = MaterialCategory.objects.get(code=item.category_code)

            obj = Material.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "category": category,
                "form_factor": item.form_factor,
                "density_gsm": item.density_gsm,
                "is_printable": item.is_printable,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                Material.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="material",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code, "category_code": item.category_code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def run_catalog_sync(
    *,
    client,
    sync_mode: str = "full",
    since: datetime | None = None,
    ) -> CatalogSyncRun:

    run = CatalogSyncRun.objects.create(
        source_system="library",
        sync_mode=sync_mode,
        status=CatalogSyncRun.Status.STARTED,
        meta_json={
            "since": since.isoformat() if since else None,
        },
    )

    total_created = total_updated = total_skipped = total_errors = 0

    for func in (
        sync_material_categories,
        sync_operation_types,
        sync_materials,
        sync_ui_brands,
        sync_product_types,
        sync_product_templates,
        ):
        stats = func(run=run, client=client, since=since)
        
    
        
        stats = func(run=run, client=client, since=since)
        total_created += stats.created
        total_updated += stats.updated
        total_skipped += stats.skipped
        total_errors += stats.errors

    

    run.created_count = total_created
    run.updated_count = total_updated
    run.skipped_count = total_skipped
    run.error_count = total_errors
    run.finished_at = timezone.now()
    run.status = (
        CatalogSyncRun.Status.PARTIAL if total_errors else CatalogSyncRun.Status.SUCCESS
    )
    run.save(
    update_fields=[
        "created_count",
        "updated_count",
        "skipped_count",
        "error_count",
        "finished_at",
        "status",
        ]
    )

    
    return run

def sync_ui_brands(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_ui_brands(since=since):
        try:
            default_skin = UiSkin.objects.get(code=item.default_skin_code)

            obj = UiBrand.objects.filter(code=item.code).first()
            defaults = {
                "name": item.name,
                "region_code": item.region_code,
                "default_locale": item.default_locale,
                "default_currency": item.default_currency,
                "default_skin": default_skin,
                "active": item.active,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                UiBrand.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="ui_brand",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_product_types(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_product_types():
        try:
            obj = ProductType.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "active": item.active,
                "sort_order": item.sort_order,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                ProductType.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="product_type",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={"code": item.code},
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)


def sync_product_templates(*, run: CatalogSyncRun, client, since: datetime | None = None) -> CatalogSyncStats:
    created = updated = skipped = errors = 0

    for item in client.fetch_product_templates(since=since):
        try:
            product_type = ProductType.objects.get(code=item.product_type_code)

            obj = ProductTemplate.objects.filter(code=item.code).first()
            defaults = {
                "name_uk": _merge_name_uk(item.name_i18n, item.code),
                "name_i18n": item.name_i18n,
                "description_i18n": item.description_i18n,
                "product_type": product_type,
                "active": item.active,
                "sort_order": item.sort_order,
                "allowed_material_categories_json": item.allowed_material_categories_json,
                "parameter_schema_json": item.parameter_schema_json,
                "ui_schema_json": item.ui_schema_json,
                "route_profile": item.route_profile,
                "pricing_profile": item.pricing_profile,
                "external_id": item.external_id,
                "source_system": SyncSourceSystem.LIBRARY,
                "source_updated_at": item.updated_at,
            }

            if obj is None:
                ProductTemplate.objects.create(code=item.code, **defaults)
                created += 1
            else:
                changed = False
                for field, value in defaults.items():
                    if getattr(obj, field) != value:
                        setattr(obj, field, value)
                        changed = True
                if changed:
                    obj.save()
                    updated += 1
                else:
                    skipped += 1
        except Exception as exc:
            CatalogSyncIssue.objects.create(
                run=run,
                entity_type="product_template",
                external_id=item.external_id,
                code="sync_error",
                message=str(exc),
                payload_json={
                    "code": item.code,
                    "product_type_code": item.product_type_code,
                },
            )
            errors += 1

    return CatalogSyncStats(created, updated, skipped, errors)    
```

## `apps/admin/catalog/services/imposition_service.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `c0fd1e3ff16c1dc8ca8c37159efe927710903b1196a93c0516467b05dbca597a`

```python
from __future__ import annotations

from django.utils import timezone

from catalog.models import ImpositionJob, ProductTemplate
from .imposition_contracts import ImpositionRequest
from .imposition_provider_mock import MockImpositionProvider


class ImpositionServiceError(ValueError):
    """Raised when imposition request cannot be processed."""


def build_imposition_job(
    *,
    product_template_code: str,
    material_code: str,
    quantity: int,
    input_file_path: str | None = None,
) -> ImpositionJob:
    template = ProductTemplate.objects.filter(code=product_template_code, active=True).first()
    if template is None:
        raise ImpositionServiceError(f"ProductTemplate not found: {product_template_code}")

    layout_mode = template.layout_profile or "none"

    provider = MockImpositionProvider()
    request = ImpositionRequest(
        product_template_code=product_template_code,
        material_code=material_code,
        quantity=quantity,
        layout_mode=layout_mode,
        input_file_path=input_file_path,
    )
    result = provider.build_layout(request)

    job = ImpositionJob.objects.create(
        status=result.status,
        engine_code=result.engine_code,
        layout_mode=result.layout_mode,
        product_template_code=product_template_code,
        material_code=material_code,
        quantity=quantity,
        request_json={
            "product_template_code": product_template_code,
            "material_code": material_code,
            "quantity": quantity,
            "input_file_path": input_file_path or "",
        },
        result_json={
            "imposed_sheet_count": result.imposed_sheet_count,
            "items_per_sheet": result.items_per_sheet,
            "waste_percent": result.waste_percent,
            "output_file_path": result.output_file_path,
        },
        input_file_path=input_file_path or "",
        output_file_path=result.output_file_path or "",
        message=result.message,
        finished_at=timezone.now(),
    )
    return job
```

## `apps/admin/catalog/services/pricing.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `84f5845f33ebb58b1631eb423f24320d58d4eb33543e4cd76dc03c82265212f1`

```python
from __future__ import annotations

from dataclasses import dataclass
from decimal import Decimal, ROUND_UP

from catalog.models import Material, MaterialPrice, OperationPrice, ProductTemplate

from .route_builder import RouteStep, build_route


class PricingDataError(ValueError):
    """Raised when pricing data is missing or unsupported."""


@dataclass(frozen=True, slots=True)
class QuoteLine:
    code: str
    name: str
    category: str
    quantity: int
    unit: str
    unit_price: Decimal
    total: Decimal
    meta: dict


@dataclass(frozen=True, slots=True)
class QuoteResult:
    quantity: int
    route: list[RouteStep]
    lines: list[QuoteLine]
    subtotal: Decimal
    total: Decimal


def _round_money(value: Decimal) -> Decimal:
    return value.quantize(Decimal("0.01"))


def _apply_waste(quantity: int, waste_percent: Decimal) -> int:
    multiplier = Decimal("1.00") + (waste_percent / Decimal("100.00"))
    return int((Decimal(quantity) * multiplier).quantize(Decimal("1"), rounding=ROUND_UP))


def build_price_quote(
    product_template: ProductTemplate,
    material: Material,
    *,
    quantity: int,
    selected_operation_codes: list[str] | None = None,
    strict: bool = True,
    locale: str = "uk",
) -> QuoteResult:
    """Build a simple demo price quote based on route and base prices."""
    if quantity <= 0:
        raise PricingDataError("Quantity must be greater than zero.")

    route = build_route(
        product_template=product_template,
        material=material,
        selected_operation_codes=selected_operation_codes,
        strict=strict,
        locale=locale,
    )

    try:
        material_price = MaterialPrice.objects.get(material=material, active=True)
    except MaterialPrice.DoesNotExist as exc:
        raise PricingDataError(
            f"Missing active material price for material: {material.code}"
        ) from exc

    if material_price.unit not in {"sheet", "item"}:
        raise PricingDataError(
            f"Unsupported material price unit for v1: {material_price.unit}"
        )

    effective_material_quantity = _apply_waste(quantity, material_price.waste_percent)
    material_total = _round_money(material_price.price * Decimal(effective_material_quantity))

    lines: list[QuoteLine] = [
        QuoteLine(
            code=f"material:{material.code}",
            name=material.get_name(locale),
            category="material",
            quantity=effective_material_quantity,
            unit=material_price.unit,
            unit_price=material_price.price,
            total=material_total,
            meta={
                "requested_quantity": quantity,
                "waste_percent": str(material_price.waste_percent),
            },
        )
    ]

    subtotal = material_total

    for step in route:
        try:
            operation_price = OperationPrice.objects.get(
                operation_type__code=step.operation_code,
                active=True,
            )
        except OperationPrice.DoesNotExist as exc:
            raise PricingDataError(
                f"Missing active operation price for operation: {step.operation_code}"
            ) from exc

        if operation_price.unit == "order":
            billed_quantity = 1
        elif operation_price.unit in {"item", "sheet"}:
            billed_quantity = quantity
        else:
            raise PricingDataError(
                f"Unsupported operation price unit for v1: {operation_price.unit}"
            )

        total = _round_money(
            operation_price.setup_price
            + (operation_price.unit_price * Decimal(billed_quantity))
        )

        lines.append(
            QuoteLine(
                code=f"operation:{step.operation_code}",
                name=step.operation_name,
                category="operation",
                quantity=billed_quantity,
                unit=operation_price.unit,
                unit_price=operation_price.unit_price,
                total=total,
                meta={
                    "setup_price": str(operation_price.setup_price),
                    "group": step.operation_group,
                    "handler_code": step.handler_code,
                    "source": step.source,
                },
            )
        )
        subtotal += total

    subtotal = _round_money(subtotal)

    return QuoteResult(
        quantity=quantity,
        route=route,
        lines=lines,
        subtotal=subtotal,
        total=subtotal,
    )
```

## `apps/admin/catalog/services/projection.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `9d99f36aa3956abbec148d6a68fc4d3d1d01d974cb2f1f41602d6c681a5d270f`

```python
from __future__ import annotations

from dataclasses import dataclass

from catalog.models import Material, ProductTemplate

from .availability import get_available_operations
from .route_builder import build_route


@dataclass(frozen=True, slots=True)
class MaterialOption:
    code: str
    name: str
    category_code: str | None
    category_name: str | None
    form_factor: str
    density_gsm: int | None
    is_printable: bool


@dataclass(frozen=True, slots=True)
class ProductConfigurationPreview:
    product_template_code: str
    product_template_name: str
    material_options: list[MaterialOption]
    selected_material_code: str | None
    available_operation_codes: list[str]
    default_route_codes: list[str]


def get_material_options_for_template(
    product_template: ProductTemplate,
    *,
    only_printable: bool = True,
    locale: str = "uk",
) -> list[MaterialOption]:
    """Return materials allowed for the given product template."""

    qs = Material.objects.select_related("category").filter(active=True)

    if only_printable:
        qs = qs.filter(is_printable=True)

    allowed_categories = product_template.allowed_material_categories_json or []
    if allowed_categories:
        qs = qs.filter(category__code__in=allowed_categories)

    qs = qs.order_by("category__sort_order", "name_uk")

    result: list[MaterialOption] = []
    for material in qs:
        result.append(
            MaterialOption(
                code=material.code,
                name=material.get_name(locale),
                category_code=material.category.code if material.category else None,
                category_name=(
                    material.category.get_name(locale) if material.category else None
                ),
                form_factor=material.form_factor,
                density_gsm=material.density_gsm,
                is_printable=material.is_printable,
            )
        )

    return result


def build_product_configuration_preview(
    product_template: ProductTemplate,
    *,
    material: Material | None = None,
    locale: str = "uk",
) -> ProductConfigurationPreview:
    """Build a simple preview payload for UI/configuration layer."""

    material_options = get_material_options_for_template(
        product_template,
        locale=locale,
    )

    available_operation_codes: list[str] = []
    default_route_codes: list[str] = []
    selected_material_code: str | None = None

    if material is not None:
        selected_material_code = material.code

        available_operation_codes = [
            item.operation_type.code
            for item in get_available_operations(product_template, material)
        ]

        default_route_codes = [
            step.operation_code
            for step in build_route(product_template, material, locale=locale)
        ]

    return ProductConfigurationPreview(
        product_template_code=product_template.code,
        product_template_name=product_template.get_name(locale),
        material_options=material_options,
        selected_material_code=selected_material_code,
        available_operation_codes=available_operation_codes,
        default_route_codes=default_route_codes,
    )
```

## `apps/admin/catalog/services/route_builder.py`

- packet_role: `SUPPORTING_DEPENDENCY`
- sha256: `e117075401626f8c4b68ffd98fc5c114ef25ae489a58ea4468aeafcb022eabf6`

```python
from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from catalog.models import Material, ProductTemplate

from .availability import get_available_operations


class RouteValidationError(ValueError):
    """Raised when selected operations are invalid for current route context."""


@dataclass(frozen=True, slots=True)
class RouteStep:
    operation_code: str
    operation_name: str
    operation_group: str
    handler_code: str
    sequence_order: int
    source: str  # required | default | selected


def validate_selected_operation_codes(
    product_template: ProductTemplate,
    material: Material,
    *,
    selected_operation_codes: Iterable[str] | None = None,
) -> tuple[set[str], list[str]]:
    """Validate selected operation codes against available operations."""
    selected_codes = set(selected_operation_codes or [])
    available_operations = get_available_operations(
        product_template=product_template,
        material=material,
    )
    available_codes = {item.operation_type.code for item in available_operations}

    invalid_codes = sorted(selected_codes - available_codes)
    return selected_codes, invalid_codes


def build_route(
    product_template: ProductTemplate,
    material: Material,
    *,
    selected_operation_codes: Iterable[str] | None = None,
    strict: bool = False,
    locale: str = "uk",
) -> list[RouteStep]:
    """Build a simple production route for given template and material."""
    selected_codes, invalid_codes = validate_selected_operation_codes(
        product_template=product_template,
        material=material,
        selected_operation_codes=selected_operation_codes,
    )

    if strict and invalid_codes:
        raise RouteValidationError(
            "Invalid selected operations for current template/material: "
            + ", ".join(invalid_codes)
        )

    available_operations = get_available_operations(
        product_template=product_template,
        material=material,
    )

    route: list[RouteStep] = []

    for item in available_operations:
        source: str | None = None

        if item.is_required:
            source = "required"
        elif item.default_enabled:
            source = "default"
        elif item.operation_type.code in selected_codes:
            source = "selected"

        if source is None:
            continue

        route.append(
            RouteStep(
                operation_code=item.operation_type.code,
                operation_name=item.operation_type.get_name(locale),
                operation_group=item.operation_type.group,
                handler_code=item.operation_type.handler_code,
                sequence_order=item.sequence_order,
                source=source,
            )
        )

    route.sort(key=lambda step: (step.sequence_order, step.operation_code))
    return route
```

## `apps/api/backend/calculator_engine/app/api_errors.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/calculation_output_package.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `apps/api/backend/calculator_engine/app/services/configurator_submit.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `support/tests/unit/test_catalog_sync.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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

## `support/tests/unit/test_imposition_service.py`

- packet_role: `SUPPORTING_DEPENDENCY`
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

- packet_role: `SUPPORTING_DEPENDENCY`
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
