.. _rhapsody-java-interface-IRPValueSpecification:

IRPValueSpecification
=====================

The UML concept of a value specification; base interface for context, instance
and literal specifications.

- **Java interface:** IRPValueSpecification
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** The IRPValueSpecification interface represents the UML concept of "value specification" and serves as the base interface for IRPContextSpecification, IRPInstanceValue, and IRPLiteralSpecification.
- **Python wrapper:** IRPValueSpecification
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPValueSpecification``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_value_specification``

API reference
-------------

Wraps ``IRPValueSpecification``. The interface declares no members of its own;
all behavior is inherited from ``IRPModelElement``. Concrete subclasses such as
``IRPInstanceValue`` and ``IRPLiteralSpecification`` expose their stored values.
