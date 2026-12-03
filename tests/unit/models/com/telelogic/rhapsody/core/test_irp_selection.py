"""Unit tests for IRPSelection."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_selection import IRPSelection
from tests.unit.models.fakes import make_fake_element


class TestIRPSelection:

    def test_get_interface_name_binding(self) -> None:
        fake = make_fake_element("Selection", properties={"interfaceName": "IRPSelection"})
        assert IRPSelection(fake).interface_name == "IRPSelection"

    def test_can_copy_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.canCopy.return_value = 1
        result = IRPSelection(fake).can_copy()
        assert result is not None
        fake.canCopy.assert_called_once_with()

    def test_can_cut_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.canCut.return_value = 1
        result = IRPSelection(fake).can_cut()
        assert result is not None
        fake.canCut.assert_called_once_with()

    def test_can_delete_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.canDelete.return_value = 1
        result = IRPSelection(fake).can_delete()
        assert result is not None
        fake.canDelete.assert_called_once_with()

    def test_can_paste_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.canPaste.return_value = 1
        result = IRPSelection(fake).can_paste()
        assert result is not None
        fake.canPaste.assert_called_once_with()

    def test_copy_selected_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.copySelected.return_value = 1
        result = IRPSelection(fake).copy_selected()
        assert result is not None
        fake.copySelected.assert_called_once_with()

    def test_cut_selected_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.cutSelected.return_value = 1
        result = IRPSelection(fake).cut_selected()
        assert result is not None
        fake.cutSelected.assert_called_once_with()

    def test_delete_selected_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.deleteSelected.return_value = 1
        result = IRPSelection(fake).delete_selected()
        assert result is not None
        fake.deleteSelected.assert_called_once_with()

    def test_paste_selected_binding(self) -> None:
        fake = make_fake_element("Selection")
        fake.pasteSelected.return_value = 1
        result = IRPSelection(fake).paste_selected()
        assert result is not None
        fake.pasteSelected.assert_called_once_with()
