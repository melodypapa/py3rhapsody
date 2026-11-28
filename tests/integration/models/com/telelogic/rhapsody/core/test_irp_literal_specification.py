"""Live integration coverage for IRPLiteralSpecification's owned ``value`` property."""

import uuid

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_literal_specification import IRPLiteralSpecification
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


def test_value(test_project: IRPProject) -> None:
    suffix = uuid.uuid4().hex
    package = test_project.add_package(f"LiteralSpecPkg_{suffix}")
    test_class = package.add_class(f"LiteralSpecCls_{suffix}")
    try:
        attribute = test_class.add_attribute(f"attr_{suffix}")
        attribute.multiplicity = "0..*"
        literal = attribute.add_string_default_value("integration-value")
        assert isinstance(literal, IRPLiteralSpecification)
        assert literal.value == "integration-value"
    finally:
        package.delete_from_project()
