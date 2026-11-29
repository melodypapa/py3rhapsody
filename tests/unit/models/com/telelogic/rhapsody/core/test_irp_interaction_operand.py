"""Unit tests for the ``IRPInteractionOperand`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interaction_operand import IRPInteractionOperand
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPInteractionOperand:
    """Unit tests for the ``IRPInteractionOperand`` COM bindings."""

    def test_is_collaboration(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"name": "Operand1"})
        operand = IRPInteractionOperand(fake)
        assert isinstance(operand, IRPCollaboration)
        assert operand.name == "Operand1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"name": "Operand1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOperand)

    def test_contained_messages_reads_property(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"containedMessages": make_fake_collection([make_fake_element("Message")])})
        operand = IRPInteractionOperand(fake)
        assert isinstance(operand.contained_messages, IRPCollection)

    def test_interaction_constraint_reads_property(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"interactionConstraint": "x > 0"})
        operand = IRPInteractionOperand(fake)
        assert operand.interaction_constraint == "x > 0"

    def test_interaction_constraint_writes_property(self) -> None:
        fake = make_fake_element("InteractionOperand", properties={"interactionConstraint": "x > 0"})
        operand = IRPInteractionOperand(fake)
        operand.interaction_constraint = "else"
        assert fake.interactionConstraint == "else"
