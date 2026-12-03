"""Integration tests for IRPInteractionOperand with live Rhapsody COM API."""

import uuid
from typing import cast

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interaction_operand import IRPInteractionOperand
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPInteractionOperandIntegration:
    """Integration tests for IRPInteractionOperand with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _operand(self, pkg: IRPPackage) -> IRPInteractionOperand:
        diagram = pkg.add_collaboration_diagram(self._unique("OperandDiagram"))
        collaboration = IRPCollaboration(diagram.get_logical_collaboration()._com)
        operator = collaboration.add_interaction_operator()
        operands = operator.interaction_operands
        assert operands.count >= 1
        operand = cast(IRPInteractionOperand, operands[0])
        assert isinstance(operand, IRPInteractionOperand)
        return operand

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: a fresh interaction operator has zero operands and "
            "no documented COM or Java API creates one programmatically (COM + Java probes "
            "agree). Exact catalog bindings retained; issue #202."
        )
    )
    def test_contained_messages(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("OperandMessagesPkg"))
        try:
            operand = self._operand(pkg)

            assert operand.contained_messages.count == 0
        finally:
            pkg.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: a fresh interaction operator has zero operands and "
            "no documented COM or Java API creates one programmatically (COM + Java probes "
            "agree). Exact catalog bindings retained; issue #202."
        )
    )
    def test_interaction_constraint(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("OperandConstraintPkg"))
        try:
            operand = self._operand(pkg)

            operand.interaction_constraint = "x > 0"

            assert operand.interaction_constraint == "x > 0"
        finally:
            pkg.delete_from_project()
