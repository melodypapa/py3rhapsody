"""Unit tests for IRPowTextListener."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.ir_pow_text_listener import IRPowTextListener
from tests.unit.models.fakes import make_fake_element


class TestIRPowTextListener:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("PowTextListener", properties={"interfaceName": "IRPowTextListener"})
        assert IRPowTextListener(fake).interface_name == "IRPowTextListener"

    def test_dbl_click_notify_binding(self) -> None:
        fake = make_fake_element("PowTextListener")
        assert IRPowTextListener(fake).dbl_click_notify(1, "line") is None  # type: ignore[func-returns-value]
        fake.DblClickNotify.assert_called_once_with(1, "line")

    def test_set_obj_id_binding(self) -> None:
        fake = make_fake_element("PowTextListener")
        assert IRPowTextListener(fake).set_obj_id("id") is None  # type: ignore[func-returns-value]
        fake.SetObjID.assert_called_once_with("id")
