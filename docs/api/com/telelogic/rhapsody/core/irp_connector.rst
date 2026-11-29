.. _rhapsody-java-interface-IRPConnector:

IRPConnector
============

The ``IRPConnector`` interface represents a connector element in a statechart:
condition, history, join, fork, junction, termination, and pin connectors.

- **Java interface:** IRPConnector
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPConnector`` interface represents connector elements in a statechart and extends ``IRPStateVertex``.
- **Python wrapper:** ``IRPConnector``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPConnector``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector``

API reference
-------------

``IRPConnector`` extends ``IRPStateVertex`` and owns the connector-type
property, transition/edge navigation, swimlane and owning-state access, and the
connector-type predicates declared by the Java interface. Inherited
``IRPStateVertex`` and ``IRPModelElement`` members are documented on their own
pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.connector_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.create_default_transition

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.get_derived_in_edges

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.get_derived_out_edge

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.get_its_swimlane

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.set_its_swimlane

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.get_of_state

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.set_of_state

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_condition_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_diagram_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_fork_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_history_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_join_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_junction_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_stub_connector

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector.IRPConnector.is_termination_connector
