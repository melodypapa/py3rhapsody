"""Integration tests for IRPAssociationRole's owned members.

No documented COM or JavaDoc API creates an authentic ``AssociationRole``:
``changeTo("AssociationRole")`` fails with ``-2147221494`` for both Class and
Object elements, and explicitly wrapping a real association's COM object makes
every owned member fault with ``-2147352573`` (Member not found). The three
cases below are user-approved skips (2026-11-29), not passing tests; exact
catalog bindings are retained and the blockers stay open in issue #202.
"""

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPAssociationRoleIntegration:
    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no documented AssociationRole fixture. "
            "changeTo('AssociationRole') returns COM -2147221494; an explicit "
            "association wrapper faults with -2147352573 (Member not found). "
            "See P0 blocker ledger and issue #202."
        )
    )
    def test_get_classifier_roles_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: the getter returns the real classifier roles linked by the role."""
        package = test_project.add_package("AssociationRoleClassifierRoles")
        try:
            source = package.add_class("RoleSource")
            target = package.add_class("RoleTarget")
            assert isinstance(source, IRPClass) and isinstance(target, IRPClass)
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no documented AssociationRole fixture. "
            "changeTo('AssociationRole') returns COM -2147221494; an explicit "
            "association wrapper faults with -2147352573 (Member not found). "
            "See P0 blocker ledger and issue #202."
        )
    )
    def test_get_formal_relations_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: the getter returns the real association ends of the role."""
        package = test_project.add_package("AssociationRoleFormalRelations")
        try:
            source = package.add_class("FormalSource")
            target = package.add_class("FormalTarget")
            assert isinstance(source, IRPClass) and isinstance(target, IRPClass)
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no documented AssociationRole fixture. "
            "getRoleType is marked 'For internal use only' in JavaDoc; "
            "changeTo('AssociationRole') returns COM -2147221494. "
            "See P0 blocker ledger and issue #202."
        )
    )
    def test_role_type_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: the read-only property resolves the real role-type classifier."""
        package = test_project.add_package("AssociationRoleType")
        try:
            role_type = package.add_class("RoleType")
            assert isinstance(role_type, IRPClass)
        finally:
            package.delete_from_project()
