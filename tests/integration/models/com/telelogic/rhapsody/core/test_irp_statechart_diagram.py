"""Integration tests for IRPStatechartDiagram with live Rhapsody COM API.

Scope: only the three members ``IRPStatechartDiagram`` owns
(``add_and_line``, ``create_graphics``, ``get_statechart``). The statechart
fixture is created through ``IRPPackage.add_statechart`` and
``IRPStatechart.get_statechart_diagram`` for setup only.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graph_node import IRPGraphNode
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart import IRPStatechart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart_diagram import IRPStatechartDiagram


@pytest.mark.integration
class TestIRPStatechartDiagramIntegration:
    """Integration tests for IRPStatechartDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _fixture(pkg: IRPPackage) -> tuple[IRPStatechart, IRPStatechartDiagram]:
        statechart = pkg.add_statechart()
        assert isinstance(statechart, IRPStatechart)
        diagram = statechart.get_statechart_diagram()
        assert isinstance(diagram, IRPStatechartDiagram)
        return statechart, diagram

    def test_get_statechart(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("StatechartPkg"))
        try:
            statechart, diagram = self._fixture(pkg)

            result = diagram.get_statechart()

            assert isinstance(result, IRPStatechart)
            assert result == statechart
        finally:
            pkg.delete_from_project()

    def test_create_graphics(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("CreateGraphicsPkg"))
        try:
            statechart, diagram = self._fixture(pkg)
            root = statechart.root_state
            assert root is not None
            root.add_state(self._unique("State"))

            diagram.create_graphics()

            assert diagram.get_statechart() == statechart
        finally:
            pkg.delete_from_project()

    def test_add_and_line(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("AndLinePkg"))
        try:
            statechart, diagram = self._fixture(pkg)
            root = statechart.root_state
            assert root is not None
            state = root.add_state(self._unique("AndState"))
            diagram.create_graphics()
            graphics = list(diagram.get_corresponding_graphic_elements(state))
            assert graphics
            source = graphics[0]
            assert isinstance(source, IRPGraphNode)

            # Live probe: the And line must cross the state's interior;
            # coordinates near the diagram origin create no orthogonal states.
            created = diagram.add_and_line(source, 50, 50, 50, 150)

            assert isinstance(created, IRPCollection)
            assert created.count >= 1
        finally:
            pkg.delete_from_project()
