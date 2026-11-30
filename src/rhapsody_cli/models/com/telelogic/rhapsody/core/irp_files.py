"""Files model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, Optional

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPUnit
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage


class IRPASCIIFile(IRPModelElement):
    """Wraps ``IRPASCIIFile``."""

    # IRPASCIIFile method parity checklist:
    # [x] close                        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)  [x] docstring  [x] unit test  [ ] integration test
    # [x] open                         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] write                        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPASCIIFile methods.

    def close(self) -> None:
        """Closes the file.

        Raises:
            RhapsodyRuntimeException: If an error occurs while closing the file.

        Reference:
            com.telelogic.rhapsody.core.IRPASCIIFile::close()
        """
        self.call_com(lambda: self._com.close())

    def open(self, filename: str) -> None:
        """Opens the file.

        Args:
            filename: The name of the file to open.

        Raises:
            RhapsodyRuntimeException: If an error occurs while opening the file.

        Reference:
            com.telelogic.rhapsody.core.IRPASCIIFile::open(java.lang.String filename)
        """
        self.call_com(lambda: self._com.open(filename))

    def write(self, data: str) -> None:
        """Writes data to the file.

        Args:
            data: The data to write to the file.

        Raises:
            RhapsodyRuntimeException: If an error occurs while writing to the file.

        Reference:
            com.telelogic.rhapsody.core.IRPASCIIFile::write(java.lang.String data)
        """
        self.call_com(lambda: self._com.write(data))


class IRPControlledFile(IRPUnit):
    """Wraps ``IRPControlledFile``: represents a controlled file in a Rhapsody model.

    To access an element's controlled files, use the method
    IRPModelElement.getControlledFiles().
    """

    # IRPControlledFile method parity checklist:
    # [x] get_full_path_file_name          [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] open                         [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_target                    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPControlledFile methods.

    def get_full_path_file_name(self) -> str:
        """Returns the full path of the controlled file.

        Returns:
            The full path of the controlled file.

        Reference:
            com.telelogic.rhapsody.core.IRPControlledFile::getFullPathFileName()
        """
        return str(self._get_method_or_property(self._com, "getFullPathFileName", "fullPathFileName"))

    def open(self) -> None:
        """Opens the controlled file, using the associated program.

        Reference:
            com.telelogic.rhapsody.core.IRPControlledFile::open()
        """
        self.call_com(lambda: self._com.open())

    def set_target(self, filename: str) -> None:
        """Specifies a different file to associate with the Controlled File element.

        Note that this must be a file that already exists in the project directory.

        Args:
            filename: The file to associate with the Controlled File element.
                Must be a file that already exists in the project directory.

        Reference:
            com.telelogic.rhapsody.core.IRPControlledFile::setTarget(java.lang.String filename)
        """
        self._set_method_or_property(self._com, "setTarget", "target", filename)


