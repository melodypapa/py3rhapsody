.. _rhapsody-java-interface-IRPTag:

IRPTag
======

The IRPTag interface represents a tag defined locally on a model element or inherited from a profile.

- **Java interface:** IRPTag
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** getBase returns the base tag of a stereotype/profile tag; getFromProfile returns the defining profile; getMultiplicity/setMultiplicity specify the tag multiplicity; getTagMetaClass/setTagMetaClass specify the applicable metaclass; getValue/setValue access the tag value; setTagContextValue binds the value to a specific model element instance
- **Python wrapper:** IRPTag
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPTag``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag``

API reference
-------------

Wraps ``IRPTag``: a tag defined locally or inherited from a profile.

.. autoclass:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag
   :members:
   :no-index:

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.base

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.from_profile

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.multiplicity

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.set_tag_context_value

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.tag_meta_class

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag.IRPTag.value
