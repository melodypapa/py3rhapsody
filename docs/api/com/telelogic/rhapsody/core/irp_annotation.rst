.. _rhapsody-java-interface-IRPAnnotation:

IRPAnnotation
=============

The ``IRPAnnotation`` interface is the base for free-text annotation elements, such as requirements and notes, that can be anchored to other model elements.

- **Java interface:** IRPAnnotation
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPAnnotation`` interface is the base interface for free-text annotation elements that can be anchored to other model elements.
- **Python wrapper:** ``IRPAnnotation``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPAnnotation``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation``

API reference
-------------

``IRPAnnotation`` wraps annotation text and anchor relationships. Python methods use snake_case; catalog properties are exposed as Python properties, with setters only for the writable members.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.add_anchor

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.anchored_by_me

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.body

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.specification

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.specification_rtf

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.is_specification_rtf

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation.IRPAnnotation.remove_anchor
