import uuid
from typing import Tuple

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGeneralization
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPGeneralizationIntegration:
    """Integration tests for IRPGeneralization with live Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _create_package(project: IRPProject, name: str) -> IRPPackage:
        pkg = project.add_package(name)
        assert pkg is not None and isinstance(pkg, IRPPackage)
        return pkg

    def test_create_generalization(self, test_project: IRPProject) -> None:
        pkg_name = self._unique("GenPkg")
        parent_name = self._unique("Parent")
        child_name = self._unique("Child")
        pkg = self._create_package(test_project, pkg_name)
        parent = pkg.add_class(parent_name)
        child = pkg.add_class(child_name)
        try:
            child.add_generalization(parent)
            gen = child.find_generalization(parent_name)
            assert gen is not None
            assert isinstance(gen, IRPGeneralization)
            assert gen.meta_class == "Generalization"
            assert gen.base_class == parent
        finally:
            pkg.delete_from_project()

    @staticmethod
    def _generalization(test_project: IRPProject, prefix: str) -> Tuple[IRPPackage, IRPClass, IRPClass, IRPGeneralization]:
        package = TestIRPGeneralizationIntegration._create_package(test_project, f"{prefix}Pkg_{uuid.uuid4().hex[:8]}")
        base = package.add_class(f"{prefix}Base_{uuid.uuid4().hex[:8]}")
        derived = package.add_class(f"{prefix}Derived_{uuid.uuid4().hex[:8]}")
        derived.add_generalization(base)
        generalizations = list(derived.generalizations)
        assert len(generalizations) == 1
        return package, base, derived, generalizations[0]

    def test_base_class_and_derived_class_identity(self, test_project: IRPProject) -> None:
        package, base, derived, generalization = self._generalization(test_project, "Identity")
        try:
            assert generalization.base_class == base
            assert generalization.derived_class == derived
        finally:
            package.delete_from_project()

    def test_visibility_and_is_virtual_round_trip(self, test_project: IRPProject) -> None:
        package, _base, _derived, generalization = self._generalization(test_project, "Flags")
        try:
            assert isinstance(generalization.visibility, str)
            generalization.visibility = "private"
            assert generalization.visibility == "private"
            generalization.is_virtual = 1
            assert generalization.is_virtual == 1
            generalization.is_virtual = 0
            assert generalization.is_virtual == 0
        finally:
            package.delete_from_project()

    def test_extension_point_is_empty_string_on_a_fresh_generalization(self, test_project: IRPProject) -> None:
        """JavaDoc declares IRPExtensionPoint but COM exposes a string; the exact
        catalog property is retained and its setter is a recorded live blocker.
        """
        package, _base, _derived, generalization = self._generalization(test_project, "ExtPoint")
        try:
            assert generalization.extension_point == ""
        finally:
            package.delete_from_project()
