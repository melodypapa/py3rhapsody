"""%s wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPIntegrator(IRPModelElement):
    """Wraps ``IRPIntegrator``."""

    # IRPIntegrator method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPIntegrator methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this interface.

        Reference:
            com.telelogic.rhapsody.core.IRPIntegrator::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))
