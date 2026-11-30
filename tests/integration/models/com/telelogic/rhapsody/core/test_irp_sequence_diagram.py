"""Integration tests for IRPSequenceDiagram with live Rhapsody COM API.

Scope: only the two members ``IRPSequenceDiagram`` owns
(``get_logical_collaboration`` and ``get_related_use_cases``). The sequence
diagram fixture uses ``IRPPackage.add_sequence_diagram`` for setup only.

``get_related_use_cases`` is documented "For internal use only"; no public
API attaches a use case to a sequence diagram, so its live case asserts the
documented empty collection rather than a populated relationship.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram


@pytest.mark.integration
class TestIRPSequenceDiagramIntegration:
    """Integration tests for IRPSequenceDiagram with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _diagram(pkg: IRPPackage) -> IRPSequenceDiagram:
        diagram = pkg.add_sequence_diagram(f"Sequence_{uuid.uuid4().hex[:8]}")
        assert isinstance(diagram, IRPSequenceDiagram)
        return diagram

    def test_get_logical_collaboration(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("LogicalCollabPkg"))
        try:
            diagram = self._diagram(pkg)

            collaboration = diagram.get_logical_collaboration()
            repeated_collaboration = diagram.get_logical_collaboration()

            assert isinstance(collaboration, IRPCollaboration)
            assert collaboration == repeated_collaboration
        finally:
            pkg.delete_from_project()

    def test_get_related_use_cases_returns_collection(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("RelatedUseCasesPkg"))
        try:
            diagram = self._diagram(pkg)

            related = diagram.get_related_use_cases()

            assert isinstance(related, IRPCollection)
            assert list(related) == []
        finally:
            pkg.delete_from_project()
