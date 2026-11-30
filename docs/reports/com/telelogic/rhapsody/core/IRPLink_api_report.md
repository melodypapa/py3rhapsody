# Rhapsody API Validation: IRPLink

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPLink` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_link.py`)
- Members: Python `15`, Java `19`, pywin32 `15`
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
<summary>Correct items (14) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| end1_multiplicity (property) -> end1Multiplicity | getEnd1Multiplicity (method); setEnd1Multiplicity (method) | end1Multiplicity (property) | MATCH | — |
| end1_name (property) -> end1Name | getEnd1Name (method); setEnd1Name (method) | end1Name (property) | MATCH | — |
| end2_multiplicity (property) -> end2Multiplicity | getEnd2Multiplicity (method); setEnd2Multiplicity (method) | end2Multiplicity (property) | MATCH | — |
| end2_name (property) -> end2Name | getEnd2Name (method); setEnd2Name (method) | end2Name (property) | MATCH | — |
| from_ (property) -> From | getFrom (method) | From (property) | MATCH | — |
| from_element (property) -> fromElement | getFromElement (method) | fromElement (property) | MATCH | — |
| from_port (property) -> fromPort | getFromPort (method) | fromPort (property) | MATCH | — |
| from_sys_ml_port (property) -> fromSysMLPort | getFromSysMLPort (method) | fromSysMLPort (property) | MATCH | — |
| instantiates (property) -> instantiates; set_instantiates() -> setInstantiates | getInstantiates (method); setInstantiates (method) | instantiates (property); setInstantiates (method) | MATCH | — |
| other (property) -> other | getOther (method) | other (property) | MATCH | — |
| to (property) -> to | getTo (method) | to (property) | MATCH | — |
| to_element (property) -> toElement | getToElement (method) | toElement (property) | MATCH | — |
| to_port (property) -> toPort | getToPort (method) | toPort (property) | MATCH | — |
| to_sys_ml_port (property) -> toSysMLPort | getToSysMLPort (method) | toSysMLPort (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
