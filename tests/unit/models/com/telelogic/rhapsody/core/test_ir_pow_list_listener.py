"""Unit tests for IRPowListListener."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.ir_pow_list_listener import IRPowListListener
from tests.unit.models.fakes import make_fake_element


class TestIRPowListListener:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("PowListListener", properties={"interfaceName": "IRPowListListener"})
        assert IRPowListListener(fake).interface_name == "IRPowListListener"

    def test_dbl_click_notify_binding(self) -> None:
        fake = make_fake_element("PowListListener")
        assert IRPowListListener(fake).dbl_click_notify(1, 2, "line") is None  # type: ignore[func-returns-value]
        fake.DblClickNotify.assert_called_once_with(1, 2, "line")

    def test_set_obj_id_binding(self) -> None:
        fake = make_fake_element("PowListListener")
        assert IRPowListListener(fake).set_obj_id("id") is None  # type: ignore[func-returns-value]
        fake.SetObjID.assert_called_once_with("id")
