"""IRPSearchResult wrapper (canonical Java-interface module)."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPSearchResult(IRPModelElement):
    """Wraps ``IRPSearchResult``."""

    # IRPSearchResult method parity checklist:
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # [x] get_matched_field              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_matched_fields             [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_matched_object             [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_name                      [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # No deprecated IRPSearchResult methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this search result.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    @property
    def matched_field(self) -> str:
        """Returns the property matchedField.

        Returns:
            str: The matched field.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedField()
        """
        return str(self.get_com_property(self._com, "matchedField"))

    @property
    def matched_fields(self) -> IRPCollection:
        """Returns the property matchedFields.

        Returns:
            IRPCollection: The matched fields.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedFields()
        """
        return IRPCollection(self.get_com_property(self._com, "matchedFields"))

    @property
    def matched_object(self) -> IRPModelElement | None:
        """Returns the property matchedObject.

        Returns:
            IRPModelElement | None: The matched model element.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getMatchedObject()
        """
        return self.wrap(self.get_com_property(self._com, "matchedObject"))

    @property  # type: ignore[misc]
    def name(self) -> str:
        """Returns the property name.

        Returns:
            str: The name.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPSearchResult::getName()
        """
        return str(self.get_com_property(self._com, "name"))
