"""Integration tests for IRPTag with live Rhapsody COM API."""

import uuid
from typing import Tuple

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag import IRPTag


@pytest.mark.integration
class TestIRPTagIntegration:
    """Integration tests for IRPTag with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _local_tag(test_project: IRPProject) -> Tuple[IRPTag, IRPPackage]:
        package = test_project.add_package(f"TagPkg_{uuid.uuid4().hex[:8]}")
        owner = package.add_class(f"TagOwner_{uuid.uuid4().hex[:8]}")
        tag = owner.add_new_aggr("Tag", f"Tag_{uuid.uuid4().hex[:8]}")
        assert isinstance(tag, IRPTag)
        return tag, package

    def test_value(self, test_project: IRPProject) -> None:
        """The getter returns the value assigned through its setter."""
        tag, package = self._local_tag(test_project)
        try:
            tag.value = self._unique("value")
            assert tag.value.startswith("value_")
        finally:
            package.delete_from_project()

    def test_multiplicity(self, test_project: IRPProject) -> None:
        """The getter returns the multiplicity assigned through its setter."""
        tag, package = self._local_tag(test_project)
        try:
            tag.multiplicity = "0..*"
            assert tag.multiplicity == "0..*"
        finally:
            package.delete_from_project()

    def test_tag_meta_class(self, test_project: IRPProject) -> None:
        """The getter returns the meta class assigned through its setter."""
        tag, package = self._local_tag(test_project)
        try:
            tag.tag_meta_class = "Class"
            assert tag.tag_meta_class == "Class"
        finally:
            package.delete_from_project()

    def test_from_profile(self, test_project: IRPProject) -> None:
        """A tag defined in a profile reports that profile as its origin."""
        profile = test_project.add_profile(self._unique("Profile"))
        try:
            tag = profile.add_new_aggr("Tag", self._unique("ProfileTag"))
            assert isinstance(tag, IRPTag)
            origin = tag.from_profile
            assert origin is not None and origin.name == profile.name
        finally:
            profile.delete_from_project()

    def test_base(self, test_project: IRPProject) -> None:
        """No documented API yields a base tag; observed 2026-11-30 as None for local, profile and stereotype tags."""
        tag, package = self._local_tag(test_project)
        try:
            assert tag.base is None
        finally:
            package.delete_from_project()

    def test_set_tag_context_value(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication) -> None:
        """The two-argument form binds a real target element as the tag's value."""
        tag, package = self._local_tag(test_project)
        try:
            target = package.add_class(self._unique("Target"))
            elements = rhapsody_app.create_new_collection()
            elements.add_item(target)
            multiplicities = rhapsody_app.create_new_collection()
            multiplicities.set_size(1)
            multiplicities.set_string(1, "1")
            tag.set_tag_context_value(elements, multiplicities)
            assert tag.get_value_specifications().count == 1
        finally:
            package.delete_from_project()
