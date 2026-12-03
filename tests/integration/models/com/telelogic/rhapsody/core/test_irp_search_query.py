"""Integration tests for IRPSearchQuery with live Rhapsody COM API."""

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery


@pytest.mark.integration
class TestIRPSearchQueryIntegration:
    """Integration tests for IRPSearchQuery with real Rhapsody COM API."""

    @staticmethod
    def _query(rhapsody_app: RhapsodyApplication) -> IRPSearchQuery:
        query = rhapsody_app.get_search_manager().create_search_query()
        assert isinstance(query, IRPSearchQuery)
        return query

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)

        # 2026-11-30: live dispatch reports its Java interface name.
        assert query.interface_name == "IRPSearchQuery"

    def test_search_text(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)

        query.search_text = "IntegrationSearch"
        assert query.search_text == "IntegrationSearch"

    def test_match_case(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)

        query.match_case = 1
        assert query.match_case == 1

    def test_include_descendants(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)

        query.include_descendants = 1
        assert query.include_descendants == 1

    def test_filter_sub_queries_operator(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.filter_sub_queries_operator = "And"  # JavaDoc SubQueriesOperator.AND
        assert query.filter_sub_queries_operator == "And"

    def test_filter_tag_local_only(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.filter_tag_local_only = 1
        assert query.filter_tag_local_only == 1

    def test_filter_units_only(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.filter_units_only = 1
        assert query.filter_units_only == 1

    def test_filter_unresolved_kind(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.filter_unresolved_kind = "Show unresolved"  # JavaDoc UnresolvedKind.SHOW_UNRESOLVED
        assert query.filter_unresolved_kind == "Show unresolved"

    def test_match_specified_criteria(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.match_specified_criteria = 1
        assert query.match_specified_criteria == 1

    def test_match_whole_word(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.match_whole_word = 1
        assert query.match_whole_word == 1

    def test_search_find_as_option(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.search_find_as_option = "1"  # JavaDoc SearchFindAsEnum.RP_SEARCH_WILDCARD
        assert query.search_find_as_option == "1"

    def test_view_include_model_elements(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.view_include_model_elements = 1
        assert query.view_include_model_elements == 1

    def test_views_to_search(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)
        query.views_to_search = "All"
        assert query.views_to_search == "All"

    def test_add_filter_element_type(self, rhapsody_app: RhapsodyApplication) -> None:
        query = self._query(rhapsody_app)

        query.add_filter_element_type("Class")
        types = query.get_filter_element_types()
        assert isinstance(types, IRPCollection)
        assert types.count >= 1

    def test_add_diagram_to_views_list(self, rhapsody_app: RhapsodyApplication, test_project: IRPProject) -> None:
        package: IRPPackage = test_project.add_package("SearchQueryViews")
        try:
            diagram = IRPDiagram(package.add_object_model_diagram("QueryDiagram")._com)
            query = self._query(rhapsody_app)

            index = query.add_diagram_to_views_list(diagram)
            assert isinstance(index, int)
            assert query.get_view_count() >= 1
        finally:
            package.delete_from_project()
