"""Values model-element wrappers (auto-generated stubs)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPValueSpecification(IRPModelElement):
    """Wraps ``IRPValueSpecification``: represents the UML concept of "value specification".

    Serves as the base interface for IRPContextSpecification,
    IRPInstanceValue, and IRPLiteralSpecification.
    """

    # IRPValueSpecification method parity checklist:
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPValueSpecification methods.

    pass


IRPModelElement.register_wrapper("ValueSpecification", IRPValueSpecification)
