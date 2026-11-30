.. _rhapsody-java-interface-IRPVariable:

IRPVariable
===========

The IRPVariable interface is the typed base for model elements such as attributes, arguments and tags that carry a type and default value.

- **Java interface:** IRPVariable
- **Java package:** com.telelogic.rhapsody.core
- **JavaDoc description:** getDeclaration returns an on-the-fly type declaration; getDefaultValue returns the default value; getType returns the variable's type; getValueSpecifications returns initial values for multi-valued elements; addElementDefaultValue/addStringDefaultValue add extra default values; setTypeDeclaration reuses a matching existing type
- **Python wrapper:** IRPVariable
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPVariable``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable``

API reference
-------------

Wraps ``IRPVariable``: the base interface for typed elements that carry a type and default value.

.. autoclass:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable
   :members:
   :no-index:

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.add_element_default_value

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.add_string_default_value

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.declaration

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.default_value

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.type

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.value_specifications

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_variable.IRPVariable.set_type_declaration
