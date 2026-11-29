# Sync todo — `graphics`

**14 classes** · ✅ 3 archived · ⚠️ 11 live-blocked · ⬜ 0 open

**Live run (2026-11-30, Windows, `--rhapsody-hidden-ui`):** whole-group run executed after sync-critical infra fixes (unit suite 2668 passed; ruff/black clean): **80 passed / 73 failed** (was 49/104 before the fixes). See "Live run evidence" below.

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
| 1 | `irp_table_layout_api_report` | IRPTableLayout | `elements/graphics/model_graphics.py` | 5 | 50 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 2 | `irp_graph_element_api_report` | IRPGraphElement | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 6 | 22 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 3 | `irp_link_api_report` | IRPLink | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 8 | 19 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 4 | `irp_matrix_view_api_report` | IRPMatrixView | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 7 | 19 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 5 | `irp_table_view_api_report` | IRPTableView | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 7 | 17 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 6 | `irp_connector_api_report` | IRPConnector | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 16 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_graph_node_api_report` | IRPGraphNode | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 7 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 8 | `irp_matrix_layout_api_report` | IRPMatrixLayout | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 14 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 9 | `irp_graph_edge_api_report` | IRPGraphEdge | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 5 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 10 | `irp_image_map_api_report` | IRPImageMap | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 5 | 7 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 11 | `irp_pin_api_report` | IRPPin | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 4 | 6 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 12 | `irp_graphical_property_api_report` | IRPGraphicalProperty | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 2 | 3 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 13 | `irp_message_point_api_report` | IRPMessagePoint | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 1 | 5 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 14 | `irp_condition_mark_api_report` | IRPConditionMark | `rhapsody_cli/models/elements/graphics/model_graphics.py` | 0 | 0 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |

## Live run evidence (2026-11-30)

Infra fixes landed before the run (all fake-COM unit-tested; full unit suite 2668 passed):

1. **Stale pywin32 gen_py cache purged** (`%TEMP%\gen_py\3.9\C1E0F4B1-*`): the cached binding predated the installed typelib (`graphicalElements`/`getElementsInDiagram` carried phantom `pVal` parameters → `Parameter not optional` on every collection access).
2. **`ComHelper._wrapper_class_for`**: registry-miss and graphics-layer items now resolve through the authoritative `interfaceName` property (`IRPGraphNode` → `GraphNode`); connector elements report type-specific meta classes (`Condition`, `JunctionConnector`) that are not registry keys and previously collapsed to `IRPModelElement`.
3. **`ComHelper.cast_to_interface` + `IRPModelElement._PYWIN_INTERFACE`**: `addNewAggr` returns views/layouts typed at the generic `IRPModelElement` interface; subclasses declare their pywin32 interface name and the base constructor casts.
4. **`IRPDiagram.get_pictures_with_image_map`**: pywin32 packs the out `IRPCollection` after the retval and live COM fills a NEW collection instead of the caller's; the wrapper now copies the `IRPImageMap` items into `diagram_map` (documented contract).
5. **Integration-test contract fixes** (JavaDoc-verified): `IRPGraphEdge.source/target` return `IRPGraphElement` nodes (asserted via `model_object`); a top-level arrow's `get_containing_arrow()` is `None`; `embedNewFlow`/`embedFlow` return a NEW contained edge.

Remaining 73 failures are per-member live-COM blockers (server rejections), not infrastructure: `GetItsTableLayout` (30), `GetItsMatrixLayout` (16), `addItem` on `create_new_collection()` collections (7), `addProperty`/`setPropertyValue` (7), `GetFromScope`/`GetToScope` (4), link `end1/end2` name/multiplicity writes (4), plus semantic mismatches (`IRPMessagePoint.type` returns `'SENT'`, top-level `graphical_parent` is `None`, condition-mark creation faults `Member not found`).

## Row details

<details>
<summary><code>irp_table_layout_api_report</code> · IRPTableLayout · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_table_layout.py`; API report 0 deviations; unit coverage 100% (53 tests); integration mirrored (28 tests) pending Windows live run on macOS. The obsolete `irp_graphics.py` module and `test_irp_graphics.py` were removed.
- **Note:** pywin32 exposes the accessors as capital-prefixed COM methods (`GetColumnName`, `SetColumnName`, `AddColumn`, `RemoveColumn`, ...) and `getColumnCount` as the read-only `ColumnCount` property. The `GetResultList` and query setters keep the catalog's lowercase spellings that carry the COM signature metadata; the query setters accept `None` to clear a query.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_graph_element_api_report</code> · IRPGraphElement · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_element.py`; API report 0 deviations; unit coverage 100% (23 tests); integration mirrored (20 tests) pending Windows live run on macOS.
- **Note:** pywin32 exposes the image, layout, interface-name, parent, and model-object accessors as COM properties (`associatedImage`, `imageLayout`, `interfaceName`, `graphicalParent`, `modelObject`), so the Python surface uses properties there. The wrapper is now the base class imported by `irp_graph_node`/`irp_graph_edge`; inherited call sites use `.model_object` instead of `get_model_object()`.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_link_api_report</code> · IRPLink · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_link.py`; API report 0 deviations; unit coverage 100% (20 tests); integration mirrored (15 tests) pending Windows live run on macOS.
- **Note:** pywin32 exposes every accessor as a COM property, including the capital-prefixed `From`; because `from` is a Python keyword the wrapper property is `from_`. `instantiates` is a read-only property and the writable setter uses the catalog's `setInstantiates` method.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_matrix_view_api_report</code> · IRPMatrixView · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_view.py`; API report 0 actionable deviations (5 documented `documented_unavailable` rows); unit coverage 100% (20 tests); integration mirrored (17 tests) pending Windows live run on macOS.
- **Note:** pywin32 exposes the content/HTML/image/layout/scope accessors as capital-prefixed COM methods and the include-descendants pairs as the read/write `includeDescendantsFromScope` / `includeDescendantsToScope` properties. `getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, and `updateViewOnServer` are absent from the catalog and raise `NotImplementedError` before dispatch (ledger rows added).
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_table_view_api_report</code> · IRPTableView · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_table_view.py`; API report 0 actionable deviations (6 documented `documented_unavailable` rows); unit coverage 100% (18 tests); integration mirrored (16 tests) pending Windows live run on macOS.
- **Note:** pywin32 exposes the content/HTML/image/layout/scope accessors as capital-prefixed COM methods and the include-descendants pair as the read/write `includeDescendants` property. `getCellElements`, `getCellString`, `getColumnCount`, `getRowCount`, `updateViewOnServer`, `getUseOwnerScope`, and `setUseOwnerScope` are absent from the catalog and raise `NotImplementedError` before dispatch (ledger rows added).
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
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
<summary><code>irp_matrix_layout_api_report</code> · IRPMatrixLayout · 7/8 steps · ⚠️ live-blocked</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_matrix_layout.py`; API report 0 deviations; unit coverage 100% (17 tests); integration mirrored (14 tests) pending Windows live run on macOS.
- **Note:** pywin32 exposes the accessors as capital-prefixed COM methods (`GetCellElementTypes`, `SetFromElementTypes`, …), so the wrapper calls those exact members; the two query setters keep the catalog's lowercase `setFromElementTypesQueryToUse` / `setToElementTypesQueryToUse` names and accept `None` to clear a query. No documented member creates a matrix layout, so the live fixture builds a matrix view through `addNewAggr` and reads its layout via `IRPMatrixView.getItsMatrixLayout`.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_graph_edge_api_report</code> · IRPGraphEdge · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_edge.py`; API report 0 deviations; unit coverage 100% (7 tests); integration mirrored (4 tests) pending Windows live run on macOS.
- **Note:** `source` / `target` follow the COM property shape; `getSource` / `getTarget` are no longer called. Integration asserts source/target identity plus `get_containing_arrow` / flow embedding.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_image_map_api_report</code> · IRPImageMap · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_image_map.py`; API report 0 deviations; unit coverage 100% (8 tests); integration mirrored (7 tests) pending Windows live run on macOS.
- **Note:** all seven members now follow the COM property shape; live fixtures export a diagram poster through `getPicturesWithImageMap`.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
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
<summary><code>irp_graphical_property_api_report</code> · IRPGraphicalProperty · 7/8 steps · ⚠️ live-blocked</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graphical_property.py`; API report 0 deviations; unit coverage 100% (4 tests); integration mirrored (3 tests) pending Windows live run on macOS.
- **Note:** `interface_name`, `key`, and `value` now follow the COM property shape; the legacy `get_interface_name` / `get_key` / `get_value` method aliases were removed.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_message_point_api_report</code> · IRPMessagePoint · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_message_point.py`; API report 0 deviations; unit coverage 100% (6 tests); integration mirrored (5 tests) pending Windows live run on macOS.
- **Note:** `interaction_occurrence`, `interaction_operator`, `message`, and `type` now follow the COM property shape; `get_classifier_role` stays a COM method.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_condition_mark_api_report</code> · IRPConditionMark · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** split to canonical `irp_condition_mark.py`; 0 owned members; unit suite 100% (2 passed); API report regenerated; integration case collects only (needs Windows + jpype), so ⑤ stays open.
- **Note:** usage 11 src / 4 test refs, 0 owned methods. Inherited `IRPMessage`/`IRPModelElement` behavior is covered by their own mirrored files; this class's only live assertion is meta-class registration on a real condition mark.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [ ] ⑤ §5 — collect-only on macOS; run `pytest tests/integration/.../test_irp_condition_mark.py` on Windows
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
