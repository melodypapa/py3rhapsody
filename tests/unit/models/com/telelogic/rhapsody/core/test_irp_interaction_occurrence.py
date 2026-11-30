"""Unit tests for the ``IRPInteractionOccurrence`` wrapper."""

from typing import cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interaction_occurrence import IRPInteractionOccurrence
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPInteractionOccurrence:
    """Unit tests for the ``IRPInteractionOccurrence`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"name": "IO1"})
        occurrence = IRPInteractionOccurrence(fake)
        assert isinstance(occurrence, IRPModelElement)
        assert occurrence.name == "IO1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"name": "IO1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInteractionOccurrence)

    def test_message_points_reads_property(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"messagePoints": make_fake_collection([make_fake_element("MessagePoint")])})
        occurrence = IRPInteractionOccurrence(fake)
        assert isinstance(occurrence.message_points, IRPCollection)

    def test_reference_sequence_diagram_reads_property(self) -> None:
        fake = make_fake_element("InteractionOccurrence", properties={"referenceSequenceDiagram": make_fake_element("SequenceDiagram", properties={"name": "SD1"})})
        occurrence = IRPInteractionOccurrence(fake)
        assert occurrence.reference_sequence_diagram is not None
        assert occurrence.reference_sequence_diagram.name == "SD1"

    def test_reference_sequence_diagram_writes_property(self) -> None:
        fake = make_fake_element("InteractionOccurrence")
        diagram = make_fake_element("SequenceDiagram", properties={"name": "SD1"})
        occurrence = IRPInteractionOccurrence(fake)
        occurrence.reference_sequence_diagram = cast(IRPSequenceDiagram, IRPModelElement(diagram))
        assert fake.referenceSequenceDiagram == diagram
