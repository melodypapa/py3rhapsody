"""Unit tests for IRPSearchResult."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_result import IRPSearchResult
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPSearchResult:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("SearchResult", properties={"interfaceName": "IRPSearchResult"})
        assert IRPSearchResult(fake).interface_name == "IRPSearchResult"

    def test_matched_field_binding(self) -> None:
        fake = make_fake_element("SearchResult", properties={"matchedField": "Name"})
        assert IRPSearchResult(fake).matched_field == "Name"

    def test_matched_fields_binding(self) -> None:
        fake = make_fake_element("SearchResult", properties={"matchedFields": make_fake_collection([make_fake_element("X")])})
        result = IRPSearchResult(fake).matched_fields
        assert isinstance(result, IRPCollection)

    def test_matched_object_binding(self) -> None:
        fake = make_fake_element("SearchResult", properties={"matchedObject": make_fake_element("X")})
        assert IRPSearchResult(fake).matched_object is not None

    def test_name_binding(self) -> None:
        fake = make_fake_element("SearchResult", properties={"name": "Result"})
        assert IRPSearchResult(fake).name == "Result"
