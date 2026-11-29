"""Unit tests for IRPMessagePoint."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPMessagePoint
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPMessagePoint:
    def test_is_registered(self) -> None:
        fake = make_fake_element("MessagePoint", properties={"name": "mp1"})

        wrapped = IRPModelElement.wrap(fake)

        assert isinstance(wrapped, IRPMessagePoint)

    def test_classifier_role_wraps_result(self) -> None:
        fake = make_fake_element("MessagePoint")
        fake.getClassifierRole.return_value = make_fake_element("ClassifierRole", properties={"name": "role1"})

        assert IRPMessagePoint(fake).get_classifier_role().name == "role1"

    def test_interaction_occurrence_reads_com_property(self) -> None:
        fake = make_fake_element("MessagePoint")
        fake.interactionOccurrence = make_fake_element("InteractionOccurrence", properties={"name": "occ1"})

        occurrence = IRPMessagePoint(fake).interaction_occurrence

        assert occurrence is not None and occurrence.name == "occ1"
        fake.getInteractionOccurrence.assert_not_called()

    def test_interaction_operator_reads_com_property(self) -> None:
        fake = make_fake_element("MessagePoint")
        fake.interactionOperator = make_fake_element("InteractionOperator", properties={"name": "op1"})

        operator = IRPMessagePoint(fake).interaction_operator

        assert operator is not None and operator.name == "op1"
        fake.getInteractionOperator.assert_not_called()

    def test_message_reads_com_property(self) -> None:
        fake = make_fake_element("MessagePoint")
        fake.message = make_fake_element("Message", properties={"name": "msg1"})

        message = IRPMessagePoint(fake).message

        assert message is not None and message.name == "msg1"
        fake.getMessage.assert_not_called()

    def test_type_reads_com_property(self) -> None:
        fake = make_fake_element("MessagePoint", properties={"type": "Send"})

        assert IRPMessagePoint(fake).type == "Send"
        fake.getType.assert_not_called()
