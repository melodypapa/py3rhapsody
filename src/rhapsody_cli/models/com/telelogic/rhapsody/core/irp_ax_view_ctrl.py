"""IRPAXViewCtrl wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPAXViewCtrl(IRPModelElement):
    """Wraps ``IRPAXViewCtrl``."""

    # IRPAXViewCtrl method parity checklist:
    # [x] do_command                    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] execute_command               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPAXViewCtrl methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this view controller.

        Reference:
            com.telelogic.rhapsody.core.IRPAXViewCtrl::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def do_command(self, command_i_d: int) -> None:
        """Execute command by command ID.

        Args:
            command_i_d: The ID of the command to execute.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPAXViewCtrl::doCommand(long commandID)
        """
        self.call_com(lambda: self._com.DoCommand(command_i_d))

    def execute_command(self, command_type: str, p_command_initialization: IRPCollection, p_command_result: IRPCollection) -> None:
        """Execute command.

        Args:
            command_type: The type of command to execute.
            p_command_initialization: Collection used for command initialization.
            p_command_result: Collection to receive the command results.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPAXViewCtrl::executeCommand(
                java.lang.String commandType,
                com.telelogic.rhapsody.core.IRPCollection pCommandInitialization,
                com.telelogic.rhapsody.core.IRPCollection pCommandResult)
        """
        self.call_com(lambda: self._com.ExecuteCommand(command_type, p_command_initialization._com, p_command_result._com))
