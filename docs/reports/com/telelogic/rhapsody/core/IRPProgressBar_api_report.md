# Rhapsody API Validation: IRPProgressBar

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPProgressBar` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_progress_bar.py`)
- Members: Python `3`, Java `24`, pywin32 `3`
- Deviation items: `11` (actionable `0`, expected binding differences `11`, wrapper backlog `0`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |

## Expected Binding Differences

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | getBarType (method); setBarType (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getCancelButtonTooltip (method); setCancelButtonTooltip (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getCancellable (method); setCancellable (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getMessageText (method); setMessageText (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getPausable (method); setPausable (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getPauseButtonTooltip (method); setPauseButtonTooltip (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getProgressBarID (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getProgressState (method); setProgressState (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getRange (method); setRange (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | removeProgressBar (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |
| — | getTitleText (method); setTitleText (method) | — | JAVA_ONLY_MEMBER | Verify the Java documentation against the installed COM type library. |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (3) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| reset() -> reset | reset (method) | reset (method) | MATCH | — |
| tick() -> tick | getTick (method); tick (method) | tick (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
