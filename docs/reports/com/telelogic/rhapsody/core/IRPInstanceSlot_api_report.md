# Rhapsody API Validation: IRPInstanceSlot

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPInstanceSlot` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_instance_slot.py`)
- Members: Python `4`, Java `5`, pywin32 `4`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `0` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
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
| — | — | — | — | — |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (4) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_element_value() -> addElementValue | addElementValue (method) | addElementValue (method) | MATCH | — |
| add_string_value() -> addStringValue | addStringValue (method) | addStringValue (method) | MATCH | — |
| slot_property (property) -> slotProperty | getSlotProperty (method); setSlotProperty (method) | slotProperty (property) | MATCH | — |
| values (property) -> values | getValues (method) | values (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
