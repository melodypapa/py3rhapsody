"""Integration tests for IRPConnector with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_connector import IRPConnector
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_flowchart import IRPFlowchart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interactions import IRPTransition
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart import IRPStatechart


@pytest.mark.integration
class TestIRPConnectorIntegration:
    """Integration tests for IRPConnector with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _statechart(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPStatechart]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        classifier = package.add_class(self._unique(f"{prefix}Class"))
        statechart = classifier.add_statechart()
        assert statechart is not None
        return package, statechart

    def _connector(self, statechart: IRPStatechart, connector_type: str) -> IRPConnector:
        root_state = statechart.root_state
        assert root_state is not None
        connector = root_state.add_connector(connector_type)
        assert isinstance(connector, IRPConnector)
        return connector

    def test_connector_type(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnType")
        try:
            connector = self._connector(statechart, "Junction")

            assert connector.connector_type == "Junction"
        finally:
            package.delete_from_project()

    def test_create_default_transition(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnDefault")
        try:
            root_state = statechart.root_state
            assert root_state is not None
            connector = self._connector(statechart, "Condition")

            transition = connector.create_default_transition(root_state)

            assert isinstance(transition, IRPTransition)
        finally:
            package.delete_from_project()

    def test_get_derived_in_edges(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnIn")
        try:
            root_state = statechart.root_state
            assert root_state is not None
            source_state = root_state.add_state(self._unique("SourceState"))
            connector = self._connector(statechart, "Junction")
            source_state.add_transition(connector)

            assert connector.get_derived_in_edges().count == 1
        finally:
            package.delete_from_project()

    def test_get_derived_out_edge(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnOut")
        try:
            root_state = statechart.root_state
            assert root_state is not None
            target_state = root_state.add_state(self._unique("TargetState"))
            connector = self._connector(statechart, "Junction")
            transition = connector.add_transition(target_state)

            assert connector.get_derived_out_edge() == transition
        finally:
            package.delete_from_project()

    def test_get_its_swimlane(self, test_project: IRPProject) -> None:
        package = test_project.add_package(self._unique("ConnSwimlanePkg"))
        classifier = package.add_class(self._unique("ConnSwimlaneClass"))
        flowchart = classifier.add_activity_diagram()
        assert isinstance(flowchart, IRPFlowchart)
        try:
            swimlane = flowchart.add_swimlane(self._unique("Lane"))
            connector = self._connector(flowchart, "Junction")
            connector.set_its_swimlane(swimlane)

            assert connector.get_its_swimlane() == swimlane
        finally:
            package.delete_from_project()

    def test_set_its_swimlane(self, test_project: IRPProject) -> None:
        package = test_project.add_package(self._unique("ConnSetSwimlanePkg"))
        classifier = package.add_class(self._unique("ConnSetSwimlaneClass"))
        flowchart = classifier.add_activity_diagram()
        try:
            swimlane = flowchart.add_swimlane(self._unique("Lane"))
            connector = self._connector(flowchart, "Junction")

            connector.set_its_swimlane(swimlane)

            assert connector.get_its_swimlane() == swimlane
        finally:
            package.delete_from_project()

    def test_get_of_state(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnOfState")
        try:
            root_state = statechart.root_state
            assert root_state is not None
            connector = self._connector(statechart, "History")
            connector.set_of_state(root_state)

            assert connector.get_of_state() == root_state
        finally:
            package.delete_from_project()

    def test_set_of_state(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnSetOfState")
        try:
            root_state = statechart.root_state
            assert root_state is not None
            connector = self._connector(statechart, "History")

            connector.set_of_state(root_state)

            assert connector.get_of_state() == root_state
        finally:
            package.delete_from_project()

    def test_is_condition_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnCondition")
        try:
            assert self._connector(statechart, "Condition").is_condition_connector() == 1
        finally:
            package.delete_from_project()

    def test_is_diagram_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnDiagram")
        try:
            assert self._connector(statechart, "Condition").is_diagram_connector() == 0
        finally:
            package.delete_from_project()

    def test_is_fork_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnFork")
        try:
            assert self._connector(statechart, "Fork").is_fork_connector() == 1
        finally:
            package.delete_from_project()

    def test_is_history_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnHistory")
        try:
            assert self._connector(statechart, "History").is_history_connector() == 1
        finally:
            package.delete_from_project()

    def test_is_join_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnJoin")
        try:
            assert self._connector(statechart, "Join").is_join_connector() == 1
        finally:
            package.delete_from_project()

    def test_is_junction_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnJunction")
        try:
            assert self._connector(statechart, "Junction").is_junction_connector() == 1
        finally:
            package.delete_from_project()

    def test_is_stub_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnStub")
        try:
            assert self._connector(statechart, "Condition").is_stub_connector() == 0
        finally:
            package.delete_from_project()

    def test_is_termination_connector(self, test_project: IRPProject) -> None:
        package, statechart = self._statechart(test_project, "ConnTermination")
        try:
            assert self._connector(statechart, "Termination").is_termination_connector() == 1
        finally:
            package.delete_from_project()
