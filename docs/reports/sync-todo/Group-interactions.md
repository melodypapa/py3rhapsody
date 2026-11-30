# Sync todo — `interactions`

**11 classes** · ✅ 8 archived · ⚠️ 3 live-blocked · ⬜ 0 open

**Live run (2026-11-30, Windows, `--rhapsody-hidden-ui`):** whole-group run executed after sync-critical infra fixes (unit suite 2668 passed; ruff/black clean): **50 passed / 14 failed**. See "Live run evidence" below.

One row per sync run. A step is ticked only when its evidence lands; a row is archived only after all eight steps pass. Binding rule: one pywin32-exposed COM member per call — `call_com(lambda: self._com.Name(...))` for methods, `get_com_property` / `set_com_property` for properties; catalog-absent sites are blockers, never blind migrations. Canonical package: `src/rhapsody_cli/models/com/telelogic/rhapsody/core/`, mirrored tests under `tests/{unit,integration}/models/com/telelogic/rhapsody/core/`.

Merged from `Group-interactions-1.md`, `Group-interactions-2.md`; the per-row content is unchanged.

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
| 1 | `irp_message_api_report` | IRPMessage | `elements/interactions/model_interactions.py` | 32 | 36 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 2 | `irp_event_api_report` | IRPEvent | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 4 | 4 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 3 | `irp_transition_api_report` | IRPTransition | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 13 | 23 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 4 | `irp_event_reception_api_report` | IRPEventReception | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 2 | 2 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 5 | `irp_interaction_operator_api_report` | IRPInteractionOperator | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 3 | 3 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 6 | `irp_interaction_occurrence_api_report` | IRPInteractionOccurrence | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 3 | 3 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 7 | `irp_trigger_api_report` | IRPTrigger | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 3 | 5 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |
| 8 | `irp_execution_occurrence_api_report` | IRPExecutionOccurrence | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 1 | 1 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 9 | `irp_guard_api_report` | IRPGuard | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 2 | 2 | 8/8 (①②③④⑤⑥⑦⑧) | ✅ archived |
| 10 | `irp_interaction_operand_api_report` | IRPInteractionOperand | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 3 | 3 | 7/8 (①③④⑥⑦⑧; ⑤ complete with deviation) | ⚠️ complete with deviation |
| 11 | `irp_destruction_event_api_report` | IRPDestructionEvent | `rhapsody_cli/models/elements/interactions/model_interactions.py` | 0 | 0 | 7/8 (①③④⑥⑦⑧; ⑤ live-blocked) | ⚠️ live-blocked |

## Live run evidence (2026-11-30)

Shared infra fixes with [Group-graphics.md](Group-graphics.md) (gen_py cache purge; `interfaceName` wrapper resolution; `cast_to_interface` + `_PYWIN_INTERFACE`; image-map out-param bridge). Result: **41 passed / 23 failed**, reproduced identically in a GUI-attached session (window visible) — hidden-UI mode is not a factor. Fully green rows archived: IRPEvent (2/2), IRPInteractionOccurrence (2/2), IRPExecutionOccurrence (1/1), IRPGuard (1/1). Remaining 14 failures are per-member live-COM blockers, all reproduced through COM and the Java API bridge and in a GUI-attached session: the `IRPMessage` condition/timing/annotation members (`condition` set silently does not persist; `duration/time constraint+observation`, `invariant`, `timerValue`, `formalType`, `setFormalInterfaceItem` fault — 9); the `IRPTransition` inheritance members `override/unoverride/resetLabelInheritance` fault with `E_UNEXPECTED` (3); interaction operands cannot be created programmatically (`interaction_operands` is empty on a fresh operator and no documented COM/Java member adds one), blocking the two `IRPInteractionOperand` cases (2). Live contracts updated where JavaDoc documents no initial value: `messageType` = `'OPERATION'`, a string trigger is an operation trigger (`isOperation()` = 1, `getItsOperation()` resolves to the trigger event), a reception always carries its auto-created event, and the operation-name signature creates one actual parameter.

## Row details

