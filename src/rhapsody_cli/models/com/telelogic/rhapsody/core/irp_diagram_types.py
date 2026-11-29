"""Diagram Types model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration


class IRPCollaborationDiagram(IRPDiagram):
    """Wraps ``IRPCollaborationDiagram``: represents collaboration diagrams in a Rhapsody model."""

    # IRPCollaborationDiagram method parity checklist:
    # [ ] get_logical_collaboration      [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPCollaborationDiagram methods.

    def get_logical_collaboration(self) -> "IRPCollaboration":
        """Returns the collaboration object underlying the collaboration diagram.

        Returns:
            The IRPCollaboration object underlying the collaboration diagram.

        Reference:
            com.telelogic.rhapsody.core.IRPCollaborationDiagram::getLogicalCollaboration()
        """
        result = self.call_com(lambda: self._com.getLogicalCollaboration())
        return cast("IRPCollaboration", self.wrap(result))


class IRPComponentDiagram(IRPDiagram):
    """Wraps ``IRPComponentDiagram``: represents component diagrams in Rhapsody models."""

    # IRPComponentDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPComponentDiagram methods.

    pass


class IRPDeploymentDiagram(IRPDiagram):
    """Wraps ``IRPDeploymentDiagram``: represents deployment diagrams in Rhapsody models."""

    # IRPDeploymentDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPDeploymentDiagram methods.

    pass


class IRPObjectModelDiagram(IRPDiagram):
    """Wraps ``IRPObjectModelDiagram``: represents object model diagrams in Rhapsody models."""

    # IRPObjectModelDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPObjectModelDiagram methods.

    pass


class IRPPanelDiagram(IRPDiagram):
    """Wraps ``IRPPanelDiagram``: represents panel diagrams in Rhapsody models."""

    # IRPPanelDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPPanelDiagram methods.

    pass


class IRPStructureDiagram(IRPDiagram):
    """Wraps ``IRPStructureDiagram``: represents structure diagrams in a Rhapsody model."""

    # IRPStructureDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPStructureDiagram methods.

    pass


class IRPUseCaseDiagram(IRPDiagram):
    """Wraps ``IRPUseCaseDiagram``: represents use case diagrams in a Rhapsody model."""

    # IRPUseCaseDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPUseCaseDiagram methods.

    pass


IRPModelElement.register_wrapper("CollaborationDiagram", IRPCollaborationDiagram)
IRPModelElement.register_wrapper("ComponentDiagram", IRPComponentDiagram)
IRPModelElement.register_wrapper("DeploymentDiagram", IRPDeploymentDiagram)
IRPModelElement.register_wrapper("ObjectModelDiagram", IRPObjectModelDiagram)
IRPModelElement.register_wrapper("PanelDiagram", IRPPanelDiagram)
IRPModelElement.register_wrapper("StructureDiagram", IRPStructureDiagram)
IRPModelElement.register_wrapper("UseCaseDiagram", IRPUseCaseDiagram)
