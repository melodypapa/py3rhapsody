.. _rhapsody-java-interface-IRPStateVertex:

IRPStateVertex
==============

The ``IRPStateVertex`` interface represents the characteristics shared by statechart elements such as states, join/fork connectors, and condition connectors. States are represented by ``IRPState``; create states through ``IRPState.add_state`` on a statechart's root state.

- **Java interface:** IRPStateVertex
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPStateVertex`` interface represents the characteristics shared by various statechart elements such as states, join/fork connectors, and condition connectors.
- **Python wrapper:** ``IRPStateVertex``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPStateVertex``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex``

API reference
-------------

``IRPStateVertex`` wraps the behavior shared by statechart vertices. Python methods use snake_case; the catalog ``parent`` property is exposed as a read/write Python property.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.add_flow

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.add_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.delete_transition

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.get_in_transitions

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.get_out_transitions

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex.IRPStateVertex.parent
