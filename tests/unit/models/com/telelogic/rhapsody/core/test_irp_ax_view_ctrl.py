"""Unit tests for IRPAXViewCtrl."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_ax_view_ctrl import IRPAXViewCtrl
from tests.unit.models.fakes import make_fake_element


class TestIRPAXViewCtrl:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("AXViewCtrl", properties={"interfaceName": "IRPAXViewCtrl"})
        assert IRPAXViewCtrl(fake).interface_name == "IRPAXViewCtrl"

    def test_do_command_binding(self) -> None:
        fake = make_fake_element("AXViewCtrl")
        assert IRPAXViewCtrl(fake).do_command(1) is None  # type: ignore[func-returns-value]
        fake.DoCommand.assert_called_once_with(1)

    def test_execute_command_binding(self) -> None:
        fake = make_fake_element("AXViewCtrl")
        init = make_fake_element("Collection")
        result = make_fake_element("Collection")
        assert IRPAXViewCtrl(fake).execute_command("cmd", init, result) is None  # type: ignore[func-returns-value]
        fake.ExecuteCommand.assert_called_once_with("cmd", init._com, result._com)
