"""Interactions model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    pass


class IRPExecutionOccurrence(IRPModelElement):
    """Wraps ``IRPExecutionOccurrence``."""

    # IRPExecutionOccurrence method parity checklist:
    # [ ] get_message                   [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPExecutionOccurrence methods.

    def get_message(self) -> "IRPMessage":
        return cast("IRPMessage", self.wrap(self._get_method_or_property(self._com, "getMessage", "message")))


class IRPGuard(IRPModelElement):
    """Wraps ``IRPGuard``."""

    # IRPGuard method parity checklist:
    # [ ] get_body                      [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_body                      [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPGuard methods.

    def get_body(self) -> str:
        return str(self._get_method_or_property(self._com, "getBody", "body"))

    def set_body(self, body: str) -> None:
        self._set_method_or_property(self._com, "setBody", "body", body)


class IRPInteractionOperand(IRPCollaboration):
    """Wraps ``IRPInteractionOperand``: represents interaction operands in Rhapsody models."""

    # IRPInteractionOperand method parity checklist:
    # [ ] get_contained_messages         [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] get_interaction_constraint     [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_interaction_constraint     [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_collaboration methods (covered by rp_collaboration checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPInteractionOperand methods.

    def get_contained_messages(self) -> "IRPCollection":
        return IRPCollection(self._get_method_or_property(self._com, "getContainedMessages", "containedMessages"))

    def get_interaction_constraint(self) -> str:
        return str(self._get_method_or_property(self._com, "getInteractionConstraint", "interactionConstraint"))

    def set_interaction_constraint(self, interaction_constraint: str) -> None:
        self._set_method_or_property(self._com, "setInteractionConstraint", "interactionConstraint", interaction_constraint)


class IRPDestructionEvent(IRPMessage):
    """Wraps ``IRPDestructionEvent``: represents destruction events in sequence diagrams."""

    # IRPDestructionEvent method parity checklist:
    # [inherited] irp_message methods (covered by rp_message checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPDestructionEvent methods.

    pass


IRPModelElement.register_wrapper("Guard", IRPGuard)
IRPModelElement.register_wrapper("DestructionEvent", IRPDestructionEvent)
IRPModelElement.register_wrapper("ExecutionOccurrence", IRPExecutionOccurrence)
IRPModelElement.register_wrapper("InteractionOperand", IRPInteractionOperand)
