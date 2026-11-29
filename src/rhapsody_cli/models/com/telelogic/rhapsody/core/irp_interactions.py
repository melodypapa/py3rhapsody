"""Interactions model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interface_item import IRPInterfaceItem
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram_types import IRPSequenceDiagram
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event import IRPEvent


class IRPEventReception(IRPInterfaceItem):
    """Wraps ``IRPEventReception``."""

    # IRPEventReception method parity checklist:
    # [ ] get_event                     [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_event                     [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_classifier methods (covered by rp_classifier checklist)
    # [inherited] irp_interface_item methods (covered by rp_interface_item checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPEventReception methods.

    def get_event(self) -> "IRPEvent":
        return cast("IRPEvent", self.wrap(self._get_method_or_property(self._com, "getEvent", "event")))

    def set_event(self, p_val: "IRPEvent") -> None:
        self._set_method_or_property(self._com, "setEvent", "event", p_val._com)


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


class IRPInteractionOccurrence(IRPModelElement):
    """Wraps ``IRPInteractionOccurrence``."""

    # IRPInteractionOccurrence method parity checklist:
    # [ ] get_message_points             [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] get_reference_sequence_diagram  [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_reference_sequence_diagram  [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPInteractionOccurrence methods.

    def get_message_points(self) -> "IRPCollection":
        return IRPCollection(self._get_method_or_property(self._com, "getMessagePoints", "messagePoints"))

    def get_reference_sequence_diagram(self) -> "IRPSequenceDiagram":
        return cast("IRPSequenceDiagram", self.wrap(self._get_method_or_property(self._com, "getReferenceSequenceDiagram", "referenceSequenceDiagram")))

    def set_reference_sequence_diagram(self, reference_sequence_diagram: "IRPSequenceDiagram") -> None:
        self._set_method_or_property(self._com, "setReferenceSequenceDiagram", "referenceSequenceDiagram", reference_sequence_diagram._com)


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


class IRPInteractionOperator(IRPModelElement):
    """Wraps ``IRPInteractionOperator``."""

    # IRPInteractionOperator method parity checklist:
    # [ ] get_interaction_operands       [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] get_interaction_type           [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_interaction_type           [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPInteractionOperator methods.

    def get_interaction_operands(self) -> "IRPCollection":
        return IRPCollection(self._get_method_or_property(self._com, "getInteractionOperands", "interactionOperands"))

    def get_interaction_type(self) -> str:
        return str(self._get_method_or_property(self._com, "getInteractionType", "interactionType"))

    def set_interaction_type(self, interaction_type: str) -> None:
        self._set_method_or_property(self._com, "setInteractionType", "interactionType", interaction_type)


class IRPTrigger(IRPModelElement):
    """Wraps ``IRPTrigger``: represents the trigger of a transition in a statechart."""

    # IRPTrigger method parity checklist:
    # [ ] get_body                      [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] get_its_operation              [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] is_operation                  [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] is_timeout                    [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [ ] set_body                      [x] impl  [ ] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPTrigger methods.

    def get_body(self) -> str:
        return str(self._get_method_or_property(self._com, "getBody", "body"))

    def get_its_operation(self) -> "IRPInterfaceItem":
        return cast("IRPInterfaceItem", self.wrap(self._get_method_or_property(self._com, "getItsOperation", "itsOperation")))

    def is_operation(self) -> int:
        return int(self.call_com(lambda: self._com.isOperation()))

    def is_timeout(self) -> int:
        return int(self.call_com(lambda: self._com.isTimeout()))

    def set_body(self, body: str) -> None:
        self._set_method_or_property(self._com, "setBody", "body", body)


class IRPDestructionEvent(IRPMessage):
    """Wraps ``IRPDestructionEvent``: represents destruction events in sequence diagrams."""

    # IRPDestructionEvent method parity checklist:
    # [inherited] irp_message methods (covered by rp_message checklist)
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPDestructionEvent methods.

    pass


IRPModelElement.register_wrapper("Trigger", IRPTrigger)
IRPModelElement.register_wrapper("Guard", IRPGuard)
IRPModelElement.register_wrapper("DestructionEvent", IRPDestructionEvent)
IRPModelElement.register_wrapper("ExecutionOccurrence", IRPExecutionOccurrence)
IRPModelElement.register_wrapper("EventReception", IRPEventReception)
IRPModelElement.register_wrapper("InteractionOccurrence", IRPInteractionOccurrence)
IRPModelElement.register_wrapper("InteractionOperand", IRPInteractionOperand)
IRPModelElement.register_wrapper("InteractionOperator", IRPInteractionOperator)
