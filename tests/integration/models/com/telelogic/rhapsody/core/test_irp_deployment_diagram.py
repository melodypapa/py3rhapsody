"""Integration tests for IRPDeploymentDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that
``IRPPackage.add_deployment_diagram`` returns the registered wrapper class.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_deployment_diagram import IRPDeploymentDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPDeploymentDiagramIntegration:
    """Integration tests for IRPDeploymentDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_add_deployment_diagram_wraps_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("DeploymentDiagramPkg"))
        try:
            diagram = pkg.add_deployment_diagram(self._unique("DeploymentDiagram"))

            assert isinstance(diagram, IRPDeploymentDiagram)
        finally:
            pkg.delete_from_project()
