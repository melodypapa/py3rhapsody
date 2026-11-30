"""Unit tests for IRPExternalRoundtripInvoker."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_external_roundtrip_invoker import IRPExternalRoundtripInvoker
from tests.unit.models.fakes import make_fake_element


class TestIRPExternalRoundtripInvoker:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("ExternalRoundtripInvoker", properties={"interfaceName": "IRPExternalRoundtripInvoker"})
        assert IRPExternalRoundtripInvoker(fake).interface_name == "IRPExternalRoundtripInvoker"
