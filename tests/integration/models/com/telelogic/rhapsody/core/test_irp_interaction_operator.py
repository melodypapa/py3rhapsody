"""Integration tests for IRPInteractionOperator with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interaction_operator import IRPInteractionOperator
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPInteractionOperatorIntegration:
    """Integration tests for IRPInteractionOperator with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _operator(self, pkg: IRPPackage) -> IRPInteractionOperator:
        diagram = pkg.add_collaboration_diagram(self._unique("OperatorDiagram"))
        collaboration = IRPCollaboration(diagram.get_logical_collaboration()._com)
        operator = collaboration.add_interaction_operator()
        assert isinstance(operator, IRPInteractionOperator)
        return operator

    def test_interaction_operands(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("OperatorOperandsPkg"))
        try:
            operator = self._operator(pkg)

            # Live contract (2026-11-30): a fresh operator has no operands;
            # no documented COM/Java member creates one programmatically.
            assert operator.interaction_operands.count == 0
        finally:
            pkg.delete_from_project()

    def test_interaction_type(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("OperatorTypePkg"))
        try:
            operator = self._operator(pkg)

            operator.interaction_type = "loop"

            assert operator.interaction_type == "loop"
        finally:
            pkg.delete_from_project()
