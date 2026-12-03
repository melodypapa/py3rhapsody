"""Integration tests for IRPSearchManager with live Rhapsody COM API."""

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import IRPSearchManager
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery


@pytest.mark.integration
class TestIRPSearchManagerIntegration:
    """Integration tests for IRPSearchManager with real Rhapsody COM API."""

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        manager = rhapsody_app.get_search_manager()
        assert isinstance(manager, IRPSearchManager)
        assert manager.interface_name == "IRPSearchManager"

    def test_create_search_query(self, rhapsody_app: RhapsodyApplication) -> None:
        manager = rhapsody_app.get_search_manager()
        query = manager.create_search_query()
        assert isinstance(query, IRPSearchQuery)

    def test_search(self, rhapsody_app: RhapsodyApplication) -> None:
        manager = rhapsody_app.get_search_manager()
        query = manager.create_search_query()
        query.search_text = "IntegrationSearch"
        results = manager.search(query)
        assert isinstance(results, IRPCollection)
