"""IRPProgressBar wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPProgressBar(IRPModelElement):
    """Wraps ``IRPProgressBar``."""

    # IRPProgressBar method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # [x] reset                        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] tick                         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPProgressBar methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this progress bar.

        Reference:
            com.telelogic.rhapsody.core.IRPProgressBar::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def reset(self) -> None:
        """Reset the progress bar.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPProgressBar::reset()
        """
        self.call_com(lambda: self._com.reset())

    def tick(self, amount: int) -> None:
        """Advance the progress bar by a given amount.

        Args:
            amount: The amount to advance the progress bar.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPProgressBar::tick(int amount)
        """
        self.call_com(lambda: self._com.tick(amount))
