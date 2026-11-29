"""Unit tests for IRPGraphNode."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGraphNode
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_element import IRPGraphElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPGraphNode:
    def test_is_registered(self) -> None:
        fake = make_fake_element("GraphNode", properties={"name": "node1"})

        wrapped = IRPModelElement.wrap(fake)

        assert isinstance(wrapped, IRPGraphNode)

    def test_is_graph_element(self) -> None:
        fake = make_fake_element("GraphNode", properties={"name": "node1"})

        assert isinstance(IRPGraphNode(fake), IRPGraphElement)

    def test_bring_to_front_delegates(self) -> None:
        fake = make_fake_element("GraphNode")

        IRPGraphNode(fake).bring_to_front()

        fake.bringToFront.assert_called_once_with()

    def test_send_to_back_delegates(self) -> None:
        fake = make_fake_element("GraphNode")

        IRPGraphNode(fake).send_to_back()

        fake.sendToBack.assert_called_once_with()

    def test_hide_all_ports_delegates(self) -> None:
        fake = make_fake_element("GraphNode")

        IRPGraphNode(fake).hide_all_ports()

        fake.hideAllPorts.assert_called_once_with()

    def test_show_all_ports_delegates(self) -> None:
        fake = make_fake_element("GraphNode")

        IRPGraphNode(fake).show_all_ports()

        fake.showAllPorts.assert_called_once_with()

    def test_is_panel_widget_reads_com_property(self) -> None:
        fake = make_fake_element("GraphNode", properties={"isPanelWidget": 0})

        assert IRPGraphNode(fake).is_panel_widget == 0
        fake.getIsPanelWidget.assert_not_called()

    def test_panel_widget_instance_path_reads_com_property(self) -> None:
        fake = make_fake_element("GraphNode")
        fake.panelWidgetInstancePath = make_fake_collection([make_fake_element("Class")])

        path = IRPGraphNode(fake).panel_widget_instance_path

        assert path.count == 1
        fake.getPanelWidgetInstancePath.assert_not_called()

    def test_panel_widget_instance_path_writes_com_property(self) -> None:
        fake = make_fake_element("GraphNode")
        collection = make_fake_collection([make_fake_element("Class")])

        IRPGraphNode(fake).panel_widget_instance_path = IRPCollection(collection)

        assert fake.panelWidgetInstancePath is collection
        fake.setPanelWidgetInstancePath.assert_not_called()
