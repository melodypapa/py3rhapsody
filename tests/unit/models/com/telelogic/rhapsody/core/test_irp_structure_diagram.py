"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_structure_diagram.IRPStructureDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_structure_diagram import IRPStructureDiagram
from tests.unit.models.fakes import make_fake_element


def test_structure_diagram_is_a_diagram() -> None:
    fake = make_fake_element("StructureDiagram", properties={"name": "StructureDiagram1"})
    diagram = IRPStructureDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "StructureDiagram1"


def test_structure_diagram_is_registered_for_meta_class_structure_diagram() -> None:
    fake = make_fake_element("StructureDiagram", properties={"name": "StructureDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPStructureDiagram)
