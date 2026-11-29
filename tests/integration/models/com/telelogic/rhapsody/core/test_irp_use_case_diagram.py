"""Integration tests for IRPUseCaseDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that
``IRPPackage.add_use_case_diagram`` returns the registered wrapper class.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_use_case_diagram import IRPUseCaseDiagram


@pytest.mark.integration
class TestIRPUseCaseDiagramIntegration:
    """Integration tests for IRPUseCaseDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_add_use_case_diagram_wraps_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("UseCaseDiagramPkg"))
        try:
            diagram = pkg.add_use_case_diagram(self._unique("UseCaseDiagram"))

            assert isinstance(diagram, IRPUseCaseDiagram)
        finally:
            pkg.delete_from_project()
