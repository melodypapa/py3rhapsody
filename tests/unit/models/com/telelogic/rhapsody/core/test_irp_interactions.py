"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.* classes."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core import (
    IRPDestructionEvent,
    IRPEventReception,
    IRPExecutionOccurrence,
    IRPGuard,
    IRPInteractionOccurrence,
    IRPInteractionOperand,
    IRPInteractionOperator,
    IRPTrigger,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event import IRPEvent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram_types import IRPSequenceDiagram


class TestRPEventReception:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("EventReception", properties={"name": "ER1"})
        er = IRPEventReception(fake)
        assert isinstance(er, IRPModelElement)
        assert er.name == "ER1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("EventReception", properties={"name": "ER1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPEventReception)

    def test_get_event_wraps_result(self) -> None:
        fake = make_fake_element("EventReception")
        evt = make_fake_element("Event", properties={"name": "Evt1"})
        fake.getEvent.return_value = evt
        er = IRPEventReception(fake)
        result = er.get_event()
        assert result.name == "Evt1"

    def test_set_event_delegates(self) -> None:
        fake = make_fake_element("EventReception")
        evt = make_fake_element("Event", properties={"name": "Evt1"})
        fake.setEvent.return_value = None
        er = IRPEventReception(fake)
        er.set_event(IRPEvent(evt))
        fake.setEvent.assert_called_once_with(evt)


class TestRPExecutionOccurrence:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"name": "EO1"})
        eo = IRPExecutionOccurrence(fake)
        assert isinstance(eo, IRPModelElement)
        assert eo.name == "EO1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"name": "EO1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPExecutionOccurrence)

    def test_get_message_wraps_result(self) -> None:
        fake = make_fake_element("ExecutionOccurrence")
        msg = make_fake_element("Message", properties={"name": "Msg1"})
        fake.getMessage.return_value = msg
        eo = IRPExecutionOccurrence(fake)
        result = eo.get_message()
        assert result.name == "Msg1"


class TestRPGuard:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("Guard", properties={"name": "G1"})
        g = IRPGuard(fake)
        assert isinstance(g, IRPModelElement)
        assert g.name == "G1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("Guard", properties={"name": "G1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPGuard)

    def test_get_body_returns_string(self) -> None:
        fake = make_fake_element("Guard", getBody="x > 0")
        g = IRPGuard(fake)
        assert g.get_body() == "x > 0"

    def test_set_body_delegates(self) -> None:
        fake = make_fake_element("Guard")
        fake.setBody.return_value = None
        g = IRPGuard(fake)
        g.set_body("x > 0")
        fake.setBody.assert_called_once_with("x > 0")


class TestRPInteractionOccurrence:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"name": "IO1"})
        io = IRPInteractionOccurrence(fake)
        assert isinstance(io, IRPModelElement)
        assert io.name == "IO1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"name": "IO1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOccurrence)

    def test_get_message_points_returns_collection(self) -> None:
        inner = make_fake_element("Class", properties={"name": "MP"})
        fake = make_fake_element("InteractionOccurrence")
        fake.getMessagePoints.return_value = make_fake_collection([inner])
        io = IRPInteractionOccurrence(fake)
        result = io.get_message_points()
        assert isinstance(result, IRPCollection)

    def test_get_reference_sequence_diagram_wraps_result(self) -> None:
        fake = make_fake_element("InteractionOccurrence")
        seq = make_fake_element("SequenceDiagram", properties={"name": "SD1"})
        fake.getReferenceSequenceDiagram.return_value = seq
        io = IRPInteractionOccurrence(fake)
        result = io.get_reference_sequence_diagram()
        assert result.name == "SD1"

    def test_set_reference_sequence_diagram_delegates(self) -> None:
        fake = make_fake_element("InteractionOccurrence")
        seq = make_fake_element("SequenceDiagram", properties={"name": "SD1"})
        fake.setReferenceSequenceDiagram.return_value = None
        io = IRPInteractionOccurrence(fake)
        io.set_reference_sequence_diagram(cast("IRPSequenceDiagram", IRPModelElement(seq)))
        fake.setReferenceSequenceDiagram.assert_called_once_with(seq)


