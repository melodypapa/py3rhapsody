"""Integration tests for IRPObjectModelDiagram with live Rhapsody COM API.

Scope: the interface owns no members, so this module verifies that
``IRPPackage.add_object_model_diagram`` returns the registered wrapper class.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_object_model_diagram import IRPObjectModelDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPObjectModelDiagramIntegration:
    """Integration tests for IRPObjectModelDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_add_object_model_diagram_wraps_registered_class(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ObjectModelDiagramPkg"))
        try:
            diagram = pkg.add_object_model_diagram(self._unique("ObjectModelDiagram"))

            assert isinstance(diagram, IRPObjectModelDiagram)
        finally:
            pkg.delete_from_project()
