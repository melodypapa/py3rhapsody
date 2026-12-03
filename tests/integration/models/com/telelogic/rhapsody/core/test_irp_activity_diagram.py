"""Integration tests for IRPActivityDiagram with live Rhapsody COM API.

Scope: only the two members ``IRPActivityDiagram`` owns
(``decompose_swimlane`` and ``get_flowchart``). The activity diagram fixture is
created through ``IRPPackage.add_activity_diagram`` and
``IRPFlowchart.get_flowchart_diagram`` for setup only.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_activity_diagram import IRPActivityDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_flowchart import IRPFlowchart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node import IRPGraphNode
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPActivityDiagramIntegration:
    """Integration tests for IRPActivityDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _fixture(pkg: IRPPackage) -> tuple[IRPFlowchart, IRPActivityDiagram]:
        flowchart = pkg.add_activity_diagram()
        assert isinstance(flowchart, IRPFlowchart)
        diagram = flowchart.get_flowchart_diagram()
        assert isinstance(diagram, IRPActivityDiagram)
        return flowchart, diagram

    def test_get_flowchart(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ActivityFlowPkg"))
        try:
            flowchart, diagram = self._fixture(pkg)

            result = diagram.get_flowchart()

            assert isinstance(result, IRPFlowchart)
            assert result == flowchart
        finally:
            pkg.delete_from_project()

    def test_decompose_swimlane_is_documented_unavailable(self, test_project: IRPProject) -> None:
        """decomposeSwimlane is absent from the registered pywin32 interface, so
        the stub raises before dispatch."""
        pkg = test_project.add_package(self._unique("DecomposePkg"))
        try:
            _, diagram = self._fixture(pkg)
            swimlane = diagram.add_new_node_by_type("Note", 20, 20, 80, 50)
            assert isinstance(swimlane, IRPGraphNode)
            with pytest.raises(NotImplementedError, match="decomposeSwimlane is not exposed"):
                diagram.decompose_swimlane(swimlane)
        finally:
            pkg.delete_from_project()
