"""Integration tests for IRPAssociationRole's owned members.

No documented COM or JavaDoc API creates an authentic ``AssociationRole``:
``changeTo("AssociationRole")`` fails with ``-2147221494`` for both Class and
Object elements, and explicitly wrapping a real association's COM object makes
every owned member fault with ``-2147352573`` (Member not found). The three
cases below are user-approved skips (2026-11-29), not passing tests; exact
catalog bindings are retained and the blockers stay open in issue #202.
"""

import pytest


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
    def test_get_classifier_roles_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic AssociationRole fixture."""
        pytest.fail("No supported live AssociationRole fixture exists; keep this case skipped until one is available.")

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no documented AssociationRole fixture. "
            "changeTo('AssociationRole') returns COM -2147221494; an explicit "
            "association wrapper faults with -2147352573 (Member not found). "
            "See P0 blocker ledger and issue #202."
        )
    )
    def test_get_formal_relations_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic AssociationRole fixture."""
        pytest.fail("No supported live AssociationRole fixture exists; keep this case skipped until one is available.")

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no documented AssociationRole fixture. "
            "getRoleType is marked 'For internal use only' in JavaDoc; "
            "changeTo('AssociationRole') returns COM -2147221494. "
            "See P0 blocker ledger and issue #202."
        )
    )
    def test_role_type_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic AssociationRole fixture."""
        pytest.fail("No supported live AssociationRole fixture exists; keep this case skipped until one is available.")
