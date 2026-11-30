"""Unit tests for IRPPlugInWindow."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_plug_in_window import IRPPlugInWindow
from tests.unit.models.fakes import make_fake_element


class TestIRPPlugInWindow:

    def test_get_interface_name_binding(self) -> None:
        fake = make_fake_element("X", properties={"interfaceName": "v"})
        assert IRPPlugInWindow(fake).interface_name == "v"

    def test_destroy_window_binding(self) -> None:
        fake = make_fake_element("X")
        IRPPlugInWindow(fake).destroy_window()
        fake.DestroyWindow.assert_called_once_with()

    def test_get_docking_binding(self) -> None:
        fake = make_fake_element("X")
        fake.GetDocking.return_value = 1
        result = IRPPlugInWindow(fake).get_docking()
        assert result is not None
        fake.GetDocking.assert_called_once_with()

    def test_get_pos_string_binding(self) -> None:
        fake = make_fake_element("X")
        fake.GetPosString.return_value = "v"
        result = IRPPlugInWindow(fake).get_pos_string()
        assert result is not None
        fake.GetPosString.assert_called_once_with()

    def test_get_window_handle_binding(self) -> None:
        fake = make_fake_element("X")
        fake.GetWindowHandle.return_value = 1
        result = IRPPlugInWindow(fake).get_window_handle()
        assert result is not None
        fake.GetWindowHandle.assert_called_once_with()

    def test_set_docking_binding(self) -> None:
        fake = make_fake_element("X")
        IRPPlugInWindow(fake).set_docking(1)
        fake.SetDocking.assert_called_once_with(1)

    def test_set_pos_string_binding(self) -> None:
        fake = make_fake_element("X")
        IRPPlugInWindow(fake).set_pos_string("x")
        fake.SetPosString.assert_called_once_with("x")

    def test_set_title_binding(self) -> None:
        fake = make_fake_element("X")
        IRPPlugInWindow(fake).set_title("x")
        fake.SetTitle.assert_called_once_with("x")

    def test_show_window_binding(self) -> None:
        fake = make_fake_element("X")
        IRPPlugInWindow(fake).show_window(1)
        fake.ShowWindow.assert_called_once_with(1)
