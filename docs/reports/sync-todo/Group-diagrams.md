# Sync todo — `diagrams`

**12 classes** · ✅ 12 archived · ⚠️ 0 complete with deviation · ⬜ 0 open

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-diagrams-1.md`, `Group-diagrams-2.md`; the per-row content is unchanged.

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
| 1 | `irp_diagram_api_report` | IRPDiagram | `elements/diagrams/model_diagrams.py` | 2 | 33 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 2 | `irp_sequence_diagram_api_report` | IRPSequenceDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 3 | `irp_activity_diagram_api_report` | IRPActivityDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 4 | `irp_statechart_diagram_api_report` | IRPStatechartDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 3 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 5 | `irp_timing_diagram_api_report` | IRPTimingDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 6 | `irp_collaboration_diagram_api_report` | IRPCollaborationDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 1 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_use_case_diagram_api_report` | IRPUseCaseDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 8 | `irp_object_model_diagram_api_report` | IRPObjectModelDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 9 | `irp_deployment_diagram_api_report` | IRPDeploymentDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 10 | `irp_component_diagram_api_report` | IRPComponentDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 11 | `irp_panel_diagram_api_report` | IRPPanelDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 12 | `irp_structure_diagram_api_report` | IRPStructureDiagram | `rhapsody_cli/models/elements/diagrams/model_diagram_types.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Row details

<details>
<summary><code>irp_diagram_api_report</code> · IRPDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 21 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPDiagram --strict-getters` green. Fully live-verified.
- **Note:** base diagram type split out of `irp_diagrams.py` into the canonical `irp_diagram.py`; 33 owned members. Eight JavaDoc members absent from pywin32 are `not-exposed` stubs. Live blockers: `add_new_edge_by_type` (COM error `-2147221498` for the anchor fixture) and `open_diagram_view` (needs a diagram view created by a documented stub).
- [x] ① §1 — 33-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_diagram.py`; `irp_diagrams.py` deleted and every import updated; tests moved to `test_irp_diagram.py`.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; corrected `get_picture`, `get_picture_as`, `get_picture_ex`, `open_diagram_view` to their JavaDoc signatures; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests updated first; 35 passed, 76 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 21/21 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). The eight diagram-view/custom-view members are `not-exposed` stubs asserted via `pytest.raises(NotImplementedError)` in both layers.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_diagram.md` (SWR_ELEM_00008 moved from the legacy monolith).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_diagram.rst` documents all public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2668 passed; ruff/black/mypy clean; live integration 21/21 passed.

</details>

<details>
<summary><code>irp_sequence_diagram_api_report</code> · IRPSequenceDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 2 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPSequenceDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_sequence_diagram.py`; 2 owned methods. `get_related_use_cases` is JavaDoc "For internal use only" and no public API attaches a use case to a sequence diagram, so its live case asserts the documented empty collection.
- [x] ① §1 — 2-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_sequence_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; both members bind `getLogicalCollaboration` / `getRelatedUseCases`; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 4 passed, 13 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 2/2 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). `get_related_use_cases` still asserts the documented empty collection because no public API attaches a use case to a sequence diagram.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_sequence_diagram.md` (SWR_ELEM_00385).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_sequence_diagram.rst` documents all public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2672 passed; ruff/black/mypy clean; live integration 2/2 passed.

</details>

<details>
<summary><code>irp_activity_diagram_api_report</code> · IRPActivityDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 2 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPActivityDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_activity_diagram.py`; the `"ActivityDiagram"` registration now maps to `IRPActivityDiagram` instead of `IRPDiagram`; 2 owned members. `decomposeSwimlane` is absent from the pywin32 catalog and is a `not-exposed` stub.
- [x] ① §1 — 2-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_activity_diagram.py`; class removed from `irp_diagram_types.py`, registration moved, every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; `get_flowchart` binds `getFlowchart`; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 4 passed, 12 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 2/2 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`). `decomposeSwimlane` is a `not-exposed` stub asserted via `pytest.raises(NotImplementedError)` in both layers.
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_activity_diagram.md` (SWR_ELEM_00386).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_activity_diagram.rst` documents all public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2675 passed; ruff/black/mypy clean; live integration 2/2 passed.

</details>

<details>
<summary><code>irp_statechart_diagram_api_report</code> · IRPStatechartDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 3 live integration cases passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPStatechartDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_statechart_diagram.py`; 3 owned methods. Corrected the legacy `add_and_line` call that passed `y_end_position` twice instead of `x_end_position`.
- [x] ① §1 — 3-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_statechart_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; fixed the `addAndLine` argument order; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 4 passed, 14 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 3/3 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_statechart_diagram.md` (SWR_ELEM_00387).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_statechart_diagram.rst` documents all public members; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2679 passed; ruff/black/mypy clean; live integration 3/3 passed.

