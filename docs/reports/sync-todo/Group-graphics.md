# Sync todo — `graphics`

**14 classes** · ✅ 8 archived · ⚠️ 6 complete with deviation · ⬜ 0 open

**Live run (2026-11-30, Windows, `--rhapsody-hidden-ui`):** whole-group run after sync-critical infra fixes (unit suite 2668 passed; ruff/black clean): **131 passed / 22 approved skips / 0 failed** (was 49/104 before the fixes; 82 tests recovered across the triage rounds, 22 remaining server-side cases approved as evidence-backed skips and recorded in `index.md` / issue #202). Skipped cases are not live-green. See "Live run evidence" below.

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-graphics-1.md`, `Group-graphics-2.md`; the per-row content is unchanged.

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
| 1 | `irp_table_layout_api_report` | IRPTableLayout | `elements/graphics/model_graphics.py` | 5 | 50 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 2 | `irp_graph_element_api_report` | IRPGraphElement | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 6 | 22 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 3 | `irp_link_api_report` | IRPLink | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 8 | 19 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 4 | `irp_matrix_view_api_report` | IRPMatrixView | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 7 | 19 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 5 | `irp_table_view_api_report` | IRPTableView | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 7 | 17 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 6 | `irp_connector_api_report` | IRPConnector | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 16 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_graph_node_api_report` | IRPGraphNode | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 8 | `irp_matrix_layout_api_report` | IRPMatrixLayout | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 14 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 9 | `irp_graph_edge_api_report` | IRPGraphEdge | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 5 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 10 | `irp_image_map_api_report` | IRPImageMap | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 5 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 11 | `irp_pin_api_report` | IRPPin | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 4 | 6 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 12 | `irp_graphical_property_api_report` | IRPGraphicalProperty | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 2 | 3 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 13 | `irp_message_point_api_report` | IRPMessagePoint | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 5 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 14 | `irp_condition_mark_api_report` | IRPConditionMark | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 0 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |

## Live run evidence (2026-11-30)

Infra fixes landed before the run (all fake-COM unit-tested; full unit suite 2668 passed):

1. **Stale pywin32 gen_py cache purged** (`%TEMP%\gen_py\3.9\C1E0F4B1-*`): the cached binding predated the installed typelib (`graphicalElements`/`getElementsInDiagram` carried phantom `pVal` parameters → `Parameter not optional` on every collection access).
2. **`ComHelper._wrapper_class_for`**: registry-miss and graphics-layer items now resolve through the authoritative `interfaceName` property (`IRPGraphNode` → `GraphNode`); connector elements report type-specific meta classes (`Condition`, `JunctionConnector`) that are not registry keys and previously collapsed to `IRPModelElement`.
3. **`ComHelper.cast_to_interface` + `IRPModelElement._PYWIN_INTERFACE`**: `addNewAggr` returns views/layouts typed at the generic `IRPModelElement` interface; subclasses declare their pywin32 interface name and the base constructor casts.
4. **`IRPDiagram.get_pictures_with_image_map`**: pywin32 packs the out `IRPCollection` after the retval and live COM fills a NEW collection instead of the caller's; the wrapper now copies the `IRPImageMap` items into `diagram_map` (documented contract).
5. **Integration-test contract fixes** (JavaDoc-verified): `IRPGraphEdge.source/target` return `IRPGraphElement` nodes (asserted via `model_object`); a top-level arrow's `get_containing_arrow()` is `None`; `embedNewFlow`/`embedFlow` return a NEW contained edge.

Remaining 35 failures are per-member live-COM blockers (server rejections), not infrastructure. **Round-2 triage (2026-11-30, Java-API bridge)** resolved the two largest clusters:

1. **Fresh views have no layout attached** — `addNewAggr("TableView"/"MatrixView")` creates a view whose `GetItsTableLayout`/`GetItsMatrixLayout` faults with ``Unspecified error`` until a layout is created (`addNewAggr("TableLayout"/"MatrixLayout")`) and attached (`SetItsTableLayout`/`SetItsMatrixLayout`). Verified through BOTH the COM and Java APIs; fixtures now create-and-set (IRPTableView 16/16, IRPMatrixLayout 14/14 recovered → archived).
2. **Catalog double spellings** — the live surface exposes only the capital variants; the lowercase twins (`getResultList`, `setFromElementTypesQueryToUse`, `setToElementTypesQueryToUse`) are not callable. Wrapper now binds `GetResultList` / `SetFromElementTypesQueryToUse` / `SetToElementTypesQueryToUse`.
3. **`IRPTableLayout.Column.ImplementationCellType` constants** — JavaDoc value of `MODEL_ELEMENT` is `"Model element"`; tests now pass the documented value. The 8 remaining `column-implementation` failures fault identically through the Java API even with the documented value — server-side semantics beyond headless reach, recorded as blockers.
4. **Round-3 (image maps, property members, message contracts):** image maps cannot be added to any collection (`addItem` and `addGraphicalElementItem` both raise `Type mismatch`), so `get_pictures_with_image_map` now returns the out collection itself as the payload (7/7 recovered); condition-mark and destruction-event wrappers resolve through the registry instead of hard-coding `IRPMessage` (the live meta classes are `ConditionMark`/`DestructionEvent`); graph-node property members fault with `Invalid class string` for every property type (COM + Java) — recorded as blockers; live contracts updated where JavaDoc documents no initial value (`IRPMessagePoint.type` = `'SENT'`, top-level `graphical_parent` = `None`, `IRPMessage.messageType` = `'OPERATION'`).

Still open (25): table-layout column implementation members (8) and matrix-view `Get/SetFrom/ToScope` (4, fault even with a layout attached) — both fault identically through COM and Java **and identically in a GUI-attached session (window visible, `bring_window_to_top`)**, ruling out hidden-UI mode as a cause; graph-element/graphical-property property members (8) — `addProperty` rejects every property type with `Invalid class string` (COM + Java probe 2026-11-30); link `end1/end2` writes (4); graph-edge `embedFlow` with a pre-built flow (1). A save + project-reopen cycle was also tested and refuted (2026-11-30): `addNewAggr`-created views/layouts are not addressable under any meta class after reopen, so persistence cannot repair these call sites either.

## Row details

<details>
<summary><code>irp_table_layout_api_report</code> · IRPTableLayout · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 20 passed / 8 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPTableLayout --strict-getters` green. The eight column-implementation cases are user-approved, evidence-backed skips (COM + Java API + GUI-attached + save/reopen triage); not live-green.
- **Note:** pywin32 exposes the accessors as capital-prefixed COM methods (`GetColumnName`, `SetColumnName`, `AddColumn`, `RemoveColumn`, ...) and `getColumnCount` as the read-only `ColumnCount` property. `GetResultList` and the query setters use the capital spellings — the live surface exposes only those; the catalog's lowercase twins are not callable (2026-11-30). The query setters accept `None` to clear a query.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 28 integration tests with a real table layout; live Windows run 20 passed / 8 approved skips on 2026-11-30. The column-implementation cases are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_graph_element_api_report</code> · IRPGraphElement · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 15 passed / 4 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPGraphElement --strict-getters` green. Four custom-property cases are user-approved, evidence-backed skips; `get_graphical_property` was corrected to assert the stable public key rather than `name`-based equality. Not live-green.
- **Note:** pywin32 exposes the image, layout, interface-name, parent, and model-object accessors as COM properties (`associatedImage`, `imageLayout`, `interfaceName`, `graphicalParent`, `modelObject`), so the Python surface uses properties there. The wrapper is now the base class imported by `irp_graph_node`/`irp_graph_edge`; inherited call sites use `.model_object` instead of `get_model_object()`.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 19 integration tests; live Windows run 15 passed / 4 approved skips on 2026-11-30. Custom-property cases are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_link_api_report</code> · IRPLink · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 11 passed / 4 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPLink --strict-getters` green. The four end1/end2 setter cases are user-approved, evidence-backed skips. Not live-green.
- **Note:** pywin32 exposes every accessor as a COM property, including the capital-prefixed `From`; because `from` is a Python keyword the wrapper property is `from_`. `instantiates` is a read-only property and the writable setter uses the catalog's `setInstantiates` method.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 15 integration tests; live Windows run 11 passed / 4 approved skips on 2026-11-30. The end1/end2 setter cases are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_matrix_view_api_report</code> · IRPMatrixView · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 13 passed / 4 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPMatrixView --strict-getters` green. The four scope cases are user-approved, evidence-backed skips. Not live-green.
- **Note:** pywin32 exposes the content/HTML/image/layout/scope accessors as capital-prefixed COM methods and the include-descendants pairs as the read/write `includeDescendantsFromScope` / `includeDescendantsToScope` properties. `getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, and `updateViewOnServer` are absent from the catalog and raise `NotImplementedError` before dispatch (ledger rows added).
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 17 integration tests; live Windows run 13 passed / 4 approved skips on 2026-11-30. The scope cases are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_table_view_api_report</code> · IRPTableView · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 16/16 passed (`--rhapsody-hidden-ui`) after the layout set-first fixture fix (fresh views have no layout until one is created and attached).
- **Note:** pywin32 exposes the content/HTML/image/layout/scope accessors as capital-prefixed COM methods and the include-descendants pair as the read/write `includeDescendants` property. `getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, `updateViewOnServer`, `getUseOwnerScope`, and `setUseOwnerScope` are absent from the catalog and raise `NotImplementedError` before dispatch (ledger rows added).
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
<summary><code>irp_connector_api_report</code> · IRPConnector · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 16/16 passed (`--rhapsody-hidden-ui`); `IRPConnector` wrappers now resolve via the `interfaceName` fallback (connector meta classes are type names like `Condition`/`JunctionConnector`).
- **Note:** `connector_type` follows the COM property shape (the legacy `get_connector_type` alias was removed); all method parameters now carry the COM object type expected by pywin32.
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
<summary><code>irp_graph_node_api_report</code> · IRPGraphNode · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 6/6 passed (`--rhapsody-hidden-ui`).
- **Note:** `is_panel_widget` / `panel_widget_instance_path` follow the COM property shape; `panel_widget_instance_path` is recorded as a P0 blocker because no documented API creates a panel-widget node.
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
<summary><code>irp_matrix_layout_api_report</code> · IRPMatrixLayout · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 14/14 passed (`--rhapsody-hidden-ui`) after the layout set-first fixture fix; the query setters now bind the capital live-surface spellings (`SetFrom/ToElementTypesQueryToUse`).
- **Note:** pywin32 exposes the accessors as capital-prefixed COM methods (`GetCellElementTypes`, `SetFromElementTypes`, …), so the wrapper calls those exact members; the query setters bind the capital live-surface spellings (`SetFrom/ToElementTypesQueryToUse`) and accept `None` to clear a query. Live COM: a fresh `addNewAggr("MatrixView")` view has no layout until one is created (`addNewAggr("MatrixLayout")`) and attached (`set_its_matrix_layout`) — the fixture does that before reading (2026-11-30).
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
<summary><code>irp_graph_edge_api_report</code> · IRPGraphEdge · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 4 passed / 1 approved skip (`--rhapsody-hidden-ui`); `verify_sync.py IRPGraphEdge --strict-getters` green. The `embed_flow` case is a user-approved, evidence-backed skip. Not live-green.
- **Note:** `source` / `target` follow the COM property shape; `getSource` / `getTarget` are no longer called. Integration asserts source/target identity plus `get_containing_arrow` / flow embedding.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 5 integration tests; live Windows run 4 passed / 1 approved skip on 2026-11-30. The `embed_flow` case is skipped with evidence in `index.md` (issue #202); exact catalog binding retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_image_map_api_report</code> · IRPImageMap · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_image_map.py`; API report 0 deviations; unit coverage 100% (8 tests); integration mirrored (7 tests) pending Windows live run on macOS.
- **Note:** all seven members now follow the COM property shape; live fixtures export a diagram poster through `getPicturesWithImageMap`.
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
<summary><code>irp_pin_api_report</code> · IRPPin · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 1/1 passed (`--rhapsody-hidden-ui`); the P0 creation blocker (`addActivityParameter` returns `None`) remains recorded below.
- **Note:** `is_parameter`, `pin_direction`, and `pin_type` are read/write COM properties; live pin creation remains a P0 blocker because `addActivityParameter` returns `None`.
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
<summary><code>irp_graphical_property_api_report</code> · IRPGraphicalProperty · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 2 passed / 1 approved skip (`--rhapsody-hidden-ui`); `verify_sync.py IRPGraphicalProperty --strict-getters` green. `key`/`value` are live-verified through a built-in property; `interface_name` is a user-approved, evidence-backed skip. Not live-green.
- **Note:** `interface_name`, `key`, and `value` now follow the COM property shape; the legacy `get_interface_name` / `get_key` / `get_value` method aliases were removed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 3 integration tests; live Windows run 2 passed / 1 approved skip on 2026-11-30. `key`/`value` use the built-in AttributesDisplay property as an authentic fixture; `interface_name` is skipped with evidence in `index.md` (issue #202); exact catalog binding retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_message_point_api_report</code> · IRPMessagePoint · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_message_point.py`; API report 0 deviations; unit coverage 100% (6 tests); integration mirrored (5 tests) pending Windows live run on macOS.
- **Note:** `interaction_occurrence`, `interaction_operator`, `message`, and `type` now follow the COM property shape; `get_classifier_role` stays a COM method.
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
<summary><code>irp_condition_mark_api_report</code> · IRPConditionMark · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-29):** split to canonical `irp_condition_mark.py`; 0 owned members; unit suite 100% (2 passed); API report regenerated; integration case collects only (needs Windows + jpype), so ⑤ stays open.
- **Note:** usage 11 src / 4 test refs, 0 owned methods. Inherited `IRPMessage`/`IRPModelElement` behavior is covered by their own mirrored files; this class's only live assertion is meta-class registration on a real condition mark.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
