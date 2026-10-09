# Calculator Engine L0 — P10-C Semantic Review Closeout v0.1

## Status

- Packet: `P10-C operator_manifest_blueprint_sync_and_governance_tests`
- Status: `SEMANTIC_REVIEW_COMPLETE`
- HEAD: `f09a66d3dcea1d9ceb9aa572da6a789a26682116`
- Focused governance tests: `10 passed`
- Make/Blueprint/coordination targets executed by closeout: `false`
- External calls / DB access: `false`
- Canonical mutation performed: `false`

## Core conclusion

The current governance/operator surface is **mixed-generation**. Useful local development, test, Django and DB operator commands coexist with a stale/partial coordination layer.

The strongest integrity issue is `forprint_module_manifest.yaml`: it is not valid YAML because the tracked file includes a shell heredoc wrapper. The strongest control-flow issue is `sync_blueprint_directives.py`: it implements only `received/` import and index append, not the received/active/archived + exactly-one-active workflow required by the latest directive.

`governance-check` is also not a pure check: it pulls the Blueprint repo and synchronizes directives. Existing focused governance tests can still pass because they validate the older partial contract rather than the modern formal-intake gate.

## Findings

- `P10C-F01` — **Makefile is broad but not a clean operator-facing functional map**: It defines 40 explicit targets; 34 are visible through the help convention. Six are hidden, including blueprint-pull, blueprint-check, blueprint-sync-directives and coordination-check.
- `P10C-F02` — **Governance check is mutating despite its name**: governance-check invokes blueprint-pull and blueprint-sync-directives. The former runs git pull in the Blueprint repository and the latter writes Calculator received prompts/index state, so governance-check is not a pure readiness check.
- `P10C-F03` — **Governance/operator placeholders are exposed as supported targets**: coordination-fix explicitly reports that the automatic fixer is not implemented. check-report and status-report also contain fallback/deferred behavior rather than dedicated governed implementations.
- `P10C-F04` — **Makefile exposes direct Telegram transport**: telegram-check and telegram-send-test call api.telegram.org directly using Calculator credentials. This is operator-level evidence of the same direct-transport contradiction established in P09 against Integration Gateway ownership.
- `P10C-F05` — **Module manifest is not valid YAML**: forprint_module_manifest.yaml begins with a shell 'cat > ... <<YAML' wrapper and ends with the heredoc terminator. The embedded mapping is readable to humans but the tracked file cannot be parsed as the advertised YAML manifest.
- `P10C-F06` — **Blueprint self-check is read-only but structural only**: check_blueprint_instructions.py verifies configured Blueprint local path plus four required relative paths. It does not verify source branch/commit freshness, current directive identity, local active prompt or intake state.
- `P10C-F07` — **Directive sync implements received-only import, not the current formal prompt workflow**: sync_blueprint_directives.py copies active Blueprint directives into coordination/prompts/received and appends status=received entries. It has no active/archived local state management, no exactly-one-active enforcement and no current_status update.
- `P10C-F08` — **Directive sync can leave partial local mutation on source failure**: Available directives can be copied/appended and prompts/index.yaml is written before missing_sources is checked and return code 6 is emitted. The sync is therefore not all-or-nothing.
- `P10C-F09` — **Existing governance tests can pass while the modern control contract is unsatisfied**: The ten focused tests cover file existence, required Blueprint keys, Make target strings, received-only sync idempotency and documentation markers. They do not validate manifest YAML, help visibility, current status freshness, active/archived state, exactly one active prompt, current_status refresh or Gateway-mediated transport.
- `P10C-F10` — **README remains useful but is governance-incomplete**: The root README is a local development/admin/DB guide. It contains no Blueprint/coordination control workflow and therefore cannot serve as the complete current operator/control-plane description.

## Classification

| Path | Classification | Role |
|---|---|---|
| `Makefile` | `CONTRADICTS` | `mixed_operator_map_with_current_commands_and_governance_transport_drift` |
| `README.md` | `CURRENT_USEFUL` | `local_development_and_db_operator_guide` |
| `forprint_module_manifest.yaml` | `CONTRADICTS` | `broken_machine_readable_module_manifest` |
| `scripts/check_blueprint_instructions.py` | `CURRENT_USEFUL` | `read_only_blueprint_structure_visibility_check` |
| `scripts/sync_blueprint_directives.py` | `CONTRADICTS` | `obsolete_received_only_prompt_sync_mutator` |
| `support/tests/unit/test_blueprint_coordination.py` | `CURRENT_USEFUL` | `basic_coordination_surface_regression_tests` |
| `support/tests/unit/test_blueprint_sync_directives.py` | `CONTRADICTS` | `received_only_sync_contract_regression_test` |
| `support/tests/unit/test_boundary_docs.py` | `CURRENT_USEFUL` | `boundary_document_marker_regression_tests` |

## REUSE / EXTEND / ADAPT / REPLACE / NEW

### REUSE

- Current Makefile targets for local venv, tests, FastAPI, Django admin and supported DB operator tooling, subject to their packet-specific safety findings.
- Read-only Blueprint structure self-check as a bounded visibility primitive.
- Idempotent known-id handling and received/ import mechanics from sync_blueprint_directives.py.
- Boundary-document marker tests and basic coordination-file existence checks.
- README local-dev/admin/DB instructions that remain factually supported.

### EXTEND

- Governance tests to validate a parseable module manifest, status freshness, received/active/archived state, exactly one active prompt and automatic prompt-index/current-status coherence.
- Blueprint self-check with source revision/freshness and current directive identity evidence without turning it into a mutator.
- Operator help coverage so every supported human-facing governance command appears in make help.
- README with current governance/operator flow and reconciled architecture boundaries.

### ADAPT

- sync_blueprint_directives.py into the established formal prompt-state workflow rather than received-only import.
- governance-check into a clearly separated non-mutating check versus explicit pull/sync mutation workflow.
- status-report/check-report from fallback text into real project-native reports before treating them as supported governance capabilities.

### REPLACE

- The shell-wrapped forprint_module_manifest.yaml with a real YAML document.
- Direct Telegram Make targets with Gateway-owned transport/operator workflow when the cross-module migration is formally authorized.
- coordination-fix placeholder as an advertised operator command unless/until a real safe fixer exists.

### NEW

- None authorized during P10-C semantic review.
- Do not implement prompt activation, Gateway migration or manifest repair during L0 review; record them for the governed implementation phase.

## Execution boundary

P10-C records governance drift only. It does **not** repair the manifest, activate prompts, rewrite Makefile, or migrate direct Telegram transport. Those remain governed implementation work after L0 review.

## Next

`P10-D_SEMANTIC_PACKET_BUILD_REVIEW`
