"""Integration tests for IRPGraphNode with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagrams import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node import IRPGraphNode
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPGraphNodeIntegration:
    """Integration tests for IRPGraphNode with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _node(self, pkg: IRPPackage) -> tuple[IRPGraphNode, IRPDiagram]:
        """Create an object-model diagram node for a class."""
        diagram = IRPDiagram(pkg.add_object_model_diagram(self._unique("NodeDiagram"))._com)
        created_class = pkg.add_class(self._unique("NodeClass"))
        node = diagram.add_new_node_for_element(created_class, 20, 20, 80, 50)
        assert isinstance(node, IRPGraphNode)
        return node, diagram

    def test_bring_to_front(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeFrontPkg"))
        try:
            node, diagram = self._node(pkg)

            node.bring_to_front()

            assert any(element == node for element in diagram.graphical_elements)
        finally:
            pkg.delete_from_project()

    def test_send_to_back(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeBackPkg"))
        try:
            node, diagram = self._node(pkg)

            node.send_to_back()

            assert any(element == node for element in diagram.graphical_elements)
        finally:
            pkg.delete_from_project()

    def test_hide_all_ports(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeHidePkg"))
        try:
            node, diagram = self._node(pkg)

            node.hide_all_ports()

            assert any(element == node for element in diagram.graphical_elements)
        finally:
            pkg.delete_from_project()

    def test_show_all_ports(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeShowPkg"))
        try:
            node, diagram = self._node(pkg)

            node.show_all_ports()

            assert any(element == node for element in diagram.graphical_elements)
        finally:
            pkg.delete_from_project()

    def test_is_panel_widget(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeWidgetPkg"))
        try:
            node, _ = self._node(pkg)

            assert node.is_panel_widget == 0
        finally:
            pkg.delete_from_project()

    def test_panel_widget_instance_path(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("NodeWidgetPathPkg"))
        try:
            node, _ = self._node(pkg)

            assert list(node.panel_widget_instance_path) == []
        finally:
            pkg.delete_from_project()
