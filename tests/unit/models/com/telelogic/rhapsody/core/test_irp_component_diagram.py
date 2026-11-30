"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component_diagram.IRPComponentDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component_diagram import IRPComponentDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_component_diagram_is_a_diagram() -> None:
    fake = make_fake_element("ComponentDiagram", properties={"name": "ComponentDiagram1"})
    diagram = IRPComponentDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "ComponentDiagram1"


def test_component_diagram_is_registered_for_meta_class_component_diagram() -> None:
    fake = make_fake_element("ComponentDiagram", properties={"name": "ComponentDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPComponentDiagram)
