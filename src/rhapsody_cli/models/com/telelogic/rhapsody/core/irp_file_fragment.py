"""IRPFileFragment wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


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

    @property
    def fragment_element(self) -> IRPModelElement | None:
        """Gets the fragmentElement property.

        Returns:
            The model element associated with this fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentElement()
        """
        return self.wrap(self.get_com_property(self._com, "fragmentElement"))

    @property
    def fragment_text(self) -> str:
        """Gets the fragmentText property.

        Returns:
            The text of the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentText()
        """
        return str(self.get_com_property(self._com, "fragmentText"))

    @property
    def fragment_type(self) -> str:
        """Gets the fragmentType property.

        Returns:
            The type of the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while retrieving the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::getFragmentType()
        """
        return str(self.get_com_property(self._com, "fragmentType"))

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

    @fragment_text.setter  # type: ignore[no-redef, attr-defined, untyped-decorator]
    def fragment_text(self, fragment_text: str) -> None:
        """Sets the fragmentText property.

        Args:
            fragment_text: The text to set for the fragment.

        Raises:
            RhapsodyRuntimeException: If an error occurs while setting the property.

        Reference:
            com.telelogic.rhapsody.core.IRPFileFragment::setFragmentText(java.lang.String fragmentText)
        """
        self.set_com_property(self._com, "fragmentText", fragment_text)
