.. _rhapsody-java-interface-IRPState:

IRPState
========

The ``IRPState`` interface represents a state in a statechart and extends ``IRPStateVertex``. Create states through ``IRPState.add_state`` on a statechart's root state, obtained from ``IRPStatechart.root_state``.

- **Java interface:** IRPState
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPState`` interface represents states in a statechart.
- **Python wrapper:** ``IRPState``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPState``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state``

API reference
-------------

``IRPState`` wraps state behavior, actions, transitions, and nested structure. Python methods use snake_case; catalog properties are exposed as Python properties, with setters only for the writable members.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_activity_final

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_connector

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_internal_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_state

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_static_reaction

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.add_termination_state

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.create_default_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.create_nested_statechart

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.create_sub_statechart

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.default_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.delete_connector

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.delete_internal_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.delete_static_reaction

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.entry_action

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.exit_action

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_full_name_in_statechart

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_inherits_from

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_internal_transitions

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_overridden

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_reference_activity

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.its_statechart

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.its_swimlane

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_logical_states

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.nested_statechart

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.reference_to_activity

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_send_action

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.state_type

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_static_reactions

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.sub_state_vertices

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_sub_states

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_the_entry_action

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.get_the_exit_action

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_and

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_compound

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_leaf

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_root

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.is_send_action_state

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.override_inheritance

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.reset_entry_action_inheritance

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.reset_exit_action_inheritance

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.set_internal_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.set_static_reaction

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state.IRPState.unoverride_inheritance
