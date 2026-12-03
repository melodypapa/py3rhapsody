.. _rhapsody-java-interface-IRPActivityDiagram:

IRPActivityDiagram
==================

The IRPActivityDiagram interface represents activity diagrams in Rhapsody models.

- **Java interface:** IRPActivityDiagram
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** The IRPActivityDiagram interface represents activity diagrams in Rhapsody models.
- **Python wrapper:** IRPActivityDiagram
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPActivityDiagram``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram``

API reference
-------------

Wraps ``IRPActivityDiagram``: represents activity diagrams in a Rhapsody
model. ``get_flowchart`` is a method-shaped COM call backed by ``call_com``;
``decompose_swimlane`` is a JavaDoc-only member absent from the registered
pywin32 interface and raises ``NotImplementedError``. The ``IRPStatechartDiagram``,
``IRPDiagram``, ``IRPModelElement``, and ``IRPUnit`` members are inherited.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram.IRPActivityDiagram.decompose_swimlane

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram.IRPActivityDiagram.get_flowchart
