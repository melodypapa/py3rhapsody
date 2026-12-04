"""IRPRhapsodyServer wrapper (canonical Java-interface module)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_application import IRPApplication


class IRPRhapsodyServer(IRPModelElement):
    """Wraps ``IRPRhapsodyServer``."""

    # IRPRhapsodyServer method parity checklist:
    # [x] get_application               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_hidden_application         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] get_uninitialized_application  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] initialize_application        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPRhapsodyServer methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this server.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def get_application(self) -> RhapsodyApplication:
        """Returns the Rhapsody application.

        Returns:
            RhapsodyApplication: The IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getApplication()))

    def get_hidden_application(self) -> RhapsodyApplication:
        """Returns a hidden Rhapsody application instance.

        Returns:
            RhapsodyApplication: The hidden IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getHiddenApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getHiddenApplication()))

    def get_uninitialized_application(self) -> RhapsodyApplication:
        """Returns an uninitialized Rhapsody application instance.

        Returns:
            RhapsodyApplication: The uninitialized IRPApplication instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::getUninitializedApplication()
        """
        return RhapsodyApplication(self.call_com(lambda: self._com.getUninitializedApplication()))

    def initialize_application(self, p_val: IRPApplication) -> None:
        """Initializes the Rhapsody application.

        Args:
            p_val: The IRPApplication instance to initialize.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRhapsodyServer::initializeApplication(com.telelogic.rhapsody.core.IRPApplication pVal)
        """
        self.call_com(lambda: self._com.initializeApplication(p_val._com))
