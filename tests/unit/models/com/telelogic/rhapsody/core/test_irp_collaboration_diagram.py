"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration_diagram.IRPCollaborationDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration_diagram import IRPCollaborationDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_collaboration_diagram_get_logical_collaboration_wraps_collaboration() -> None:
    fake = make_fake_element("CollaborationDiagram")
    collaboration = make_fake_element("Collaboration", properties={"name": "Collab1"})
    fake.getLogicalCollaboration.return_value = collaboration
    diagram = IRPCollaborationDiagram(fake)

    result = diagram.get_logical_collaboration()

    fake.getLogicalCollaboration.assert_called_once_with()
    assert isinstance(result, IRPCollaboration)
    assert result.name == "Collab1"


def test_collaboration_diagram_is_registered_for_meta_class_collaboration_diagram() -> None:
    fake = make_fake_element("CollaborationDiagram", properties={"name": "CollabDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPCollaborationDiagram)
