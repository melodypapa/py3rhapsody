"""Integration tests for IRPGraphicalProperty with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagrams import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_graphical_property import IRPGraphicalProperty
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPGraphicalPropertyIntegration:
    """Integration tests for IRPGraphicalProperty with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _property(self, pkg: IRPPackage, key: str, value: str) -> IRPGraphicalProperty:
        """Create a graph element with one custom graphical property and fetch it."""
        diagram = IRPDiagram(pkg.add_object_model_diagram(self._unique("GpDiagram"))._com)
        created_class = pkg.add_class(self._unique("GpClass"))
        node = diagram.add_new_node_for_element(created_class, 20, 20, 80, 50)
        node.add_property(key, "int", value)
        prop = node.get_graphical_property(key)
        assert isinstance(prop, IRPGraphicalProperty)
        return prop

    def test_key(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpKeyPkg"))
        try:
            key = self._unique("CustomKey")

            prop = self._property(pkg, key, "7")

            assert prop.key == key
        finally:
            pkg.delete_from_project()

    def test_value(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpValuePkg"))
        try:
            prop = self._property(pkg, self._unique("CustomKey"), "7")

            assert prop.value == "7"
        finally:
            pkg.delete_from_project()

    def test_interface_name(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpInterfacePkg"))
        try:
            prop = self._property(pkg, self._unique("CustomKey"), "7")

            assert prop.interface_name == "int"
        finally:
            pkg.delete_from_project()
