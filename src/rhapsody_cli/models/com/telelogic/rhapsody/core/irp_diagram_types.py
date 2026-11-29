"""Diagram Types model-element wrappers (auto-generated stubs)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPComponentDiagram(IRPDiagram):
    """Wraps ``IRPComponentDiagram``: represents component diagrams in Rhapsody models."""

    # IRPComponentDiagram method parity checklist:
    # [inherited] irp_diagram methods (covered by rp_diagram checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPComponentDiagram methods.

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


IRPModelElement.register_wrapper("ComponentDiagram", IRPComponentDiagram)
IRPModelElement.register_wrapper("PanelDiagram", IRPPanelDiagram)
IRPModelElement.register_wrapper("StructureDiagram", IRPStructureDiagram)
