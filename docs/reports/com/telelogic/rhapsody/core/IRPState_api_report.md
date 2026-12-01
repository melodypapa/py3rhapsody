# Rhapsody API Validation: IRPState

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPState` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_state.py`)
- Members: Python `43`, Java `48`, pywin32 `42`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `1` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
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
| create_sub_statechart() (no static COM member) | createSubStatechart (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (42) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_activity_final() -> addActivityFinal | addActivityFinal (method) | addActivityFinal (method) | MATCH | — |
| add_connector() -> addConnector | addConnector (method) | addConnector (method) | MATCH | — |
| add_internal_transition() -> addInternalTransition | addInternalTransition (method) | addInternalTransition (method) | MATCH | — |
| add_state() -> addState | addState (method) | addState (method) | MATCH | — |
| add_static_reaction() -> addStaticReaction | addStaticReaction (method) | addStaticReaction (method) | MATCH | — |
| add_termination_state() -> addTerminationState | addTerminationState (method) | addTerminationState (method) | MATCH | — |
| create_default_transition() -> createDefaultTransition | createDefaultTransition (method) | createDefaultTransition (method) | MATCH | — |
| create_nested_statechart() -> createNestedStatechart | createNestedStatechart (method) | createNestedStatechart (method) | MATCH | — |
| default_transition (property) -> defaultTransition | getDefaultTransition (method) | defaultTransition (property) | MATCH | — |
| delete_connector() -> deleteConnector | deleteConnector (method) | deleteConnector (method) | MATCH | — |
| delete_internal_transition() -> deleteInternalTransition | deleteInternalTransition (method) | deleteInternalTransition (method) | MATCH | — |
| delete_static_reaction() -> deleteStaticReaction | deleteStaticReaction (method) | deleteStaticReaction (method) | MATCH | — |
| entry_action (property) -> entryAction | getEntryAction (method); setEntryAction (method) | entryAction (property) | MATCH | — |
| exit_action (property) -> exitAction | getExitAction (method); setExitAction (method) | exitAction (property) | MATCH | — |
| get_full_name_in_statechart() -> getFullNameInStatechart | getFullNameInStatechart (method) | getFullNameInStatechart (method) | MATCH | — |
| get_inherits_from() -> getInheritsFrom | getInheritsFrom (method) | getInheritsFrom (method) | MATCH | — |
| get_internal_transitions() -> getInternalTransitions | getInternalTransitions (method) | getInternalTransitions (method) | MATCH | — |
| get_logical_states() -> getLogicalStates | getLogicalStates (method) | getLogicalStates (method) | MATCH | — |
| get_send_action() -> getSendAction | getSendAction (method) | getSendAction (method) | MATCH | — |
| get_static_reactions() -> getStaticReactions | getStaticReactions (method) | getStaticReactions (method) | MATCH | — |
| get_sub_states() -> getSubStates | getSubStates (method) | getSubStates (method) | MATCH | — |
| get_the_entry_action() -> getTheEntryAction | getTheEntryAction (method) | getTheEntryAction (method) | MATCH | — |
| get_the_exit_action() -> getTheExitAction | getTheExitAction (method) | getTheExitAction (method) | MATCH | — |
| is_and() -> isAnd | isAnd (method) | isAnd (method) | MATCH | — |
| is_compound() -> isCompound | isCompound (method) | isCompound (method) | MATCH | — |
| is_leaf() -> isLeaf | isLeaf (method) | isLeaf (method) | MATCH | — |
| is_overridden (property) -> isOverridden | getIsOverridden (method) | isOverridden (property) | MATCH | — |
| is_reference_activity (property) -> isReferenceActivity | getIsReferenceActivity (method) | isReferenceActivity (property) | MATCH | — |
| is_root() -> isRoot | isRoot (method) | isRoot (method) | MATCH | — |
| is_send_action_state() -> isSendActionState | isSendActionState (method) | isSendActionState (method) | MATCH | — |
| its_statechart (property) -> itsStatechart | getItsStatechart (method) | itsStatechart (property) | MATCH | — |
| its_swimlane (property) -> itsSwimlane | getItsSwimlane (method); setItsSwimlane (method) | itsSwimlane (property) | MATCH | — |
| nested_statechart (property) -> nestedStatechart | getNestedStatechart (method) | nestedStatechart (property) | MATCH | — |
| override_inheritance() -> overrideInheritance | overrideInheritance (method) | overrideInheritance (method) | JAVA_API_NOT_IMPLEMENTED | Java API reports 'Not implemented'; NotImplementedError stub. |
| reference_to_activity (property) -> referenceToActivity | getReferenceToActivity (method); setReferenceToActivity (method) | referenceToActivity (property) | MATCH | — |
| reset_entry_action_inheritance() -> resetEntryActionInheritance | resetEntryActionInheritance (method) | resetEntryActionInheritance (method) | MATCH | — |
| reset_exit_action_inheritance() -> resetExitActionInheritance | resetExitActionInheritance (method) | resetExitActionInheritance (method) | MATCH | — |
| set_internal_transition() -> setInternalTransition | setInternalTransition (method) | setInternalTransition (method) | MATCH | — |
| set_static_reaction() -> setStaticReaction | setStaticReaction (method) | setStaticReaction (method) | MATCH | — |
| state_type (property) -> stateType | getStateType (method); setStateType (method) | stateType (property) | MATCH | — |
| sub_state_vertices (property) -> subStateVertices | getSubStateVertices (method) | subStateVertices (property) | MATCH | — |
| unoverride_inheritance() -> unoverrideInheritance | unoverrideInheritance (method) | unoverrideInheritance (method) | JAVA_API_NOT_IMPLEMENTED | Java API reports 'Not implemented'; NotImplementedError stub. |

</details>

## AI Fix Guidance
No deviations require changes.
