# Rhapsody API Validation: IRPInstanceSpecification

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPInstanceSpecification` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_specification.py`)
- Members: Python `5`, Java `6`, pywin32 `3`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `2` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |

## Expected Binding Differences

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Resolved Stubs (not deviations)

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_instance_slot() (no static COM member) | addInstanceSlot (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| is_root_instance_specification() (no static COM member) | isRootInstanceSpecification (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (3) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| classifier (property) -> classifier | getClassifier (method); setClassifier (method) | classifier (property) | MATCH | — |
| instance_slots (property) -> instanceSlots | getInstanceSlots (method) | instanceSlots (property) | MATCH | — |
| populate_slots() -> populateSlots | populateSlots (method) | populateSlots (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
