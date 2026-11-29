.. _rhapsody-java-interface-IRPGraphElement:

IRPGraphElement
===============

The ``IRPGraphElement`` interface describes a graphical element placed on a
diagram: its containing diagram and graphical parent, associated model object,
linked images and image layout, interface name, and graphical properties.

- **Java interface:** IRPGraphElement
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPGraphElement`` interface exposes the diagram, graphical parent, model object, image layout, and property accessors of a graphical element on a diagram.
- **Python wrapper:** ``IRPGraphElement``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGraphElement``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element``

API reference
-------------

``IRPGraphElement`` extends ``IRPModelElement`` and owns the twenty-two
accessors declared by the Java interface. It is the base class of
``IRPGraphNode`` and ``IRPGraphEdge``. Inherited ``IRPModelElement`` members are
documented on their own page.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.associated_image

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.graphical_parent

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.image_layout

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.interface_name

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.model_object

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.selected_image

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.add_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.apply_default_format

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_all_graphical_properties

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_all_properties

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_diagram

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_graphical_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_graphical_property_of_text

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_local_properties

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.get_property_value

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.remove_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.set_graphical_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.set_graphical_property_of_text

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element.IRPGraphElement.set_property_value
