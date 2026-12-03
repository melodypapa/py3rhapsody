"""IRPowTextListener wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPowTextListener(IRPModelElement):
    """Wraps ``IRPowTextListener``."""

    # IRPowTextListener method parity checklist:
    # [x] dbl_click_notify               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_obj_id                     [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPowTextListener methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this listener.

        Reference:
            com.telelogic.rhapsody.core.IRPowTextListener::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def dbl_click_notify(self, n_line: int, sz_line: str) -> None:
        """Notify on double-click in the text pane.

        Args:
            n_line: The line number of the double-clicked text.
            sz_line: The text content of the double-clicked line.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowTextListener::dblClickNotify(int nLine, java.lang.String szLine)
        """
        self.call_com(lambda: self._com.DblClickNotify(n_line, sz_line))

    def set_obj_id(self, bstr_obj_i_d: str) -> None:
        """Set the object ID.

        Args:
            bstr_obj_i_d: The object ID string to set.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowTextListener::setObjID(java.lang.String bstrObjID)
        """
        self.call_com(lambda: self._com.SetObjID(bstr_obj_i_d))
