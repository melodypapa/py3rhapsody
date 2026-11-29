"""Live integration coverage for the IRPValueSpecification base wrapper."""

import uuid

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_value_specification import IRPValueSpecification


def test_concrete_value_specification_resolves_to_base(test_project: IRPProject) -> None:
    """A real literal default value resolves to the declared base wrapper."""
    suffix = uuid.uuid4().hex
    package = test_project.add_package(f"ValueSpecPkg_{suffix}")
    holder = package.add_class(f"Holder_{suffix}")
    try:
        attribute = holder.add_attribute(f"attr_{suffix}")
        attribute.multiplicity = "0..*"
        literal = attribute.add_string_default_value("base-value")
        assert isinstance(literal, IRPValueSpecification)
    finally:
        package.delete_from_project()
