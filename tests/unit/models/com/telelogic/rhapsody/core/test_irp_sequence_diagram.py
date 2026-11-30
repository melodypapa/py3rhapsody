"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram.IRPSequenceDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPUnit
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_sequence_diagram_is_a_unit() -> None:
    fake = make_fake_element("SequenceDiagram", properties={"name": "Seq1"})
    diagram = IRPSequenceDiagram(fake)

    assert isinstance(diagram, IRPUnit)
    assert diagram.name == "Seq1"


def test_sequence_diagram_get_logical_collaboration_wraps_collaboration() -> None:
    fake = make_fake_element("SequenceDiagram")
    collaboration = make_fake_element("Collaboration", properties={"name": "Collab1"})
    fake.getLogicalCollaboration.return_value = collaboration
    diagram = IRPSequenceDiagram(fake)

    result = diagram.get_logical_collaboration()

    fake.getLogicalCollaboration.assert_called_once_with()
    assert isinstance(result, IRPCollaboration)
    assert result.name == "Collab1"


def test_sequence_diagram_get_related_use_cases_returns_collection() -> None:
    fake = make_fake_element("SequenceDiagram")
    use_case = make_fake_element("UseCase", properties={"name": "LoginUseCase"})
    fake.getRelatedUseCases.return_value = make_fake_collection([use_case])
    diagram = IRPSequenceDiagram(fake)

    result = diagram.get_related_use_cases()

    fake.getRelatedUseCases.assert_called_once_with()
    assert isinstance(result, IRPCollection)
    assert result[0].name == "LoginUseCase"


def test_sequence_diagram_is_registered_for_meta_class_sequence_diagram() -> None:
    fake = make_fake_element("SequenceDiagram", properties={"name": "Seq1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPSequenceDiagram)
