.. _rhapsody-java-interface-IRPConstraint:

IRPConstraint
=============

The IRPConstraint interface represents a constraint element.

- **Java interface:** IRPConstraint
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** The IRPConstraint interface represents a constraint element; getConstraintsByMe returns all model elements affected by it.
- **Python wrapper:** IRPConstraint
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPConstraint``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_constraint``

API reference
-------------

Wraps ``IRPConstraint``, a constraint element. It extends ``IRPAnnotation``
and inherits its anchor operations. JavaDoc defines ``constraints_by_me`` as
all model elements affected by this constraint; the populated relationship is
created with ``add_anchor``.

.. automethod:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_constraint.IRPConstraint.add_anchor

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_constraint.IRPConstraint.anchored_by_me

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_constraint.IRPConstraint.constraints_by_me
