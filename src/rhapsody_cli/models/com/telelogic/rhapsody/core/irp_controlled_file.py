"""IRPControlledFile wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_unit import IRPUnit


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

    @property
    def full_path_file_name(self) -> str:
        """Returns the full path of the controlled file.

        Returns:
            The full path of the controlled file.

        Reference:
            com.telelogic.rhapsody.core.IRPControlledFile::getFullPathFileName()
        """
        return str(self.get_com_property(self._com, "fullPathFileName"))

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
        self.call_com(lambda: self._com.setTarget(filename))
