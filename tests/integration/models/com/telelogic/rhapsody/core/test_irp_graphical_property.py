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

    def _property(self, pkg: IRPPackage) -> IRPGraphicalProperty:
        """Return a built-in graphical property from a live class node."""
        diagram = IRPDiagram(pkg.add_object_model_diagram(self._unique("GpDiagram"))._com)
        created_class = pkg.add_class(self._unique("GpClass"))
        node = diagram.add_new_node_for_element(created_class, 20, 20, 80, 50)
        properties = node.get_all_graphical_properties()
        for index in range(1, properties.count + 1):
            prop = IRPGraphicalProperty(properties.get_item(index))
            if prop.key == "AttributesDisplay":
                return prop
        raise AssertionError("class node has no AttributesDisplay graphical property")

    def test_key(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpKeyPkg"))
        try:
            prop = self._property(pkg)

            assert prop.key == "AttributesDisplay"
        finally:
            pkg.delete_from_project()

    def test_value(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpValuePkg"))
        try:
            prop = self._property(pkg)

            assert prop.value == "Explicit"
        finally:
            pkg.delete_from_project()

    @pytest.mark.xfail(
        reason="pywin32 authority lists interfaceName as a property, but this Rhapsody runtime omits it from IRPGraphicalProperty dispatch objects.",
        strict=False,
    )
    def test_interface_name(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("GpInterfacePkg"))
        try:
            prop = self._property(pkg)

            assert prop.interface_name == "IRPGraphicalProperty"
        finally:
            pkg.delete_from_project()
