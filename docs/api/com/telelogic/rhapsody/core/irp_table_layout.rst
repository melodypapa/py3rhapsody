.. _rhapsody-java-interface-IRPTableLayout:

IRPTableLayout
==============

The ``IRPTableLayout`` interface describes the column layout shared by table
and matrix views: columns, their names, properties, types, widths, user-defined
implementation code, and the "from"/"to" element types and queries used by
relation tables.

- **Java interface:** IRPTableLayout
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPTableLayout`` interface exposes the columns, element types, queries, and implementation settings of table and matrix layouts.
- **Python wrapper:** ``IRPTableLayout``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPTableLayout``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout``

API reference
-------------

``IRPTableLayout`` extends ``IRPUnit`` and owns the fifty accessors declared by
the Java interface. Inherited ``IRPUnit`` and ``IRPModelElement`` members are
documented on their own pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.column_count

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.add_column

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.add_column_ex

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_collapse_first_column

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_collapse_first_column

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_context

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_context

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_default_width

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_default_width

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_allow_new

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_allow_new

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_allow_select

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_allow_select

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_cell_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_cell_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_display_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_display_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_getter_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_getter_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_imports

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_imports

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_picker_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_picker_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_implementation_setter_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_implementation_setter_code

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_name

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_name

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_property

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_column_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_column_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_columns

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_from_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_from_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_from_element_types_query_to_use

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_from_element_types_query_to_use

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_from_element_types_use_query_or_elements_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_from_element_types_use_query_or_elements_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_relation_table

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_relation_table

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_result_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_to_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_to_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_to_element_types_query_to_use

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_to_element_types_query_to_use

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.get_to_element_types_use_query_or_elements_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.set_to_element_types_use_query_or_elements_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout.IRPTableLayout.remove_column
