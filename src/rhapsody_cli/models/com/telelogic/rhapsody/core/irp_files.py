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


class IRPFileFragment(IRPModelElement):
    """Wraps ``IRPFileFragment``."""

    # IRPFileFragment method parity checklist:
    # [x] get_fragment_element           [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_fragment_text              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_fragment_type              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] move_fragment_in_owner          [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_fragment_text              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPFileFragment methods.

    def get_fragment_element(self) -> Optional["IRPModelElement"]:
        """Gets the fragmentElement property.

        Returns:
            The model element associated with this fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentElement()
        """
        return self.wrap(self._get_method_or_property(self._com, "getFragmentElement", "fragmentElement"))

    def get_fragment_text(self) -> str:
        """Gets the fragmentText property.

        Returns:
            The text of the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentText()
        """
        return str(self._get_method_or_property(self._com, "getFragmentText", "fragmentText"))

    def get_fragment_type(self) -> str:
        """Gets the fragmentType property.

        Returns:
            The type of the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentType()
        """
        return str(self._get_method_or_property(self._com, "getFragmentType", "fragmentType"))

    def move_fragment_in_owner(self, up: int) -> None:
        """Moves the fragment within its owner.

        Args:
            up: Pass 1 to move the fragment up, 0 to move it down.

        Raises:
            RhapsodyRuntimeException: If an error occurs during the operation.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::moveFragmentInOwner(int up)
        """
        self.call_com(lambda: self._com.moveFragmentInOwner(up))

    def set_fragment_text(self, fragment_text: str) -> None:
        """Sets the fragmentText property.

        Args:
            fragment_text: The text to set for the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while setting the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::setFragmentText(java.lang.String fragmentText)
        """
        self._set_method_or_property(self._com, "setFragmentText", "fragmentText", fragment_text)