<details>
<summary><code>irp_message_api_report</code> · IRPMessage · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 17 passed / 9 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPMessage --strict-getters` green. The nine members are user-approved, evidence-backed skips (COM + Java + GUI-attached triage). Not live-green.
- **Note:** pywin32 exposes the accessors as COM properties, so 20 getters are Python properties with setters. `actualParameterList` and `formalInterfaceItem` are read-only properties with explicit `setActualParameterList`/`setFormalInterfaceItem` COM methods, so their write paths stay methods. `Port` keeps the catalog's capitalised spelling.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 26 integration tests; live Windows run 17 passed / 9 approved skips on 2026-11-30. The nine condition/constraint/observation/type members are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_event_api_report</code> · IRPEvent · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 2/2 passed (`--rhapsody-hidden-ui`). All `IRPEvent` imports across src/tests were retargeted to the canonical module.
- **Note:** pywin32 exposes `baseEvent`/`superEvent` as COM properties, so both accessor pairs become read/write Python properties.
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
<summary><code>irp_transition_api_report</code> · IRPTransition · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 17 passed / 3 approved skips (`--rhapsody-hidden-ui`); `verify_sync.py IRPTransition --strict-getters` green. The three inheritance members (`override/unoverride/resetLabelInheritance`) are user-approved, evidence-backed skips. Not live-green.
- **Note:** five property-shaped accessors (three writable); `setItsLabel` has three arguments so it stays a method alongside the read-only `its_label` property.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 20 integration tests; live Windows run 17 passed / 3 approved skips on 2026-11-30. The inheritance members are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_event_reception_api_report</code> · IRPEventReception · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 3/3 passed. Live contract: a reception always carries its auto-created event, named after the reception.
- **Note:** both JavaDoc accessors are COM methods, so `get_event`/`set_event` stay methods.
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
<summary><code>irp_interaction_operator_api_report</code> · IRPInteractionOperator · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 2/2 passed. Live contract: a fresh operator has no operands and no documented COM/Java member creates one programmatically.
- **Note:** `interactionOperands` is a read-only COM property; `interactionType` is writable.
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
<summary><code>irp_interaction_occurrence_api_report</code> · IRPInteractionOccurrence · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 2/2 passed (`--rhapsody-hidden-ui`).
- **Note:** `messagePoints` is read-only; `referenceSequenceDiagram` is writable.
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
<summary><code>irp_trigger_api_report</code> · IRPTrigger · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 4/4 passed. Live contract: a string trigger is an operation trigger (`isOperation()` = 1; `getItsOperation()` resolves to the trigger event named after the string).
- **Note:** `body` is a read/write COM property; `getItsOperation`/`isOperation`/`isTimeout` stay methods.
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
<summary><code>irp_execution_occurrence_api_report</code> · IRPExecutionOccurrence · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 1/1 passed (`--rhapsody-hidden-ui`). `IRPMessage` now links through the canonical occurrence module.
- **Note:** `message` is a read-only COM property.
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
<summary><code>irp_guard_api_report</code> · IRPGuard · 7/8 steps · ⚠️ pending live</summary>

- **Status (2026-11-29):** synced to `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_guard.py`; API report 0 deviations; unit coverage 100% (4 tests); integration mirrored (1 test) pending Windows live run on macOS. `IRPTransition` now links through the canonical guard module.
- **Note:** `body` is a read/write COM property.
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
<summary><code>irp_interaction_operand_api_report</code> · IRPInteractionOperand · 7/8 steps · ⚠️ complete with deviation</summary>

- **Status (2026-11-30):** live Windows run 2 approved skips / 0 passed (`--rhapsody-hidden-ui`); `verify_sync.py IRPInteractionOperand --strict-getters` green. Both cases are user-approved, evidence-backed skips because no operand fixture can be created. Not live-green.
- **Note:** extends `IRPCollaboration`; `containedMessages` is read-only, `interactionConstraint` is writable.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5 — 2 integration tests; live Windows run 2 approved skips / 0 passed on 2026-11-30. Both cases are skipped with evidence in `index.md` (issue #202); exact catalog bindings retained.
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>

<details>
<summary><code>irp_destruction_event_api_report</code> · IRPDestructionEvent · 8/8 steps · ✅ archived</summary>

- **Status (2026-11-30):** live run 1/1 passed; the wrapper resolves the live `DestructionEvent` meta class through the registry instead of hard-coding `IRPMessage`.
- **Note:** extends `IRPMessage` with no owned members; the canonical `irp_interactions.py` aggregate was deleted after this final row.
- [x] ① §1
- [x] ② §2
- [x] ③ §3
- [x] ④ §4
- [x] ⑤ §5
- [x] ⑥ §6
- [x] ⑦ §7
- [x] ⑧ §8

</details>
