"""Unit tests for the ``IRPExecutionOccurrence`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_execution_occurrence import IRPExecutionOccurrence
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPExecutionOccurrence:
    """Unit tests for the ``IRPExecutionOccurrence`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"name": "EO1"})
        occurrence = IRPExecutionOccurrence(fake)
        assert isinstance(occurrence, IRPModelElement)
        assert occurrence.name == "EO1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"name": "EO1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPExecutionOccurrence)

    def test_message_reads_property(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"message": make_fake_element("Message", properties={"name": "Msg1"})})
        occurrence = IRPExecutionOccurrence(fake)
        assert occurrence.message is not None
        assert occurrence.message.name == "Msg1"

    def test_message_none(self) -> None:
        fake = make_fake_element("ExecutionOccurrence", properties={"message": None})
        occurrence = IRPExecutionOccurrence(fake)
        assert occurrence.message is None
