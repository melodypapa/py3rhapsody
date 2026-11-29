.. _rhapsody-java-interface-IRPInstanceSpecification:

IRPInstanceSpecification
========================

An instance specification represents an instance of a classifier.

- **Java interface:** IRPInstanceSpecification
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** The IRPInstanceSpecification interface represents an instance of a classifier.
- **Python wrapper:** IRPInstanceSpecification
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPInstanceSpecification``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification``

API reference
-------------

Wraps ``IRPInstanceSpecification``. The JavaDoc classifier and instance-slot
accessors are exposed by pywin32 as the ``classifier`` and ``instanceSlots``
properties; ``populateSlots`` is a method. ``addInstanceSlot`` and
``isRootInstanceSpecification`` are absent from the pywin32 catalog and raise
``NotImplementedError`` before any COM dispatch.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification.IRPInstanceSpecification.classifier

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification.IRPInstanceSpecification.instance_slots

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification.IRPInstanceSpecification.add_instance_slot

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification.IRPInstanceSpecification.is_root_instance_specification

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification.IRPInstanceSpecification.populate_slots
