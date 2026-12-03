"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_use_case_diagram.IRPUseCaseDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_use_case_diagram import IRPUseCaseDiagram
from tests.unit.models.fakes import make_fake_element


def test_use_case_diagram_is_a_diagram() -> None:
    fake = make_fake_element("UseCaseDiagram", properties={"name": "UseCaseDiagram1"})
    diagram = IRPUseCaseDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "UseCaseDiagram1"


def test_use_case_diagram_is_registered_for_meta_class_use_case_diagram() -> None:
    fake = make_fake_element("UseCaseDiagram", properties={"name": "UseCaseDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPUseCaseDiagram)
