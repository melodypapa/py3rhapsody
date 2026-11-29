"""Integration tests for IRPPanelDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that
``IRPPackage.add_panel_diagram`` returns the registered wrapper class.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_panel_diagram import IRPPanelDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPPanelDiagramIntegration:
    """Integration tests for IRPPanelDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_add_panel_diagram_wraps_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("PanelDiagramPkg"))
        try:
            diagram = pkg.add_panel_diagram(self._unique("PanelDiagram"))

            assert isinstance(diagram, IRPPanelDiagram)
        finally:
            pkg.delete_from_project()
