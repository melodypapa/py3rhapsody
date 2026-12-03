"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_object_model_diagram.IRPObjectModelDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_object_model_diagram import IRPObjectModelDiagram
from tests.unit.models.fakes import make_fake_element


def test_object_model_diagram_is_a_diagram() -> None:
    fake = make_fake_element("ObjectModelDiagram", properties={"name": "ObjectModelDiagram1"})
    diagram = IRPObjectModelDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "ObjectModelDiagram1"


def test_object_model_diagram_is_registered_for_meta_class_object_model_diagram() -> None:
    fake = make_fake_element("ObjectModelDiagram", properties={"name": "ObjectModelDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPObjectModelDiagram)
