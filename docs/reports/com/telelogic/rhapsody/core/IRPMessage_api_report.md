# Rhapsody API Validation: IRPMessage

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPMessage` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_message.py`)
- Members: Python `26`, Java `36`, pywin32 `26`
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
<summary>Correct items (24) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| actual_parameter_list (property) -> actualParameterList; set_actual_parameter_list() -> setActualParameterList | getActualParameterList (method); setActualParameterList (method) | actualParameterList (property); setActualParameterList (method) | MATCH | — |
| add_source_execution_occurrence() -> addSourceExecutionOccurrence | addSourceExecutionOccurrence (method) | addSourceExecutionOccurrence (method) | MATCH | — |
| add_target_execution_occurrence() -> addTargetExecutionOccurrence | addTargetExecutionOccurrence (method) | addTargetExecutionOccurrence (method) | MATCH | — |
| communication_connection (property) -> communicationConnection | getCommunicationConnection (method) | communicationConnection (property) | MATCH | — |
| condition (property) -> condition | getCondition (method) | condition (property) | MATCH | — |
| duration_constraint (property) -> durationConstraint | getDurationConstraint (method); setDurationConstraint (method) | durationConstraint (property) | MATCH | — |
| duration_observation (property) -> durationObservation | getDurationObservation (method); setDurationObservation (method) | durationObservation (property) | MATCH | — |
| flow_port (property) -> flowPort | getFlowPort (method); setFlowPort (method) | flowPort (property) | MATCH | — |
| formal_interface_item (property) -> formalInterfaceItem; set_formal_interface_item() -> setFormalInterfaceItem | getFormalInterfaceItem (method); setFormalInterfaceItem (method) | formalInterfaceItem (property); setFormalInterfaceItem (method) | MATCH | — |
| formal_type (property) -> formalType | getFormalType (method); setFormalType (method) | formalType (property) | MATCH | — |
| get_signature() -> getSignature | getSignature (method) | getSignature (method) | MATCH | — |
| invariant (property) -> invariant | getInvariant (method); setInvariant (method) | invariant (property) | MATCH | — |
| message_type (property) -> messageType | getMessageType (method) | messageType (property) | MATCH | — |
| port (property) -> Port | getPort (method); setPort (method) | Port (property) | MATCH | — |
| reroute() -> reroute | reroute (method) | reroute (method) | MATCH | — |
| return_value (property) -> returnValue | getReturnValue (method); setReturnValue (method) | returnValue (property) | MATCH | — |
| sequence_number (property) -> sequenceNumber | getSequenceNumber (method) | sequenceNumber (property) | MATCH | — |
| source (property) -> source | getSource (method) | source (property) | MATCH | — |
| source_execution_occurrence (property) -> sourceExecutionOccurrence | getSourceExecutionOccurrence (method) | sourceExecutionOccurrence (property) | MATCH | — |
| target (property) -> target | getTarget (method) | target (property) | MATCH | — |
| target_execution_occurrence (property) -> targetExecutionOccurrence | getTargetExecutionOccurrence (method) | targetExecutionOccurrence (property) | MATCH | — |
| time_constraint (property) -> timeConstraint | getTimeConstraint (method); setTimeConstraint (method) | timeConstraint (property) | MATCH | — |
| time_observation (property) -> timeObservation | getTimeObservation (method); setTimeObservation (method) | timeObservation (property) | MATCH | — |
| timer_value (property) -> timerValue | getTimerValue (method); setTimerValue (method) | timerValue (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
