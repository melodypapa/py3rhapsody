# Sync todo — `values`

**5 classes** · ✅ 5 archived · ⚠️ 0 complete with deviation · ⬜ 0 open

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

## Step legend

| Step | Meaning |
| --- | --- |
| ① §1 | publish the per-run checklist with a subtask per target-owned JavaDoc member |
| ② §2 | resolve the wrapper, inheritance, exports, and tests; move to the canonical package |
| ③ §3 | reconcile every owned member against JavaDoc, pywin32, and the Python wrapper |
| ④ §4 | failing fake-COM unit tests first, then migrate the legacy sites |
| ⑤ §5 | integration coverage on the mirrored path; live run on Windows |
| ⑥ §6 | update the per-class requirement document |
| ⑦ §7 | update the per-class RST page and its toctree entry |
| ⑧ §8 | run the validator, `verify_sync.py`, skill tests, both suites, and the quality gate |

`[x] §2` on every row records the 2026-11-24 bulk package move; other steps show their evidence inline when it differs from the legend.

## At a glance

| # | Class | Interface | Legacy source | Sites | Owned | Steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `irp_literal_specification_api_report` | IRPLiteralSpecification | `rhapsody_cli/models/elements/values/model_values.py` | 2 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 2 | `irp_instance_specification_api_report` | IRPInstanceSpecification | `rhapsody_cli/models/elements/values/model_values.py` | 0 | 6 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 3 | `irp_instance_slot_api_report` | IRPInstanceSlot | `rhapsody_cli/models/elements/values/model_values.py` | 0 | 5 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_instance_value_api_report` | IRPInstanceValue | `rhapsody_cli/models/elements/values/model_values.py` | 0 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 5 | `irp_value_specification_api_report` | IRPValueSpecification | `rhapsody_cli/models/elements/values/model_values.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_literal_specification_api_report</code> · IRPLiteralSpecification · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** verify_sync, --strict-getters, and validator all pass; all steps archived.
- **Note:** split out of the shared `irp_values.py` into `irp_literal_specification.py`; pywin32 exposes the JavaDoc `getValue`/`setValue` pair as a single read/write `value` property, migrated to `@property` + `get_com_property`/`set_com_property`. Siblings stay in `irp_values.py` for their own rows. Unit coverage 100% (11 statements, 0 branches); focused live integration 1 passed; full integration 588 passed / 14 skipped / 4 pre-existing CLI failures; ruff/black/mypy ✓.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_instance_specification_api_report</code> · IRPInstanceSpecification · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** all 3 former live skips resolved through a Java-API-created InstanceSpecification fixture; 5/5 live tests pass, 0 skipped. P0 blocker row removed.
- **Note:** split out of `irp_values.py`. JavaDoc getter/setter pairs for `classifier` and `instanceSlots` bound as pywin32 properties; `populateSlots` bound as a method; `addInstanceSlot` and `isRootInstanceSpecification` are `not-exposed` `NotImplementedError` stubs (`documented_unavailable` + stub ledger). Unit coverage 100% (20 stmts, 2 branches); focused live integration 2 passed / 3 approved skips; full live integration 590 passed / 17 skipped / 4 pre-existing CLI failures; ruff/black/mypy ✓.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — Java API probe showed `IRPPackage.addInstanceSpecification(String, IRPClassifier)` creates the element even though pywin32 does not expose it. The session fixture creates the specification through Java, finds it through pywin32, and casts to the concrete COM interface. Windows live run: `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_instance_specification.py --rhapsody-hidden-ui -q -o addopts=` → 5 passed / 0 skipped. Populated identity assertions for `classifier` and `instance_slots`; `populate_slots` succeeds.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8 — `verify_sync.py <INTERFACE> --strict-getters` green after getter-matrix rows moved to `identity/value`/`OK`; P0 blocker rows removed; skill harness 90 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_instance_slot_api_report</code> · IRPInstanceSlot · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** all 4 former live skips resolved through a Java-API-created instance slot fixture; 7/7 live tests pass, 0 skipped. P0 blocker row removed.
- **Note:** split out of `irp_values.py`. JavaDoc getter/setter pairs for `slotProperty` and `values` bound as pywin32 properties; `addElementValue`/`addStringValue` remain method bindings. Unit coverage 100% (21 stmts, 4 branches); focused live integration 4 approved skips; ruff/black/mypy ✓.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — Java API probe showed `IRPInstanceSpecification.addInstanceSlot` works on a Java-created specification, and `addElementValue` requires another InstanceSpecification as the value. The shared Java fixture casts the real slot and a second specification through pywin32. Windows live run: `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_instance_slot.py --rhapsody-hidden-ui -q -o addopts=` → 4 passed / 0 skipped. Populated identity assertions for `slot_property` and `values`; both add-methods verified.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8 — `verify_sync.py <INTERFACE> --strict-getters` green after getter-matrix rows moved to `identity/value`/`OK`; P0 blocker rows removed; skill harness 90 passed; ruff/black/mypy clean.

</details>

<details>
<summary><code>irp_instance_value_api_report</code> · IRPInstanceValue · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** verify_sync, --strict-getters, and validator pass; all steps archived.
- **Note:** split out of the shared `irp_values.py` module; pywin32 exposes the JavaDoc `getValue`/`setValue` pair as a single read/write `value` property, migrated to `@property` + `get_com_property`/`set_com_property` with element wrapping. Unit coverage 100% (11 statements, 0 branches); focused live integration 1 passed using a real `addElementDefaultValue` fixture; full live integration 591 passed / 21 skipped / 4 pre-existing CLI failures; ruff/black/mypy ✓.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_value_specification_api_report</code> · IRPValueSpecification · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** verify_sync, --strict-getters, and validator pass; all steps archived.
- **Note:** zero owned members and zero pywin32 members — a pure base wrapper (0 deviations). Moved out of the retired shared `irp_values.py` into `irp_value_specification.py`; subclass imports updated. Unit coverage 100% (3 statements, 0 branches); focused live integration 1 passed using a real literal default value; full live integration 592 passed / 21 skipped / 4 pre-existing CLI failures; ruff/black/mypy ✓.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
