"""Unit tests for IRPRoundTrip."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_round_trip import IRPRoundTrip
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPRoundTrip:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("RoundTrip", properties={"interfaceName": "IRPRoundTrip"})
        assert IRPRoundTrip(fake).interface_name == "IRPRoundTrip"

    def test_roundtrip_file_binding(self) -> None:
        fake = make_fake_element("RoundTrip")
        fake.roundtripFile.return_value = make_fake_collection([make_fake_element("X")])
        result = IRPRoundTrip(fake).roundtrip_file("file", 1)
        assert isinstance(result, IRPCollection)
        fake.roundtripFile.assert_called_once_with("file", 1)
