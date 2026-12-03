from typing import TYPE_CHECKING

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_round_trip import IRPRoundTrip
from tests.unit.models.fakes import make_fake_collection, make_fake_element

if TYPE_CHECKING:
    pass


class TestRPRoundTrip:
    def test_roundtrip_file_delegates_to_com(self) -> None:
        fake = make_fake_element("RoundTrip")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.roundtripFile.return_value = make_fake_collection([inner])
        obj = IRPRoundTrip(fake)
        result = obj.roundtrip_file("x", 1)
        fake.roundtripFile.assert_called_once_with("x", 1)
        assert isinstance(result, IRPCollection)
        assert len(result) == 1