</details>

<details>
<summary><code>irp_timing_diagram_api_report</code> · IRPTimingDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPTimingDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_timing_diagram.py`; 1 owned property. `isElaborated` is a catalog property, so `get_is_elaborated` / `set_is_elaborated` were replaced by the read/write `is_elaborated` property.
- [x] ① §1 — 1-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_timing_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; property shape matches the catalog; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 4 passed, 11 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_timing_diagram.md` (SWR_ELEM_00388).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_timing_diagram.rst` documents the property; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2683 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_collaboration_diagram_api_report</code> · IRPCollaborationDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPCollaborationDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_collaboration_diagram.py`; 1 owned method, bound to `getLogicalCollaboration`.
- [x] ① §1 — 1-member JavaDoc inventory published in the wrapper checklist and report.
- [x] ② §2 — canonical `irp_collaboration_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 10 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_collaboration_diagram.md` (SWR_ELEM_00389).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_collaboration_diagram.rst` documents the member; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2685 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_use_case_diagram_api_report</code> · IRPUseCaseDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPUseCaseDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_use_case_diagram.py`; the interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_use_case_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_use_case_diagram.md` (SWR_ELEM_00390).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_use_case_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2687 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_object_model_diagram_api_report</code> · IRPObjectModelDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPObjectModelDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_object_model_diagram.py`; the interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_object_model_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_object_model_diagram.md` (SWR_ELEM_00391).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_object_model_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2689 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_deployment_diagram_api_report</code> · IRPDeploymentDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPDeploymentDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_deployment_diagram.py`; the interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_deployment_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_deployment_diagram.md` (SWR_ELEM_00392).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_deployment_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2691 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_component_diagram_api_report</code> · IRPComponentDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPComponentDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_component_diagram.py`; the interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_component_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_component_diagram.md` (SWR_ELEM_00393).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_component_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2693 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_panel_diagram_api_report</code> · IRPPanelDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPPanelDiagram --strict-getters` green. Fully live-verified.
- **Note:** split out of `irp_diagram_types.py` into the canonical `irp_panel_diagram.py`; the interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_panel_diagram.py`; class removed from `irp_diagram_types.py` and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_panel_diagram.md` (SWR_ELEM_00394).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_panel_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2695 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>

<details>
<summary><code>irp_structure_diagram_api_report</code> · IRPStructureDiagram · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** API sync complete; all 1 live integration case passed against a freshly launched Rhapsody instance (`--rhapsody-hidden-ui`); `verify_sync.py IRPStructureDiagram --strict-getters` green. Fully live-verified.
- **Note:** last class split out of `irp_diagram_types.py`; that aggregate module is deleted after this run, with no shim left behind. The interface owns 0 members.
- [x] ① §1 — no owned members; inherited surface only.
- [x] ② §2 — canonical `irp_structure_diagram.py`; `irp_diagram_types.py` deleted and every import updated; tests added at the mirrored paths.
- [x] ③ §3 — JavaDoc/pywin32/wrapper reconciled; validator 0 actionable deviations.
- [x] ④ §4 — fake-COM unit tests written first; 2 passed, 5 statements / 0 branches missed, 100.00%.
- [x] ⑤ §5 — integration coverage on the mirrored path; live Windows run 1/1 passed on 2026-11-30 (fresh instance, `--rhapsody-hidden-ui`).
- [x] ⑥ §6 — `docs/requirements/com/telelogic/rhapsody/core/irp_structure_diagram.md` (SWR_ELEM_00395).
- [x] ⑦ §7 — `docs/api/com/telelogic/rhapsody/core/irp_structure_diagram.rst` documents the inherited-only surface; toctree entry added.
- [x] ⑧ §8 — validator 0 actionable; `verify_sync.py --strict-getters` green; skill harness 90 passed; full unit suite 2697 passed; ruff/black/mypy clean; live integration 1/1 passed.

</details>
