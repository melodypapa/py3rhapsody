"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_timing_diagram.IRPTimingDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_timing_diagram import IRPTimingDiagram
from tests.unit.models.fakes import make_fake_element


def test_timing_diagram_is_a_sequence_diagram() -> None:
    fake = make_fake_element("TimingDiagram", properties={"name": "Timing1"})
    diagram = IRPTimingDiagram(fake)

    assert isinstance(diagram, IRPSequenceDiagram)
    assert diagram.name == "Timing1"


def test_timing_diagram_is_elaborated_reads_catalog_property() -> None:
    fake = make_fake_element("TimingDiagram", properties={"isElaborated": 1})
    diagram = IRPTimingDiagram(fake)

    assert diagram.is_elaborated == 1


def test_timing_diagram_is_elaborated_setter_writes_catalog_property() -> None:
    fake = make_fake_element("TimingDiagram", properties={"isElaborated": 0})
    diagram = IRPTimingDiagram(fake)

    diagram.is_elaborated = 1

    assert fake.isElaborated == 1


def test_timing_diagram_is_registered_for_meta_class_timing_diagram() -> None:
    fake = make_fake_element("TimingDiagram", properties={"name": "Timing1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPTimingDiagram)
