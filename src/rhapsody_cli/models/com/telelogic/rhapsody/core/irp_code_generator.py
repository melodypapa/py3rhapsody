"""IRPCodeGenerator wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPCodeGenerator(IRPModelElement):
    """Wraps ``IRPCodeGenerator``."""

    # IRPCodeGenerator method parity checklist:
    # [x] get_code_annotations           [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_generated_file_names        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPCodeGenerator methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this code generator.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenerator::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def get_code_annotations(self, element: IRPModelElement, b_spec_file: int) -> IRPCollection:
        """Returns code annotations for the given model element.

        Args:
            element: The model element to get code annotations for.
            b_spec_file: Whether to include specification file annotations.

        Returns:
            IRPCollection: A collection of code annotations for the element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenerator::getCodeAnnotations(com.telelogic.rhapsody.core.IRPModelElement element, int bSpecFile)
        """
        return IRPCollection(self.call_com(lambda: self._com.getCodeAnnotations(element._com, b_spec_file)))

    def get_generated_file_names(self, element: IRPModelElement) -> IRPCollection:
        """Returns the generated file names for the given model element.

        Args:
            element: The model element to get generated file names for.

        Returns:
            IRPCollection: A collection of generated file names for the element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPCodeGenerator::getGeneratedFileNames(com.telelogic.rhapsody.core.IRPModelElement element)
        """
        return IRPCollection(self.call_com(lambda: self._com.getGeneratedFileNames(element._com)))
