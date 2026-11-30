"""IRPowListListener wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPowListListener(IRPModelElement):
    """Wraps ``IRPowListListener``."""

    # IRPowListListener method parity checklist:
    # [x] dbl_click_notify               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_obj_id                     [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPowListListener methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this listener.

        Reference:
            com.telelogic.rhapsody.core.IRPowListListener::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def dbl_click_notify(self, n_row: int, n_col: int, s_content: str) -> None:
        """Notify on double-click in the list.

        Args:
            n_row: The row index of the double-clicked cell.
            n_col: The column index of the double-clicked cell.
            s_content: The content of the double-clicked cell.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowListListener::dblClickNotify(int nRow, int nCol, java.lang.String sContent)
        """
        self.call_com(lambda: self._com.DblClickNotify(n_row, n_col, s_content))

    def set_obj_id(self, bstr_obj_i_d: str) -> None:
        """Set the object ID.

        Args:
            bstr_obj_i_d: The object ID string to set.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowListListener::setObjID(java.lang.String bstrObjID)
        """
        self.call_com(lambda: self._com.SetObjID(bstr_obj_i_d))
