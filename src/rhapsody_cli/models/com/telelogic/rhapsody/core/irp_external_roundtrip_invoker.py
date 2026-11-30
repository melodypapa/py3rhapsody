"""IRPExternalRoundtripInvoker wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPExternalRoundtripInvoker(IRPModelElement):
    """Wraps ``IRPExternalRoundtripInvoker``."""

    # IRPExternalRoundtripInvoker method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPExternalRoundtripInvoker methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this invoker.

        Reference:
            com.telelogic.rhapsody.core.IRPExternalRoundtripInvoker::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

