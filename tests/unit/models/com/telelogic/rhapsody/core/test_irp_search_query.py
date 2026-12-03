"""Unit tests for IRPSearchQuery (fake COM only)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPSearchQuery:
    def test_interface_name_reads_com_property(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"interfaceName": "IRPSearchQuery"})
        assert IRPSearchQuery(fake).interface_name == "IRPSearchQuery"

    def test_add_diagram_to_views_list_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.AddDiagramToViewsList.return_value = 3
        arg_view = make_fake_element("X")
        result = IRPSearchQuery(fake).add_diagram_to_views_list(IRPModelElement.wrap(arg_view))  # type: ignore[arg-type]
        fake.AddDiagramToViewsList.assert_called_once_with(arg_view)
        assert result is not None

    def test_add_filter_element_type_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).add_filter_element_type("x")
        fake.AddFilterElementType.assert_called_once_with("x")

    def test_add_filter_search_in_field_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).add_filter_search_in_field("x")
        fake.AddFilterSearchInField.assert_called_once_with("x")

    def test_add_filter_stereotype_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        arg_stereotype = make_fake_element("X")
        IRPSearchQuery(fake).add_filter_stereotype(IRPModelElement.wrap(arg_stereotype))  # type: ignore[arg-type]
        fake.AddFilterStereotype.assert_called_once_with(arg_stereotype)

    def test_add_filter_sub_query_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        arg_sub_query = make_fake_element("X")
        IRPSearchQuery(fake).add_filter_sub_query(IRPModelElement.wrap(arg_sub_query), 1)  # type: ignore[arg-type]
        fake.AddFilterSubQuery.assert_called_once_with(arg_sub_query, 1)

    def test_add_matrix_to_views_list_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.AddMatrixToViewsList.return_value = 3
        arg_view = make_fake_element("X")
        result = IRPSearchQuery(fake).add_matrix_to_views_list(IRPModelElement.wrap(arg_view))  # type: ignore[arg-type]
        fake.AddMatrixToViewsList.assert_called_once_with(arg_view)
        assert result is not None

    def test_add_search_scope_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        arg_scope_element = make_fake_element("X")
        IRPSearchQuery(fake).add_search_scope(IRPModelElement.wrap(arg_scope_element))  # type: ignore[arg-type]
        fake.AddSearchScope.assert_called_once_with(arg_scope_element)

    def test_add_table_to_views_list_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.AddTableToViewsList.return_value = 3
        arg_view = make_fake_element("X")
        result = IRPSearchQuery(fake).add_table_to_views_list(IRPModelElement.wrap(arg_view))  # type: ignore[arg-type]
        fake.AddTableToViewsList.assert_called_once_with(arg_view)
        assert result is not None

    def test_get_filter_element_types_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterElementTypes.return_value = make_fake_collection([make_fake_element("X", properties={"name": "y"})])
        result = IRPSearchQuery(fake).get_filter_element_types()
        fake.GetFilterElementTypes.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_include_referenced_elements_in_search_results_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceIncludeReferencedElementsInSearchResults.return_value = 3
        result = IRPSearchQuery(fake).get_filter_reference_include_referenced_elements_in_search_results()
        fake.GetFilterReferenceIncludeReferencedElementsInSearchResults.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_name_of_referenced_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceNameOfReferencedElements.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_reference_name_of_referenced_elements()
        fake.GetFilterReferenceNameOfReferencedElements.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_number_of_references_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceNumberOfReferences.return_value = 3
        result = IRPSearchQuery(fake).get_filter_reference_number_of_references()
        fake.GetFilterReferenceNumberOfReferences.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_quantity_operator_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceQuantityOperator.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_reference_quantity_operator()
        fake.GetFilterReferenceQuantityOperator.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_relation_kind_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceRelationKind.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_reference_relation_kind()
        fake.GetFilterReferenceRelationKind.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_stereotype_of_referenced_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceStereotypeOfReferencedElements.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_reference_stereotype_of_referenced_elements()
        fake.GetFilterReferenceStereotypeOfReferencedElements.assert_called_once_with()
        assert result is not None

    def test_get_filter_reference_type_of_referenced_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterReferenceTypeOfReferencedElements.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_reference_type_of_referenced_elements()
        fake.GetFilterReferenceTypeOfReferencedElements.assert_called_once_with()
        assert result is not None

    def test_get_filter_search_in_fields_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterSearchInFields.return_value = make_fake_collection([make_fake_element("X", properties={"name": "y"})])
        result = IRPSearchQuery(fake).get_filter_search_in_fields()
        fake.GetFilterSearchInFields.assert_called_once_with()
        assert result is not None

    def test_get_filter_stereotypes_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterStereotypes.return_value = make_fake_collection([make_fake_element("X", properties={"name": "y"})])
        result = IRPSearchQuery(fake).get_filter_stereotypes()
        fake.GetFilterStereotypes.assert_called_once_with()
        assert result is not None

    def test_get_filter_sub_queries_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterSubQueries.return_value = make_fake_collection([make_fake_element("X", properties={"name": "y"})])
        result = IRPSearchQuery(fake).get_filter_sub_queries()
        fake.GetFilterSubQueries.assert_called_once_with()
        assert result is not None

    def test_get_filter_sub_query_use_with_not_operator_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterSubQueryUseWithNotOperator.return_value = 3
        arg_sub_query = make_fake_element("X")
        result = IRPSearchQuery(fake).get_filter_sub_query_use_with_not_operator(IRPModelElement.wrap(arg_sub_query))  # type: ignore[arg-type]
        fake.GetFilterSubQueryUseWithNotOperator.assert_called_once_with(arg_sub_query)
        assert result is not None

    def test_get_filter_tag_find_as_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterTagFindAs.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_tag_find_as()
        fake.GetFilterTagFindAs.assert_called_once_with()
        assert result is not None

    def test_get_filter_tag_match_case_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterTagMatchCase.return_value = 3
        result = IRPSearchQuery(fake).get_filter_tag_match_case()
        fake.GetFilterTagMatchCase.assert_called_once_with()
        assert result is not None

    def test_get_filter_tag_match_whole_word_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterTagMatchWholeWord.return_value = 3
        result = IRPSearchQuery(fake).get_filter_tag_match_whole_word()
        fake.GetFilterTagMatchWholeWord.assert_called_once_with()
        assert result is not None

    def test_get_filter_tag_name_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterTagName.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_tag_name()
        fake.GetFilterTagName.assert_called_once_with()
        assert result is not None

    def test_get_filter_tag_value_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetFilterTagValue.return_value = "value"
        result = IRPSearchQuery(fake).get_filter_tag_value()
        fake.GetFilterTagValue.assert_called_once_with()
        assert result is not None

    def test_get_search_scope_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetSearchScopeElements.return_value = make_fake_collection([make_fake_element("X", properties={"name": "y"})])
        result = IRPSearchQuery(fake).get_search_scope_elements()
        fake.GetSearchScopeElements.assert_called_once_with()
        assert result is not None

    def test_get_view_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        result = IRPSearchQuery(fake).get_view(1)
        fake.GetView.assert_called_once_with(1)
        assert result is not None

    def test_get_view_count_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.GetViewCount.return_value = 3
        result = IRPSearchQuery(fake).get_view_count()
        fake.GetViewCount.assert_called_once_with()
        assert result is not None

    def test_load_from_query_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        arg_query = make_fake_element("X")
        IRPSearchQuery(fake).load_from_query(IRPModelElement.wrap(arg_query))  # type: ignore[arg-type]
        fake.LoadFromQuery.assert_called_once_with(arg_query)

    def test_remove_filter_element_types_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_element_types()
        fake.RemoveFilterElementTypes.assert_called_once_with()

    def test_remove_filter_references_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_references()
        fake.RemoveFilterReferences.assert_called_once_with()

    def test_remove_filter_search_in_fields_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_search_in_fields()
        fake.RemoveFilterSearchInFields.assert_called_once_with()

    def test_remove_filter_stereotypes_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_stereotypes()
        fake.RemoveFilterStereotypes.assert_called_once_with()

    def test_remove_filter_sub_queries_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_sub_queries()
        fake.RemoveFilterSubQueries.assert_called_once_with()

    def test_remove_filter_sub_query_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.RemoveFilterSubQuery.return_value = 3
        arg_sub_query = make_fake_element("X")
        result = IRPSearchQuery(fake).remove_filter_sub_query(IRPModelElement.wrap(arg_sub_query))  # type: ignore[arg-type]
        fake.RemoveFilterSubQuery.assert_called_once_with(arg_sub_query)
        assert result is not None

    def test_remove_filter_tag_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_filter_tag()
        fake.RemoveFilterTag.assert_called_once_with()

    def test_remove_search_scope_element_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.RemoveSearchScopeElement.return_value = 3
        arg_scope_element = make_fake_element("X")
        result = IRPSearchQuery(fake).remove_search_scope_element(IRPModelElement.wrap(arg_scope_element))  # type: ignore[arg-type]
        fake.RemoveSearchScopeElement.assert_called_once_with(arg_scope_element)
        assert result is not None

    def test_remove_view_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).remove_view(1)
        fake.RemoveView.assert_called_once_with(1)

    def test_reset_search_scope_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).reset_search_scope()
        fake.ResetSearchScope.assert_called_once_with()

    def test_save_as_query_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        fake.SaveAsQuery.return_value = None
        arg_query_owner = make_fake_element("X")
        result = IRPSearchQuery(fake).save_as_query(IRPModelElement.wrap(arg_query_owner))  # type: ignore[arg-type]
        fake.SaveAsQuery.assert_called_once_with(arg_query_owner)
        assert result is not None

    def test_set_filter_reference_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).set_filter_reference("x", 1, "x", "x", "x", "x", 1)
        fake.SetFilterReference.assert_called_once_with("x", 1, "x", "x", "x", "x", 1)

    def test_set_filter_tag_binding(self) -> None:
        fake = make_fake_element("SearchQuery")
        IRPSearchQuery(fake).set_filter_tag("x", "x", 1, 1, "x")
        fake.SetFilterTag.assert_called_once_with("x", "x", 1, 1, "x")

    def test_get_filter_sub_queries_operator_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"filterSubQueriesOperator": "value"})
        assert IRPSearchQuery(fake).filter_sub_queries_operator == "value"

    def test_get_filter_tag_local_only_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"FilterTagLocalOnly": 3})
        assert IRPSearchQuery(fake).filter_tag_local_only == 3

    def test_get_filter_units_only_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"filterUnitsOnly": 3})
        assert IRPSearchQuery(fake).filter_units_only == 3

    def test_get_filter_unresolved_kind_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"filterUnresolvedKind": "value"})
        assert IRPSearchQuery(fake).filter_unresolved_kind == "value"

    def test_get_include_descendants_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"includeDescendants": 3})
        assert IRPSearchQuery(fake).include_descendants == 3

    def test_get_match_case_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"matchCase": 3})
        assert IRPSearchQuery(fake).match_case == 3

    def test_get_match_specified_criteria_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"MatchSpecifiedCriteria": 3})
        assert IRPSearchQuery(fake).match_specified_criteria == 3

    def test_get_match_whole_word_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"matchWholeWord": 3})
        assert IRPSearchQuery(fake).match_whole_word == 3

    def test_get_search_find_as_option_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"searchFindAsOption": "value"})
        assert IRPSearchQuery(fake).search_find_as_option == "value"

    def test_get_search_scope_object_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"searchScopeObject": make_fake_element("X")})
        wrapped = make_fake_element("X")
        fake = make_fake_element("SearchQuery", properties={"searchScopeObject": wrapped})
        result = IRPSearchQuery(fake).search_scope_object
        assert isinstance(result, IRPModelElement)
        assert result._com == wrapped

    def test_get_search_text_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"searchText": "value"})
        assert IRPSearchQuery(fake).search_text == "value"

    def test_get_view_include_model_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"viewIncludeModelElements": 3})
        assert IRPSearchQuery(fake).view_include_model_elements == 3

    def test_get_views_to_search_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={"ViewsToSearch": "value"})
        assert IRPSearchQuery(fake).views_to_search == "value"

    def test_set_filter_sub_queries_operator_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).filter_sub_queries_operator = 0  # type: ignore[assignment]
        assert fake.filterSubQueriesOperator == 0

    def test_set_filter_tag_local_only_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).filter_tag_local_only = 0
        assert fake.FilterTagLocalOnly == 0

    def test_set_filter_units_only_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).filter_units_only = 0
        assert fake.filterUnitsOnly == 0

    def test_set_filter_unresolved_kind_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).filter_unresolved_kind = 0  # type: ignore[assignment]
        assert fake.filterUnresolvedKind == 0

    def test_set_include_descendants_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).include_descendants = 0
        assert fake.includeDescendants == 0

    def test_set_match_case_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).match_case = 0
        assert fake.matchCase == 0

    def test_set_match_specified_criteria_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).match_specified_criteria = 0
        assert fake.MatchSpecifiedCriteria == 0

    def test_set_match_whole_word_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).match_whole_word = 0
        assert fake.matchWholeWord == 0

    def test_set_search_find_as_option_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).search_find_as_option = 0  # type: ignore[assignment]
        assert fake.searchFindAsOption == 0

    def test_set_search_scope_object_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).search_scope_object = 0  # type: ignore[assignment]
        assert fake.searchScopeObject == 0

    def test_set_search_text_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).search_text = 0  # type: ignore[assignment]
        assert fake.searchText == 0

    def test_set_view_include_model_elements_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).view_include_model_elements = 0
        assert fake.viewIncludeModelElements == 0

    def test_set_views_to_search_binding(self) -> None:
        fake = make_fake_element("SearchQuery", properties={})
        IRPSearchQuery(fake).views_to_search = 0  # type: ignore[assignment]
        assert fake.ViewsToSearch == 0
