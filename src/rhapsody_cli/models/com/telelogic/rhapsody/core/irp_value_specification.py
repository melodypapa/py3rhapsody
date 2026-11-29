"""IRPValueSpecification wrapper (com.telelogic.rhapsody.core)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPValueSpecification(IRPModelElement):
    """The UML concept of a value specification.

    Base interface for IRPContextSpecification, IRPInstanceValue and
    IRPLiteralSpecification. It declares no members of its own; all behavior is
    inherited from IRPModelElement.

    Reference:
        com.telelogic.rhapsody.core.IRPValueSpecification
    """


IRPModelElement.register_wrapper("ValueSpecification", IRPValueSpecification)
