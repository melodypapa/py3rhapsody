"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_panel_diagram.IRPPanelDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_panel_diagram import IRPPanelDiagram
from tests.unit.models.fakes import make_fake_element


def test_panel_diagram_is_a_diagram() -> None:
    fake = make_fake_element("PanelDiagram", properties={"name": "PanelDiagram1"})
    diagram = IRPPanelDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "PanelDiagram1"


def test_panel_diagram_is_registered_for_meta_class_panel_diagram() -> None:
    fake = make_fake_element("PanelDiagram", properties={"name": "PanelDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPPanelDiagram)
