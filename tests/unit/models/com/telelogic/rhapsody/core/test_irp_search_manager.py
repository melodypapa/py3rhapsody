"""Unit tests for IRPSearchManager."""

import sys
from types import ModuleType
from unittest.mock import Mock, patch

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import IRPSearchManager
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPSearchManager:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("SearchManager", properties={"interfaceName": "IRPSearchManager"})
        assert IRPSearchManager(fake).interface_name == "IRPSearchManager"

    def test_create_search_query_binding(self) -> None:
        fake = make_fake_element("SearchManager")
        fake.CreateSearchQuery.return_value = make_fake_element("SearchQuery")
        result = IRPSearchManager(fake).create_search_query()
        assert isinstance(result, IRPSearchQuery)
        fake.CreateSearchQuery.assert_called_once_with()

    def test_search_binding(self) -> None:
        fake = make_fake_element("SearchManager")
        fake.Search.return_value = make_fake_collection([make_fake_element("X")])
        query = IRPSearchQuery(make_fake_element("SearchQuery"))
        result = IRPSearchManager(fake).search(query)
        assert isinstance(result, IRPCollection)
        fake.Search.assert_called_once_with(query._com)

    def test_search_and_show_results_binding(self) -> None:
        fake = make_fake_element("SearchManager")
        query = IRPSearchQuery(make_fake_element("SearchQuery"))
        IRPSearchManager(fake).search_and_show_results(query)
        fake.SearchAndShowResults.assert_called_once_with(query._com)

    def test_search_async_binding(self) -> None:
        fake = make_fake_element("SearchManager")
        query = IRPSearchQuery(make_fake_element("SearchQuery"))
        IRPSearchManager(fake).search_async(query)
        fake.SearchAsync.assert_called_once_with(query._com)

    def test_cast_helper_returns_plain_object(self) -> None:
        from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import _cast_search_manager_dispatch

        plain = object()
        assert _cast_search_manager_dispatch(plain) is plain

    def test_cast_helper_casts_dispatch(self) -> None:
        fake_module = ModuleType("win32com.client")

        class DispatchBaseClass:  # type: ignore[no-redef, unused-ignore]
            pass

        fake_module.DispatchBaseClass = DispatchBaseClass  # type: ignore[attr-defined]
        casted = object()
        fake_module.CastTo = Mock(return_value=casted)  # type: ignore[attr-defined]
        with patch.dict(sys.modules, {"win32com.client": fake_module}):
            from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import _cast_search_manager_dispatch

            result = _cast_search_manager_dispatch(DispatchBaseClass())
        assert result is casted

    def test_cast_helper_handles_missing_win32com(self) -> None:
        import builtins

        real_import = builtins.__import__

        def fake_import(name: str, *args: object, **kwargs: object) -> object:
            if name == "win32com.client":
                raise ImportError("simulated")
            return real_import(name, *args, **kwargs)  # type: ignore[arg-type]

        from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import _cast_search_manager_dispatch

        plain = object()
        with patch.object(builtins, "__import__", side_effect=fake_import):
            assert _cast_search_manager_dispatch(plain) is plain
