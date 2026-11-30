"""IRPRoundTrip wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPRoundTrip(IRPModelElement):
    """Wraps ``IRPRoundTrip``."""

    # IRPRoundTrip method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] roundtrip_file                [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPRoundTrip methods.

    def roundtrip_file(self, filename: str, re_generate_file: int) -> IRPCollection:
        """Roundtrips a file, importing external changes back into the model.

        Args:
            filename: The name of the file to roundtrip.
            re_generate_file: Whether to regenerate the file.

        Returns:
            IRPCollection: A collection of elements affected by the roundtrip.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPRoundTrip::roundtripFile(java.lang.String filename, int reGenerateFile)
        """
        return IRPCollection(self.call_com(lambda: self._com.roundtripFile(filename, re_generate_file)))

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this round-trip helper.

        Reference:
            com.telelogic.rhapsody.core.IRPRoundTrip::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))
