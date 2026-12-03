"""Integration tests for IRPConstraint with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_constraint import IRPConstraint
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPConstraintIntegration:
    """Integration tests for IRPConstraint with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_constraints_by_me(self, test_project: IRPProject) -> None:
        package = test_project.add_package(self._unique("ConstraintPkg"))
        try:
            target = package.add_class(self._unique("AffectedClass"))
            constraint = package.add_new_aggr("Constraint", self._unique("Constraint"))
            assert isinstance(constraint, IRPConstraint)

            constraint.add_anchor(target)

            assert target in list(constraint.constraints_by_me)
        finally:
            package.delete_from_project()

    def test_constraints_by_me_empty_state(self, test_project: IRPProject) -> None:
        package = test_project.add_package(self._unique("ConstraintPkg"))
        try:
            constraint = package.add_new_aggr("Constraint", self._unique("Constraint"))
            assert isinstance(constraint, IRPConstraint)
            assert len(list(constraint.constraints_by_me)) == 0
        finally:
            package.delete_from_project()
