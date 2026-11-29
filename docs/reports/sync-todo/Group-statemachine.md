# Sync todo — `statemachine`

**2 classes** · ✅ 0 archived · ⚠️ 1 complete with deviation · ⬜ 1 open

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
| 1 | `irp_state_api_report` | IRPState | `elements/statemachine/model_statemachine.py` | 28 | 48 | 1/8 (②) | ⬜ open |
| 2 | `irp_state_vertex_api_report` | IRPStateVertex | `rhapsody_cli/models/com/telelogic/rhapsody/core/irp_statemachine.py` | 3 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ⚠️ complete with deviation |

## Row details

<details>
<summary><code>irp_state_api_report</code> · IRPState · 1/8 steps · ⬜ open</summary>

- **Status (2026-11-26):** not synced: no committed API report on main; verify_sync fails.
- **Note:** highest-use unsynced wrapper (234 src / 99 test references, 48 owned methods). Depends on `RPStateVertex` (stays in the legacy module); inherited members wait for a future base row. Sync after the catalog/report prerequisite above.
- [ ] ① §1
- [x] ② §2
- [ ] ③ §3 — regenerate the committed report + catalog entry; reconcile every owned member; one pywin32 member per call; catalog-absent sites = blockers
- [ ] ④ §4
- [ ] ⑤ §5 — add/update integration coverage for owned behavior in the mirrored test path; Windows = live run
- [ ] ⑥ §6
- [ ] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_state.rst` (anchor + deviation list-table) and toctree entry
- [ ] ⑧ §8 — `validate_interface.py` + `verify_sync.py` + skill self-tests + full unit and integration suites (new no-regression rule) + ruff/black/mypy; render the sync-report checklist

</details>

<details>
<summary><code>irp_state_vertex_api_report</code> · IRPStateVertex · 8/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** API sync complete; `verify_sync.py IRPStateVertex --strict-getters` green; macOS run, so §5 live execution is collection-only. Not a live-green claim.
- **Note:** base statechart vertex split out of `irp_statemachine.py` into the canonical `irp_state_vertex.py`; 7 owned members. The JavaDoc `getParent`/`setParent` pair maps to the read/write pywin32 `parent` property.
- [x] ① §1 — 7-member JavaDoc inventory published in the wrapper report.
- [x] ② §2 — canonical `irp_state_vertex.py`; class removed from `irp_statemachine.py`; imports/exports and tests updated.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; `parent` exposed as a read/write property; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests first (8 passed; 25 statements / 0 branches missed, 100.00%).
- [x] ⑤ §5 — integration coverage on the mirrored path; macOS = collection-only (903 tests collected). Live Windows run still pending.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_state_vertex.md` (SWR_ELEM_00396).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_state_vertex.rst` documents all public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2696 passed; ruff/black clean.

</details>
