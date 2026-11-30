"""Integration tests for IRPCollaborationDiagram with live Rhapsody COM API.

Scope: only the member ``IRPCollaborationDiagram`` owns
(``get_logical_collaboration``). The collaboration diagram fixture is created
through ``IRPPackage.add_collaboration_diagram`` for setup only.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration_diagram import IRPCollaborationDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPCollaborationDiagramIntegration:
    """Integration tests for IRPCollaborationDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _diagram(pkg: IRPPackage) -> IRPCollaborationDiagram:
        diagram = pkg.add_collaboration_diagram(f"Collaboration_{uuid.uuid4().hex[:8]}")
        assert isinstance(diagram, IRPCollaborationDiagram)
        return diagram

    def test_get_logical_collaboration(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("CollabDiagramPkg"))
        try:
            diagram = self._diagram(pkg)

            collaboration = diagram.get_logical_collaboration()
            repeated_collaboration = diagram.get_logical_collaboration()

            assert isinstance(collaboration, IRPCollaboration)
            assert collaboration == repeated_collaboration
        finally:
            pkg.delete_from_project()
