"""Unit tests for the ``IRPInteractionOperator`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interaction_operator import IRPInteractionOperator
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPInteractionOperator:
    """Unit tests for the ``IRPInteractionOperator`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"name": "Alt1"})
        operator = IRPInteractionOperator(fake)
        assert isinstance(operator, IRPModelElement)
        assert operator.name == "Alt1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"name": "Alt1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOperator)

    def test_interaction_operands_reads_property(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"interactionOperands": make_fake_collection([make_fake_element("InteractionOperand")])})
        operator = IRPInteractionOperator(fake)
        assert isinstance(operator.interaction_operands, IRPCollection)

    def test_interaction_type_reads_property(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"interactionType": "alt"})
        operator = IRPInteractionOperator(fake)
        assert operator.interaction_type == "alt"

    def test_interaction_type_writes_property(self) -> None:
        fake = make_fake_element("InteractionOperator", properties={"interactionType": "alt"})
        operator = IRPInteractionOperator(fake)
        operator.interaction_type = "loop"
        assert fake.interactionType == "loop"
