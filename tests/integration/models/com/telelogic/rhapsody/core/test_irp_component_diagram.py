"""Integration tests for IRPComponentDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that
``IRPPackage.add_component_diagram`` returns the registered wrapper class.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component_diagram import IRPComponentDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPComponentDiagramIntegration:
    """Integration tests for IRPComponentDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_add_component_diagram_wraps_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ComponentDiagramPkg"))
        try:
            diagram = pkg.add_component_diagram(self._unique("ComponentDiagram"))

            assert isinstance(diagram, IRPComponentDiagram)
        finally:
            pkg.delete_from_project()
