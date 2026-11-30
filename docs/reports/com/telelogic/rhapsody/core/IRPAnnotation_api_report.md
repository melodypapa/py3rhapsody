# Rhapsody API Validation: IRPAnnotation

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPAnnotation` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_annotation.py`)
- Members: Python `7`, Java `10`, pywin32 `7`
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
<summary>Correct items (7) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_anchor() -> addAnchor | addAnchor (method) | addAnchor (method) | MATCH | — |
| anchored_by_me (property) -> anchoredByMe | getAnchoredByMe (method) | anchoredByMe (property) | MATCH | — |
| body (property) -> body | getBody (method); setBody (method) | body (property) | MATCH | — |
| is_specification_rtf() -> isSpecificationRTF | isSpecificationRTF (method) | isSpecificationRTF (method) | MATCH | — |
| remove_anchor() -> removeAnchor | removeAnchor (method) | removeAnchor (method) | MATCH | — |
| specification (property) -> specification | getSpecification (method); setSpecification (method) | specification (property) | MATCH | — |
| specification_rtf (property) -> specificationRTF | getSpecificationRTF (method); setSpecificationRTF (method) | specificationRTF (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
