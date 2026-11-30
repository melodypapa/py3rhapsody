# Rhapsody API Validation: IRPDiagSynthAPI

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPDiagSynthAPI` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diag_synth_api.py`)
- Members: Python `8`, Java `8`, pywin32 `13`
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
<summary>Correct items (8) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_instance() -> AddInstance | addInstance (method) | AddInstance (method); addInstance (method) | MATCH | — |
| add_synth_sd_to_model2() -> AddSynthSDToModel2 | addSynthSDToModel2 (method) | AddSynthSDToModel2 (method); addSynthSDToModel2 (method) | MATCH | — |
| create_sd2() -> CreateSD2 | createSD2 (method) | CreateSD2 (method); createSD2 (method) | MATCH | — |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| receive_message() -> ReceiveMessage | receiveMessage (method) | ReceiveMessage (method); receiveMessage (method) | MATCH | — |
| remove_synth_sd_to_model2() -> RemoveSynthSDToModel2 | removeSynthSDToModel2 (method) | RemoveSynthSDToModel2 (method); removeSynthSDToModel2 (method) | MATCH | — |
| s_d_add_condition_mark() -> SDAddConditionMark | sDAddConditionMark (method) | SDAddConditionMark (method) | MATCH | — |
| send_message() -> SendMessage | sendMessage (method) | SendMessage (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
