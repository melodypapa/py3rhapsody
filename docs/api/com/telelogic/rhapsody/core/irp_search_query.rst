.. _rhapsody-java-interface-IRPSearchQuery:

IRPSearchQuery
==============

The ``IRPSearchQuery`` interface represents the search criteria objects used
by ``IRPSearchManager`` to carry out searches: search text, filters, scopes,
views to search, and match options.

- **Java interface:** IRPSearchQuery
- **Java package:** ``com.telelogic.rhapsody.core``
- **Python wrapper:** ``IRPSearchQuery``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPSearchQuery``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query``

API reference
-------------

``IRPSearchQuery`` extends ``IRPModelElement``; inherited members are
documented on their own page.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.interface_name

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_diagram_to_views_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_filter_element_type

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_filter_search_in_field

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_filter_stereotype

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_filter_sub_query

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_matrix_to_views_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_search_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.add_table_to_views_list

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_include_referenced_elements_in_search_results

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_name_of_referenced_elements

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_number_of_references

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_quantity_operator

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_relation_kind

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_stereotype_of_referenced_elements

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_reference_type_of_referenced_elements

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_search_in_fields

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_stereotypes

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_sub_queries

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_sub_query_use_with_not_operator

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_tag_find_as

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_tag_match_case

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_tag_match_whole_word

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_tag_name

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_filter_tag_value

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_search_scope_elements

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_view

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.get_view_count

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.load_from_query

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_element_types

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_references

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_search_in_fields

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_stereotypes

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_sub_queries

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_sub_query

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_filter_tag

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_search_scope_element

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.remove_view

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.reset_search_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.save_as_query

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.set_filter_reference

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.set_filter_tag

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.filter_sub_queries_operator

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.filter_tag_local_only

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.filter_units_only

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.filter_unresolved_kind

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.include_descendants

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.match_case

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.match_specified_criteria

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.match_whole_word

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.search_find_as_option

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.search_scope_object

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.search_text

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.view_include_model_elements

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query.IRPSearchQuery.views_to_search
