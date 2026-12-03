"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart_diagram.IRPStatechartDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node import IRPGraphNode
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart import IRPStatechart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart_diagram import IRPStatechartDiagram
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_statechart_diagram_add_and_line_passes_end_x_not_duplicated_end_y() -> None:
    fake = make_fake_element("StatechartDiagram")
    fake.addAndLine.return_value = make_fake_collection([])
    diagram = IRPStatechartDiagram(fake)
    source_com = make_fake_element("GraphNode")
    source = IRPGraphNode(source_com)

    result = diagram.add_and_line(source, 10, 20, 30, 40)

    fake.addAndLine.assert_called_once_with(source_com, 10, 20, 30, 40)
    assert isinstance(result, IRPCollection)


def test_statechart_diagram_create_graphics_delegates_to_com() -> None:
    fake = make_fake_element("StatechartDiagram")
    diagram = IRPStatechartDiagram(fake)

    diagram.create_graphics()

    fake.createGraphics.assert_called_once_with()


def test_statechart_diagram_get_statechart_wraps_statechart() -> None:
    fake = make_fake_element("StatechartDiagram")
    statechart = make_fake_element("Statechart", properties={"name": "Chart1"})
    fake.getStatechart.return_value = statechart
    diagram = IRPStatechartDiagram(fake)

    result = diagram.get_statechart()

    fake.getStatechart.assert_called_once_with()
    assert isinstance(result, IRPStatechart)
    assert result.name == "Chart1"


def test_statechart_diagram_is_registered_for_meta_class_statechart_diagram() -> None:
    fake = make_fake_element("StatechartDiagram", properties={"name": "Chart1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPStatechartDiagram)
