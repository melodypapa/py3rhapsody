"""Integration tests for IRPGuard with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_guard import IRPGuard
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPGuardIntegration:
    """Integration tests for IRPGuard with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _guard(self, test_project: IRPProject) -> tuple[IRPPackage, IRPGuard]:
        package = test_project.add_package(self._unique("GuardPkg"))
        classifier = package.add_class(self._unique("GuardClass"))
        statechart = classifier.add_statechart()
        assert statechart is not None
        statechart.create_graphics()
        root_state = statechart.root_state
        assert root_state is not None
        source_state = root_state.add_state(self._unique("GuardSource"))
        target_state = root_state.add_state(self._unique("GuardTarget"))
        transition = source_state.add_transition(target_state)
        guard = transition.set_its_guard("x > 0")
        assert isinstance(guard, IRPGuard)
        return package, guard

    def test_body(self, test_project: IRPProject) -> None:
        package, guard = self._guard(test_project)
        try:
            guard.body = "x > 1"

            assert guard.body == "x > 1"
        finally:
            package.delete_from_project()
