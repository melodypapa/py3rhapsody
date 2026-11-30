"""IRPowPaneMgr wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.ir_pow_list_listener import IRPowListListener
from rhapsody_cli.models.com.telelogic.rhapsody.core.ir_pow_text_listener import IRPowTextListener
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPowPaneMgr(IRPModelElement):
    """Wraps ``IRPowPaneMgr``."""

    # IRPowPaneMgr method parity checklist:
    # [x] add_tab_notify                 [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] close_tab_notify               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_ow_list_listener            [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_ow_text_listener            [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPowPaneMgr methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this pane manager.

        Reference:
            com.telelogic.rhapsody.core.IRPowPaneMgr::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def add_tab_notify(self, n_type: int, n_sub_type: int, s_obj_i_d: str, s_title: str) -> None:
        """Notify when a tab is added.

        Args:
            n_type: The type of the tab.
            n_sub_type: The sub-type of the tab.
            s_obj_i_d: The object ID associated with the tab.
            s_title: The title of the tab.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowPaneMgr::addTabNotify(int nType, int nSubType, java.lang.String sObjID, java.lang.String sTitle)
        """
        self.call_com(lambda: self._com.AddTabNotify(n_type, n_sub_type, s_obj_i_d, s_title))

    def close_tab_notify(self, s_obj_i_d: str) -> None:
        """Notify when a tab is closed.

        Args:
            s_obj_i_d: The object ID of the tab being closed.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowPaneMgr::closeTabNotify(java.lang.String sObjID)
        """
        self.call_com(lambda: self._com.CloseTabNotify(s_obj_i_d))

    def get_ow_list_listener(self, s_obj_i_d: str) -> IRPowListListener:
        """Get the list listener for the given object ID.

        Args:
            s_obj_i_d: The object ID to look up.

        Returns:
            The IRPowListListener for the given object ID.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowPaneMgr::getOWListListener(java.lang.String sObjID)
        """
        return IRPowListListener(self.call_com(lambda: self._com.getOWListListener(s_obj_i_d)))

    def get_ow_text_listener(self, s_obj_i_d: str) -> IRPowTextListener:
        """Get the text listener for the given object ID.

        Args:
            s_obj_i_d: The object ID to look up.

        Returns:
            The IRPowTextListener for the given object ID.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPowPaneMgr::getOWTextListener(java.lang.String sObjID)
        """
        return IRPowTextListener(self.call_com(lambda: self._com.getOWTextListener(s_obj_i_d)))
