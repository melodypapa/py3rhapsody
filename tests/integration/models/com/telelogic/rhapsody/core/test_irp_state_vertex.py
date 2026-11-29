"""Live integration tests for the JavaDoc-owned IRPStateVertex API."""

import uuid
from typing import Tuple

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex import IRPStateVertex
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart import IRPStatechart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statemachine import IRPState
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_transition import IRPTransition


@pytest.mark.integration
class TestIRPStateVertexIntegration:
    """Exercise state-vertex-owned behavior with objects from a live project."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex}"

    def _create_statechart(self, project: IRPProject, prefix: str) -> Tuple[IRPPackage, IRPClass, IRPStatechart, IRPState]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        classifier = package.add_class(self._unique(f"{prefix}Class"))
        statechart = classifier.add_statechart()
        assert statechart is not None
        root_state = statechart.root_state
        assert root_state is not None
        return package, classifier, statechart, root_state

    def test_add_transition_creates_outgoing_transition(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "AddTransition")
        try:
            source = root_state.add_state(self._unique("Source"))
            target = root_state.add_state(self._unique("Target"))

            transition = source.add_transition(target)

            assert isinstance(transition, IRPTransition)
            assert transition in list(source.get_out_transitions())
            assert transition in list(target.get_in_transitions())
        finally:
            package.delete_from_project()

    def test_add_flow_creates_outgoing_flow(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "AddFlow")
        try:
            source = root_state.add_state(self._unique("FlowSource"))
            target = root_state.add_state(self._unique("FlowTarget"))

            flow = source.add_flow("ControlFlow", target)

            assert isinstance(flow, IRPTransition)
            assert flow in list(source.get_out_transitions())
        finally:
            package.delete_from_project()

    def test_delete_transition_removes_outgoing_transition(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "DeleteTransition")
        try:
            source = root_state.add_state(self._unique("DeleteSource"))
            target = root_state.add_state(self._unique("DeleteTarget"))
            transition = source.add_transition(target)
            assert transition in list(source.get_out_transitions())

            source.delete_transition(transition)

            assert transition not in list(source.get_out_transitions())
        finally:
            package.delete_from_project()

    def test_get_in_transitions_contains_created_transition(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "InTransitions")
        try:
            source = root_state.add_state(self._unique("InSource"))
            target = root_state.add_state(self._unique("InTarget"))
            transition = source.add_transition(target)

            incoming = target.get_in_transitions()

            assert isinstance(incoming, IRPCollection)
            assert transition in list(incoming)
        finally:
            package.delete_from_project()

    def test_get_out_transitions_contains_created_transition(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "OutTransitions")
        try:
            source = root_state.add_state(self._unique("OutSource"))
            target = root_state.add_state(self._unique("OutTarget"))
            transition = source.add_transition(target)

            outgoing = source.get_out_transitions()

            assert isinstance(outgoing, IRPCollection)
            assert transition in list(outgoing)
        finally:
            package.delete_from_project()

    def test_parent(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "Parent")
        try:
            child = root_state.add_state(self._unique("ParentChild"))

            assert child.parent == root_state
        finally:
            package.delete_from_project()

    def test_parent_setter_moves_state(self, test_project: IRPProject) -> None:
        package, _, _, root_state = self._create_statechart(test_project, "SetParent")
        try:
            new_parent = root_state.add_state(self._unique("NewParent"))
            child = root_state.add_state(self._unique("MovedChild"))

            cast_child: IRPStateVertex = child
            cast_child.parent = new_parent

            assert child.parent == new_parent
        finally:
            package.delete_from_project()
