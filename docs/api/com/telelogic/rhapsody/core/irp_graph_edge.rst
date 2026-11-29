.. _rhapsody-java-interface-IRPGraphEdge:

IRPGraphEdge
============

The ``IRPGraphEdge`` interface represents a graphical edge that connects two
graph elements in a diagram.

- **Java interface:** IRPGraphEdge
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPGraphEdge`` interface represents a graphical edge; it extends ``IRPGraphElement``.
- **Python wrapper:** ``IRPGraphEdge``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGraphEdge``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge``

API reference
-------------

``IRPGraphEdge`` extends ``IRPGraphElement`` and owns the source/target
properties and the flow-embedding methods declared by the Java interface.
Inherited ``IRPGraphElement`` and ``IRPModelElement`` members are documented on
their own pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge.IRPGraphEdge.source

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge.IRPGraphEdge.target

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge.IRPGraphEdge.embed_flow

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge.IRPGraphEdge.embed_new_flow

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_edge.IRPGraphEdge.get_containing_arrow
