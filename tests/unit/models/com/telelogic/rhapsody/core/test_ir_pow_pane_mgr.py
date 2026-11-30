"""Unit tests for IRPowPaneMgr."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPowListListener, IRPowTextListener
from rhapsody_cli.models.com.telelogic.rhapsody.core.ir_pow_pane_mgr import IRPowPaneMgr
from tests.unit.models.fakes import make_fake_element


class TestIRPowPaneMgr:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("PaneMgr", properties={"interfaceName": "IRPowPaneMgr"})
        assert IRPowPaneMgr(fake).interface_name == "IRPowPaneMgr"

    def test_add_tab_notify_binding(self) -> None:
        fake = make_fake_element("PaneMgr")
        IRPowPaneMgr(fake).add_tab_notify(1, 2, "id", "title")
        fake.AddTabNotify.assert_called_once_with(1, 2, "id", "title")

    def test_close_tab_notify_binding(self) -> None:
        fake = make_fake_element("PaneMgr")
        IRPowPaneMgr(fake).close_tab_notify("id")
        fake.CloseTabNotify.assert_called_once_with("id")

    def test_get_ow_list_listener_binding(self) -> None:
        fake = make_fake_element("PaneMgr")
        fake.getOWListListener.return_value = make_fake_element("ListListener")
        result = IRPowPaneMgr(fake).get_ow_list_listener("id")
        assert isinstance(result, IRPowListListener)  # type: ignore[arg-type]
        fake.getOWListListener.assert_called_once_with("id")

    def test_get_ow_text_listener_binding(self) -> None:
        fake = make_fake_element("PaneMgr")
        fake.getOWTextListener.return_value = make_fake_element("TextListener")
        result = IRPowPaneMgr(fake).get_ow_text_listener("id")
        assert isinstance(result, IRPowTextListener)
        fake.getOWTextListener.assert_called_once_with("id")
