"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.* classes."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import (
    IRPDestructionEvent,
    IRPExecutionOccurrence,
    IRPGuard,
    IRPInteractionOperand,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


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
