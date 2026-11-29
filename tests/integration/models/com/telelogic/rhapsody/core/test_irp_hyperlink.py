"""Integration tests for IRPHyperLink's owned members.

No documented API creates an authentic ``HyperLink`` element: the COM catalog
exposes no hyperlink factory, ``setDescriptionAndHyperlinks`` rejects the
available RTF/collection combinations with ``-2147024809``, and
``setDescriptionHTML`` is a JavaDoc "Not implemented" stub. The four cases
below are user-approved skips (2026-11-29), not passing tests; exact catalog
bindings are retained and the blockers stay open in issue #202.
"""

import pytest


@pytest.mark.integration
class TestIRPHyperLinkIntegration:
    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_url_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic HyperLink fixture."""
        pytest.fail("No supported live HyperLink fixture exists; keep this case skipped until one is available.")

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_target_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic HyperLink fixture."""
        pytest.fail("No supported live HyperLink fixture exists; keep this case skipped until one is available.")

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_get_display_option_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic HyperLink fixture."""
        pytest.fail("No supported live HyperLink fixture exists; keep this case skipped until one is available.")

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_set_display_option_is_user_approved_skip(self) -> None:
        """Guard against reporting a pass without an authentic HyperLink fixture."""
        pytest.fail("No supported live HyperLink fixture exists; keep this case skipped until one is available.")
