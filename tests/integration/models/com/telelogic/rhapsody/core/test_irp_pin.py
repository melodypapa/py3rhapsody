"""Integration tests for IRPPin with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_flowchart import IRPFlowchart
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPPinIntegration:
    """Live evidence for IRPPin; pin creation itself is a recorded P0 blocker."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _flowchart(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPFlowchart]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        classifier = package.add_class(self._unique(f"{prefix}Class"))
        flowchart = classifier.add_activity_diagram()
        assert isinstance(flowchart, IRPFlowchart)
        return package, flowchart

    def test_pin_creation_precondition_is_unavailable(self, test_project: IRPProject) -> None:
        """No documented API creates an IRPPin; the documented activity-parameter factory returns None."""
        package, flowchart = self._flowchart(test_project, "PinFactory")
        try:
            result = flowchart.add_activity_parameter(self._unique("PinParameter"))

            assert result is None
        finally:
            package.delete_from_project()
