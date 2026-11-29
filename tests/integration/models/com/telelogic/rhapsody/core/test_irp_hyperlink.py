"""Integration tests for IRPHyperLink's owned members.

No documented API creates an authentic ``HyperLink`` element: the COM catalog
exposes no hyperlink factory, ``setDescriptionAndHyperlinks`` rejects the
available RTF/collection combinations with ``-2147024809``, and
``setDescriptionHTML`` is a JavaDoc "Not implemented" stub. The four cases
below are user-approved skips (2026-11-29), not passing tests; exact catalog
bindings are retained and the blockers stay open in issue #202.
"""

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPHyperLinkIntegration:
    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_url_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: the URL property round-trips on a real hyperlink."""
        package = test_project.add_package("HyperLinkUrl")
        try:
            source = package.add_class("LinkSource")
            assert isinstance(source, IRPClass)
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_target_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: the target property resolves a real model element."""
        package = test_project.add_package("HyperLinkTarget")
        try:
            target = package.add_class("LinkTarget")
            assert isinstance(target, IRPClass)
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_get_display_option_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: getDisplayOption returns the real hyperlink display mode."""
        package = test_project.add_package("HyperLinkGetDisplay")
        try:
            source = package.add_class("LinkSourceGet")
            assert isinstance(source, IRPClass)
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "User-approved 2026-11-29: no live HyperLink fixture. "
            "setDescriptionAndHyperlinks rejects RTF/collection with COM -2147024809; "
            "no COM hyperlink factory exists. See P0 blocker ledger and issue #202."
        )
    )
    def test_set_display_option_is_user_approved_skip(self, test_project: IRPProject) -> None:
        """Intended check: setDisplayOption updates the real hyperlink display mode."""
        package = test_project.add_package("HyperLinkSetDisplay")
        try:
            source = package.add_class("LinkSourceSet")
            assert isinstance(source, IRPClass)
        finally:
            package.delete_from_project()
