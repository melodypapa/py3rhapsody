.. _rhapsody-java-interface-IRPLink:

IRPLink
=======

The ``IRPLink`` interface describes a Rhapsody link between two parts: its
end names and multiplicities, the source and target instances and model
elements, the ports used on each side, the association the link instantiates,
and the opposite link in a bidirectional pair.

- **Java interface:** IRPLink
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPLink`` interface exposes the two ends, source and target instances, model elements, ports, instantiated association, and opposite link of a Rhapsody link.
- **Python wrapper:** ``IRPLink``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPLink``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link``

API reference
-------------

``IRPLink`` extends ``IRPUnit`` and owns the nineteen accessors declared by the
Java interface. Inherited ``IRPUnit`` and ``IRPModelElement`` members are
documented on their own pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.end1_multiplicity

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.end1_name

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.end2_multiplicity

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.end2_name

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.from_

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.from_element

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.from_port

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.from_sys_ml_port

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.instantiates

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.other

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.to

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.to_element

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.to_port

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.to_sys_ml_port

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link.IRPLink.set_instantiates
