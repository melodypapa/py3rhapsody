"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram.IRPActivityDiagram."""

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram import IRPActivityDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_flowchart import IRPFlowchart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart_diagram import IRPStatechartDiagram
from tests.unit.models.fakes import make_fake_element


def test_activity_diagram_is_a_statechart_diagram() -> None:
    fake = make_fake_element("ActivityDiagram", properties={"name": "Flow1"})
    diagram = IRPActivityDiagram(fake)

    assert isinstance(diagram, IRPStatechartDiagram)
    assert diagram.name == "Flow1"


def test_activity_diagram_decompose_swimlane_is_documented_unavailable() -> None:
    """decomposeSwimlane is absent from the registered pywin32 interface."""
    fake = make_fake_element("ActivityDiagram")
    diagram = IRPActivityDiagram(fake)
    swimlane = make_fake_element("GraphElement")

    with pytest.raises(NotImplementedError, match="decomposeSwimlane is not exposed"):
        diagram.decompose_swimlane(swimlane)

    fake.decomposeSwimlane.assert_not_called()


def test_activity_diagram_get_flowchart_wraps_flowchart() -> None:
    fake = make_fake_element("ActivityDiagram")
    flowchart = make_fake_element("Flowchart", properties={"name": "ActivityFlow"})
    fake.getFlowchart.return_value = flowchart
    diagram = IRPActivityDiagram(fake)

    result = diagram.get_flowchart()

    fake.getFlowchart.assert_called_once_with()
    assert isinstance(result, IRPFlowchart)
    assert result.name == "ActivityFlow"


def test_activity_diagram_is_registered_for_meta_class_activity_diagram() -> None:
    fake = make_fake_element("ActivityDiagram", properties={"name": "Flow1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPActivityDiagram)
