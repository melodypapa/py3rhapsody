# Rhapsody API Validation: IRPTag

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPTag` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_tag.py`)
- Members: Python `6`, Java `9`, pywin32 `6`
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
<summary>Correct items (6) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| base (property) -> base | getBase (method) | base (property) | MATCH | — |
| from_profile (property) -> fromProfile | getFromProfile (method) | fromProfile (property) | MATCH | — |
| multiplicity (property) -> multiplicity | getMultiplicity (method); setMultiplicity (method) | multiplicity (property) | MATCH | — |
| set_tag_context_value() -> setTagContextValue | setTagContextValue (method) | setTagContextValue (method) | MATCH | — |
| tag_meta_class (property) -> tagMetaClass | getTagMetaClass (method); setTagMetaClass (method) | tagMetaClass (property) | MATCH | — |
| value (property) -> value | getValue (method); setValue (method) | value (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
