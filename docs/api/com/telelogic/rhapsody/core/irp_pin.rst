.. _rhapsody-java-interface-IRPPin:

IRPPin
======

The ``IRPPin`` interface represents an action pin or an activity parameter in
an activity diagram.

- **Java interface:** IRPPin
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPPin`` interface represents action pins and activity parameters; it extends ``IRPConnector``.
- **Python wrapper:** ``IRPPin``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPPin``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_pin``

API reference
-------------

``IRPPin`` extends ``IRPConnector`` and owns the three read/write pin
properties declared by the Java interface. Inherited ``IRPConnector``,
``IRPStateVertex``, and ``IRPModelElement`` members are documented on their own
pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_pin.IRPPin.is_parameter

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_pin.IRPPin.pin_direction

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_pin.IRPPin.pin_type
