"""Integration coverage for IRPState and IRPStateVertex owned members."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statechart import IRPStatechart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statemachine import IRPState


@pytest.mark.integration
class TestIRPStateIntegration:
    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_create_nested_statechart_warns_and_returns_statechart(self, test_project: IRPProject) -> None:
        package = test_project.add_package(self._unique("NestedStatePkg"))
        try:
            classifier = package.add_class(self._unique("NestedStateClass"))
            chart = classifier.add_statechart()
            assert chart is not None
            root = chart.root_state
            assert root is not None
            state = root.add_state(self._unique("NestedState"))
            assert isinstance(state, IRPState)

            with pytest.warns(DeprecationWarning, match="createSubStatechart"):
                nested = state.create_nested_statechart()

            assert isinstance(nested, IRPStatechart)
            assert nested.name
        finally:
            package.delete_from_project()
