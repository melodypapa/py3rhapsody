# Sync todo — `variables`

**8 classes** · ✅ 6 archived · ⬜ 0 open · 2 superseded duplicate rows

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

`[x] §2` on every row records the 2026-11-24 bulk package move; the 2026-11-30 runs completed the move by splitting the legacy combined `irp_variables.py` into one canonical module per Java interface.

## At a glance

| # | Class | Interface | Legacy source | Sites | Owned | Steps | Status |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `irp_tag` | IRPTag | `rhapsody_cli/models/elements/variables/model_variables.py` | 8 | 8 | 8/8 | ✅ archived |
| 2 | `irp_variable` | IRPVariable | `rhapsody_cli/models/elements/variables/model_variables.py` | 8 | 10 | 8/8 | ✅ archived |
| 3 | `irp_argument_remediation` | IRPArgument | — | — | — | — | superseded duplicate of row 8 |
| 4 | `irp_attribute_remediation` | IRPAttribute | — | — | — | — | superseded duplicate of row 7 |
| 5 | `irp_argument_remediation` | IRPArgument | — | — | — | — | superseded duplicate of row 8 |
| 6 | `irp_attribute_remediation` | IRPAttribute | — | — | — | — | superseded duplicate of row 7 |
| 7 | `irp_attribute_api_report` | IRPAttribute | `models/elements/variables/model_variables.py` | — | — | 8/8 | ✅ archived |
| 8 | `irp_argument_api_report` | IRPArgument | `models/elements/variables/model_variables.py` | — | — | 8/8 | ✅ archived |

Rows 3–6 tracked the Java-style getters/setters for `argumentDirection` and the six `IRPAttribute` properties. Both wrappers now verify clean with property-shaped bindings and no legacy helpers, so those rows carry no remaining work and are superseded by rows 7–8.

## Row details

<details>
<summary><code>irp_tag</code> · IRPTag · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** synced. Canonical module `irp_tag.py`; `base`, `fromProfile`, `multiplicity`, `tagMetaClass` and `value` bound as pywin32 properties, `setTagContextValue` implemented as a two-collection pywin32 method (previously missing). `_PYWIN_INTERFACE` added for the `addNewAggr` generic dispatch.
- **Live observation:** `base` is `None` for local, profile and stereotype tags on this build (JavaDoc scopes it to profile/stereotype tags); exact catalog binding retained and the observed contract is asserted with a dated comment.
- **Evidence:** validator clean (0 deviations); `verify_sync.py` clean incl. `--strict-getters`; unit 11 passed / 100% (34 stmts, 2 branches); live integration 6 passed; full unit suite 2729 passed.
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
<summary><code>irp_variable</code> · IRPVariable · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** synced. Canonical module `irp_variable.py`; `declaration`, `defaultValue`, `type` and `valueSpecifications` bound as pywin32 properties; `addElementDefaultValue`, `addStringDefaultValue` and `setTypeDeclaration` kept as pywin32 methods.
- **Live correction:** the old `setTypeDeclaration` TODO claimed a silent no-op; passing a real classifier name live changes `type` to that classifier, so the direct catalog binding is correct.
- **Evidence:** validator clean (0 deviations); `verify_sync.py` clean incl. `--strict-getters`; unit 23 passed / 100% (37 stmts, 6 branches); live integration 6 passed; full unit suite 2729 passed.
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
<summary><code>irp_attribute_api_report</code> · IRPAttribute · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** shares the 14 covered sites with IRPArgument in the same module; `multiplicity`/`declaration`/`defaultValue` properties per catalog.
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
<summary><code>irp_argument_api_report</code> · IRPArgument · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** shares the 14 covered sites with IRPAttribute in the same module.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
