## SWR_ELEM_00374: IRPMessage Wrapper

**ID:** SWR_ELEM_00374
**Title:** IRPMessage wraps a sequence-diagram message
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPMessage` interface represents a message exchanged between two classifier roles in a sequence diagram. pywin32 exposes most of the JavaDoc accessors as COM properties, so the wrapper surfaces them as Python properties: `actual_parameter_list`, `communication_connection`, `condition`, `duration_constraint`, `duration_observation`, `flow_port`, `formal_interface_item`, `formal_type`, `invariant`, `message_type`, `port`, `return_value`, `sequence_number`, `source`, `source_execution_occurrence`, `target`, `target_execution_occurrence`, `time_constraint`, `time_observation`, and `timer_value`. A setter exists for every JavaDoc setter; `actualParameterList` and `formalInterfaceItem` are read-only COM properties with explicit `setActualParameterList`/`setFormalInterfaceItem` methods, so their write paths stay plain methods. The remaining members (`add_source_execution_occurrence`, `add_target_execution_occurrence`, `get_signature`, `reroute`) are COM methods. The `Port` property keeps its COM spelling because pywin32 does not expose `getPort`/`setPort`. The wrapper registers for the meta class `"Message"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_message.py:IRPMessage` (canonical package; canonical module).
**Last Changed:** 2026-11-29
