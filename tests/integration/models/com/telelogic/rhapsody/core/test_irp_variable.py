"""Integration tests for IRPVariable with live Rhapsody COM API.

IRPVariable is the typed base of IRPAttribute/IRPTag; these cases use a real
attribute as the concrete fixture and assert only IRPVariable's own members.
"""

import uuid
from typing import Tuple

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_attribute import IRPAttribute
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_value import IRPInstanceValue
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_literal_specification import IRPLiteralSpecification
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPVariableIntegration:
    """Integration tests for IRPVariable with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _attribute(self, test_project: IRPProject) -> Tuple[IRPAttribute, IRPPackage]:
        package = test_project.add_package(self._unique("VarPkg"))
        owner = package.add_class(self._unique("VarOwner"))
        attribute = owner.add_attribute(self._unique("Attr"))
        return attribute, package

    def test_declaration(self, test_project: IRPProject) -> None:
        """The getter returns the on-the-fly declaration assigned through its setter."""
        attribute, package = self._attribute(test_project)
        try:
            attribute.declaration = "int*"
            assert attribute.declaration == "int*"
        finally:
            package.delete_from_project()

    def test_default_value(self, test_project: IRPProject) -> None:
        """The getter returns the default value assigned through its setter."""
        attribute, package = self._attribute(test_project)
        try:
            attribute.default_value = "42"
            assert attribute.default_value == "42"
        finally:
            package.delete_from_project()

    def test_type(self, test_project: IRPProject) -> None:
        """The getter returns the real classifier assigned through its setter."""
        attribute, package = self._attribute(test_project)
        try:
            classifier = package.add_class(self._unique("TypeCls"))
            attribute.type = classifier
            retrieved = attribute.type
            assert retrieved is not None and retrieved.name == classifier.name
        finally:
            package.delete_from_project()

    def test_value_specifications(self, test_project: IRPProject) -> None:
        """The getter returns the specification created by addStringDefaultValue."""
        attribute, package = self._attribute(test_project)
        try:
            specification = attribute.add_string_default_value("99")
            assert isinstance(specification, IRPLiteralSpecification)
            assert specification in list(attribute.value_specifications)
        finally:
            package.delete_from_project()

    def test_set_type_declaration(self, test_project: IRPProject) -> None:
        """setTypeDeclaration reuses a real classifier matching the given name."""
        attribute, package = self._attribute(test_project)
        try:
            classifier = package.add_class(self._unique("ExistingType"))
            attribute.set_type_declaration(classifier.name)
            retrieved = attribute.type
            assert retrieved is not None and retrieved.name == classifier.name
        finally:
            package.delete_from_project()

    def test_add_element_default_value(self, test_project: IRPProject) -> None:
        """The added model-element value appears in the variable's specifications."""
        attribute, package = self._attribute(test_project)
        try:
            element = package.add_class(self._unique("DefaultValue"))
            specification = attribute.add_element_default_value(element)
            assert isinstance(specification, IRPInstanceValue)
            assert specification in list(attribute.value_specifications)
        finally:
            package.delete_from_project()
