"""Integration tests for IRPTimingDiagram with live Rhapsody COM API.

Scope: only the member ``IRPTimingDiagram`` owns (``is_elaborated``). The timing
diagram fixture is created through ``IRPPackage.add_timing_diagram`` for setup
only.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_timing_diagram import IRPTimingDiagram


@pytest.mark.integration
class TestIRPTimingDiagramIntegration:
    """Integration tests for IRPTimingDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _diagram(pkg: IRPPackage) -> IRPTimingDiagram:
        diagram = pkg.add_timing_diagram(f"Timing_{uuid.uuid4().hex[:8]}")
        assert isinstance(diagram, IRPTimingDiagram)
        return diagram

    def test_is_elaborated(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("TimingPkg"))
        try:
            diagram = self._diagram(pkg)
            original = diagram.is_elaborated
            try:
                diagram.is_elaborated = 1
                assert diagram.is_elaborated == 1
            finally:
                diagram.is_elaborated = original
        finally:
            pkg.delete_from_project()