class TestRPInteractionOperand:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"name": "IOp1"})
        iop = IRPInteractionOperand(fake)
        assert isinstance(iop, IRPModelElement)
        assert iop.name == "IOp1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"name": "IOp1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOperand)

    def test_get_contained_messages_returns_collection(self) -> None:
        inner = make_fake_element("Message", properties={"name": "M1"})
        fake = make_fake_element("InteractionOperand")
        fake.getContainedMessages.return_value = make_fake_collection([inner])
        iop = IRPInteractionOperand(fake)
        result = iop.get_contained_messages()
        assert isinstance(result, IRPCollection)

    def test_get_interaction_constraint_returns_string(self) -> None:
        fake = make_fake_element("InteractionOperand", getInteractionConstraint="x > 0")
        iop = IRPInteractionOperand(fake)
        assert iop.get_interaction_constraint() == "x > 0"

    def test_set_interaction_constraint_delegates(self) -> None:
        fake = make_fake_element("InteractionOperand")
        fake.setInteractionConstraint.return_value = None
        iop = IRPInteractionOperand(fake)
        iop.set_interaction_constraint("x > 0")
        fake.setInteractionConstraint.assert_called_once_with("x > 0")


class TestRPInteractionOperator:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"name": "Alt"})
        iop = IRPInteractionOperator(fake)
        assert isinstance(iop, IRPModelElement)
        assert iop.name == "Alt"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"name": "Alt"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOperator)

    def test_get_interaction_operands_returns_collection(self) -> None:
        inner = make_fake_element("InteractionOperand", properties={"name": "IOp1"})
        fake = make_fake_element("InteractionOperator")
        fake.getInteractionOperands.return_value = make_fake_collection([inner])
        iop = IRPInteractionOperator(fake)
        result = iop.get_interaction_operands()
        assert isinstance(result, IRPCollection)

    def test_get_interaction_type_returns_string(self) -> None:
        fake = make_fake_element("InteractionOperator", getInteractionType="alt")
        iop = IRPInteractionOperator(fake)
        assert iop.get_interaction_type() == "alt"

    def test_set_interaction_type_delegates(self) -> None:
        fake = make_fake_element("InteractionOperator")
        fake.setInteractionType.return_value = None
        iop = IRPInteractionOperator(fake)
        iop.set_interaction_type("alt")
        fake.setInteractionType.assert_called_once_with("alt")


class TestRPTrigger:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("Trigger", properties={"name": "Trg1"})
        trg = IRPTrigger(fake)
        assert isinstance(trg, IRPModelElement)
        assert trg.name == "Trg1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("Trigger", properties={"name": "Trg1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTrigger)

    def test_get_body_returns_string(self) -> None:
        fake = make_fake_element("Trigger", getBody="evt")
        trg = IRPTrigger(fake)
        assert trg.get_body() == "evt"

    def test_get_its_operation_wraps_result(self) -> None:
        fake = make_fake_element("Trigger")
        op = make_fake_element("InterfaceItem", properties={"name": "op1"})
        fake.getItsOperation.return_value = op
        trg = IRPTrigger(fake)
        result = trg.get_its_operation()
        assert result.name == "op1"

    def test_is_operation_returns_int(self) -> None:
        fake = make_fake_element("Trigger", isOperation=True)
        trg = IRPTrigger(fake)
        assert trg.is_operation() == 1
        fake.isOperation.assert_called_once_with()

    def test_is_timeout_returns_int(self) -> None:
        fake = make_fake_element("Trigger", isTimeout=True)
        trg = IRPTrigger(fake)
        assert trg.is_timeout() == 1
        fake.isTimeout.assert_called_once_with()

    def test_set_body_delegates(self) -> None:
        fake = make_fake_element("Trigger")
        fake.setBody.return_value = None
        trg = IRPTrigger(fake)
        trg.set_body("evt")
        fake.setBody.assert_called_once_with("evt")


class TestRPDestructionEvent:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("DestructionEvent", properties={"name": "DE1"})
        de = IRPDestructionEvent(fake)
        assert isinstance(de, IRPModelElement)
        assert de.name == "DE1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("DestructionEvent", properties={"name": "DE1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPDestructionEvent)
