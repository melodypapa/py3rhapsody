"""Integration tests for IRPStructureDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that the
structure diagrams owned by a newly created class are wrapped by the registered
class. ``IRPUnit.structure_diagrams`` is used for fixture access only.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_structure_diagram import IRPStructureDiagram


@pytest.mark.integration
class TestIRPStructureDiagramIntegration:
    """Integration tests for IRPStructureDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_class_structure_diagrams_wrap_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("StructureDiagramPkg"))
        try:
            created_class = pkg.add_class(self._unique("Class"))
            # A fresh class owns no structure diagrams; create one so the
            # getter is exercised with a populated, real relationship.
            created_class.add_new_aggr("StructureDiagram", self._unique("StructureDiagram"))

            diagrams = list(created_class.structure_diagrams)

            assert diagrams
            assert all(isinstance(diagram, IRPStructureDiagram) for diagram in diagrams)
        finally:
            pkg.delete_from_project()
