# Sync todo — `common`

**7 classes** · ✅ 6 archived · ⚠️ 1 complete with deviation · ⬜ 0 open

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
| 1 | `irp_sys_ml_port_api_report` | IRPSysMLPort | `rhapsody_cli/models/elements/common/model_other_model.py` | 3 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 2 | `irp_classifier_role_api_report` | IRPClassifierRole | `rhapsody_cli/models/elements/common/model_other_model.py` | 1 | 8 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |
| 3 | `irp_enumeration_literal_api_report` | IRPEnumerationLiteral | `rhapsody_cli/models/elements/common/model_misc.py` | 1 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_constraint_api_report` | IRPConstraint | `rhapsody_cli/models/elements/common/model_misc.py` | 1 | 1 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 5 | `irp_comment_api_report` | IRPComment | `rhapsody_cli/models/elements/common/model_misc.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 6 | `irp_type_remediation` | IRPType | — | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_type_api_report` | IRPType | `models/elements/common/model_other_model.py` | — | — | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_sys_ml_port_api_report</code> · IRPSysMLPort · 8/8 steps · ✅ archived</summary>

- **Status (2026-03-19):** verify_sync passes; all steps archived. The live dispatch failures are resolved by `IRPInstance.__init__` casting to the concrete port interface.
- **Note:** usage 42 src / 21 test refs, 7 owned members. Split `IRPSysMLPort` into `irp_sysml_port.py`; `IRPClassifierRole` stays in `irp_other_model.py` for its own row. Three JavaDoc accessor pairs map to read/write pywin32 properties; `add_link` uses `call_com` and passes `None` for the JavaDoc-irrelevant association argument.
- [x] ① §1
- [x] ② §2 — canonical module `irp_sysml_port.py`; exports and direct imports updated
- [x] ③ §3 — 0 actionable deviations after binding migration
- [x] ④ §4 — 8 fake-COM unit tests, 100% statements/branches
- [x] ⑤ §5 — 4 focused Windows live integration tests pass. Direction tests assign a real classifier type first; link setup uses package global objects, typed flowports, and `assoc=None` as JavaDoc requires.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_sysml_port.md`
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_sysml_port.rst` + toctree entry
- [x] ⑧ §8 — validator 0 deviations; `verify_sync.py IRPSysMLPort --strict-getters --strict-inherited` green; skill harness 90 passed; full unit suite 2323 passed; unit coverage 100%; Ruff, Black, and mypy clean.

</details>

<details>
<summary><code>irp_classifier_role_api_report</code> · IRPClassifierRole · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-28):** re-sync found `referenced_sequence_diagram` has only an empty-state live test; the matrix had falsely recorded it as `identity/value`/`OK` on a stale test name. Corrected to `none`/`MISSING` with a P0 ledger row (issue #202). The blocker stays open; this is not a live-green claim for that getter.
- **Note:** usage 34 src / 13 test refs, 8 owned members. Split `IRPClassifierRole` into `irp_classifier_role.py`; this was the last class in `irp_other_model.py`, so the empty shim was removed. Four JavaDoc accessor pairs map to pywin32 properties; the recursive-roles getter remains a method.
- [x] ① §1
- [x] ② §2 — canonical module `irp_classifier_role.py`; exports and direct imports updated
- [x] ③ §3 — 0 actionable deviations after binding migration
- [x] ④ §4 — 9 fake-COM unit tests, 100% statements/branches
- [x] ⑤ §5 — 5 integration tests with real lifelines/diagrams; macOS = collection-only
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_classifier_role.md`
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_classifier_role.rst` + toctree entry
- [x] ⑧ §8 — validator 0 deviations; verify_sync + --strict-getters green; unit suite 2197 passed; skill harness 90 passed; mypy/ruff/black clean

</details>

<details>
<summary><code>irp_enumeration_literal_api_report</code> · IRPEnumerationLiteral · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-27):** verify_sync passes; all steps archived.
- **Note:** usage 21 src / 11 test refs, 2 owned members. Split `IRPEnumerationLiteral` into `irp_enumeration_literal.py`; siblings stay in `irp_misc.py`. The JavaDoc `getValue`/`setValue` pair maps to the pywin32 `value` property.
- [x] ① §1
- [x] ② §2 — canonical module `irp_enumeration_literal.py`; exports and direct imports updated
- [x] ③ §3 — 0 actionable deviations after binding migration
- [x] ④ §4 — 3 fake-COM unit tests, 100% statements/branches
- [x] ⑤ §5 — 1 integration test with a real enumeration literal; macOS = collection-only
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_enumeration_literal.md`
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_enumeration_literal.rst` + toctree entry
- [x] ⑧ §8 — validator 0 deviations; verify_sync + --strict-getters green; unit suite 2196 passed; skill harness 90 passed; mypy/ruff/black clean

</details>

<details>
<summary><code>irp_constraint_api_report</code> · IRPConstraint · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** all owned live cases pass; the populated getter is verified through the inherited JavaDoc `IRPAnnotation.addAnchor` relationship. The unrelated full integration-suite failures remain tracked separately; this row does not claim the full suite is green.
- **Note:** one owned JavaDoc getter maps to the read-only pywin32 `constraintsByMe` property. `IRPConstraint` now extends `IRPAnnotation` and casts generic aggregates to `IRPConstraint` in its constructor through `_PYWIN_INTERFACE`; the getter calls the exact property without accessor-level casting.
- [x] ① §1 — one owned getter tracked with a populated-state fixture row.
- [x] ② §2 — canonical wrapper and mirrored test/doc paths confirmed.
- [x] ③ §3 — JavaDoc package and `getConstraintsByMe()` contract matched to the read-only `constraintsByMe` property; inheritance and interface casting aligned; validator reports 0 actionable deviations.
- [x] ④ §4 — 4 fake-COM unit tests; focused wrapper coverage 100% (10 statements, 0 branches); full unit suite 2727 passed.
- [x] ⑤ §5 — focused Windows live run 2 passed / 0 failed / 0 skipped. The populated test creates a class, attaches it with inherited `add_anchor`, and asserts the exact class is returned; the empty-state case also passes.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_constraint.md` updated for `IRPAnnotation` inheritance and the live fixture.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_constraint.rst` updated for inherited anchor operations and the getter.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync` and `--strict-getters` pass; getter matrix/diff regenerated; skill harness 90 passed; full unit suite 2727 passed; focused coverage 100% (10 statements, 0 branches); Ruff, Black, and mypy pass; targeted Sphinx page build succeeds. The post-change full-suite prefix confirms 347 passed / 13 skipped / 7 unrelated `IRPImageMap` failures; the unbounded run's JPype/COM crash is a separate suite-wide issue, not a target failure. The full suite is not claimed green.

