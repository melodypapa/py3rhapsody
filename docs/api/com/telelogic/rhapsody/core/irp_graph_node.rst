.. _rhapsody-java-interface-IRPGraphNode:

IRPGraphNode
============

The ``IRPGraphNode`` interface represents a graphical node in a diagram.

- **Java interface:** IRPGraphNode
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPGraphNode`` interface represents a graphical node; it extends ``IRPGraphElement``.
- **Python wrapper:** ``IRPGraphNode``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGraphNode``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node``

API reference
-------------

``IRPGraphNode`` extends ``IRPGraphElement`` and owns the z-order, port
visibility, and panel-widget members declared by the Java interface. Inherited
``IRPGraphElement`` and ``IRPModelElement`` members are documented on their own
pages.

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.bring_to_front

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.is_panel_widget

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.panel_widget_instance_path

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.hide_all_ports

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.send_to_back

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node.IRPGraphNode.show_all_ports
