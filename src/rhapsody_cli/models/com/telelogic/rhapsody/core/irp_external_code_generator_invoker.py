"""IRPExternalCodeGeneratorInvoker wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_base_external_code_generator_tool import IRPBaseExternalCodeGeneratorTool


class IRPExternalCodeGeneratorInvoker(IRPBaseExternalCodeGeneratorTool):
    """Wraps ``IRPExternalCodeGeneratorInvoker``."""

    # IRPExternalCodeGeneratorInvoker method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] notify_generation_done         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_base_external_code_generator_tool methods (covered by rp_base_external_code_generator_tool checklist)
    # No deprecated IRPExternalCodeGeneratorInvoker methods.

    def notify_generation_done(self) -> None:
        """Notifies that code generation is done.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPExternalCodeGeneratorInvoker::notifyGenerationDone()
        """
        self.call_com(lambda: self._com.notifyGenerationDone())

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this round-trip helper.

        Reference:
            com.telelogic.rhapsody.core.IRPRoundTrip::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