</details>

<details>
<summary><code>irp_comment_api_report</code> · IRPComment · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-27):** verify_sync passes; all steps archived.
- **Note:** usage 8 src / 7 test refs, 0 owned members. Split `IRPComment` into `irp_comment.py`; this was the last class in `irp_misc.py`, so the empty shim and its mirrored unit test were removed. Inheritance-only wrapper with no COM bindings.
- [x] ① §1
- [x] ② §2 — canonical module `irp_comment.py`; exports and direct imports updated
- [x] ③ §3 — 0 owned JavaDoc members, 0 catalog members, 0 actionable deviations
- [x] ④ §4 — 2 fake-COM unit tests, 100% statements/branches
- [x] ⑤ §5 — 1 integration test creating a real comment via the generic factory; macOS = collection-only
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_comment.md`
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_comment.rst` + toctree entry
- [x] ⑧ §8 — validator 0 deviations; verify_sync + --strict-getters green; unit suite 2195 passed; skill harness 90 passed; mypy/ruff/black clean

</details>

<details>
<summary><code>irp_type_remediation</code> · IRPType · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** all five typedef setter skips resolved by the Java API hint — setters require the type's kind to be `Typedef`; the integration fixture now sets that precondition. 12/12 live tests pass, 0 skips; P0 row removed.
- **Baseline:** 10 property-shape conversions. `is_enum` follows JavaDoc's Language-kind declaration parsing; `is_kind_enumeration` checks the Enumeration kind.
- [x] ① §1 — member checklist and getter matrix published.
- [x] ② §2
- [x] ③ §3 — all 10 property members reconciled against JavaDoc/catalog; validator reports 0 actionable deviations.
- [x] ④ §4 — fake-COM unit coverage: 37 passed, 95 statements / 0 branches, 100.00%; full unit suite 2323 passed.
- [x] ⑤ §5 — Windows live run 2026-11-29: `PYTHONPATH=src python -m pytest tests/integration/models/com/telelogic/rhapsody/core/test_irp_type.py --rhapsody-hidden-ui -q -o addopts=` → **12 passed** in 27.43s, 0 failed / 0 skipped / 0 xfail. The Java API probe reported `Typedef details can be set only for a type of kind 'Typedef'`; the new `_create_typedef` fixture sets `kind = "Typedef"` so `typedef_base_type`, `is_typedef_constant`, `is_typedef_ordered`, `is_typedef_reference`, and `typedef_multiplicity` all round-trip live. Enumeration literal add/delete and kind predicates still pass.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_type.md` checked/updated.
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_type.rst` checked for every public member.
- [x] ⑧ §8 — validator 0 deviations; `verify_sync.py IRPType --strict-getters` green; skill harness 90 passed; full unit suite 2434 passed; integration 12 passed / 0 skipped; Ruff, Black, and mypy clean. All former setter blockers resolved; no P0 row remains.
- [x] ⑧ §8 (re-run 2026-11-29, branch `feature/relations-api-sync`, Windows) — Java API exception message identified the missing `Typedef` kind precondition; integration fixture and skip markers updated, P0 row removed. Row archived.

</details>

<details>
<summary><code>irp_type_api_report</code> · IRPType · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-26):** verify_sync passes; all steps archived.
- **Note:** RPClassifierRole (1) and RPSysMLPort (3) sites in the same module are uncovered — out of this row's scope.
- [x] ① §1
- [x] ② §2
- [x] ③ §3 — baseline `validate_interface.py IRPType --source authority`; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [x] ④ §4
- [x] ⑤ §5 — add/update integration coverage for owned behavior (mirrored test path); Windows = live run, macOS = collection-only noted
- [x] ⑥ §6
- [x] ⑦ §7 — class RST page `docs/api/com/telelogic/rhapsody/core/<snake_case>.rst` (anchor `.. _rhapsody-java-interface-IRPType:` + deviation list-table)
- [x] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit suite + ruff/black/mypy (Windows: live integration); render the sync-report checklist

</details>
