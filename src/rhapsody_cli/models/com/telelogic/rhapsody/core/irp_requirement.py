"""Wrapper for the Java ``IRPRequirement`` interface."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation import IRPAnnotation
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPRequirement(IRPAnnotation):
    """Wraps ``IRPRequirement``: represents a requirement in the model."""

    # IRPRequirement property parity checklist:
    # [x] requirement_id  [x] getter  [x] setter  [x] unit test  [ ] integration test
    # [inherited] irp_annotation / irp_unit / irp_model_element methods

    # addNewAggr returns a generic IRPModelElement-typed dispatch; casting to
    # this interface is applied once by IRPModelElement.__init__.
    _PYWIN_INTERFACE = "IRPRequirement"

    @property
    def requirement_id(self) -> str:
        """Returns the ID that was set for the requirement.

        Returns:
            The requirement ID string.

        Reference:
            com.telelogic.rhapsody.core.IRPRequirement::getRequirementID()
        """
        return str(self.get_com_property(self._com, "requirementID"))

    @requirement_id.setter
    def requirement_id(self, requirement_id: str) -> None:
        """Sets the ID for the requirement.

        Args:
            requirement_id: The new requirement ID to set.

        Reference:
            com.telelogic.rhapsody.core.IRPRequirement::setRequirementID(java.lang.String requirementID)
        """
        self.set_com_property(self._com, "requirementID", requirement_id)


IRPModelElement.register_wrapper("Requirement", IRPRequirement)
