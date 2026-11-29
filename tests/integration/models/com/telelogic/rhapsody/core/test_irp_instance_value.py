"""Live integration coverage for IRPInstanceValue's owned ``value`` property."""

import uuid

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_value import IRPInstanceValue
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


def test_value(test_project: IRPProject) -> None:
    suffix = uuid.uuid4().hex
    package = test_project.add_package(f"InstanceValuePkg_{suffix}")
    holder = package.add_class(f"Holder_{suffix}")
    try:
        attribute = holder.add_attribute(f"attr_{suffix}")
        attribute.multiplicity = "0..*"
        target = package.add_class(f"Target_{suffix}")
        value = attribute.add_element_default_value(target)
        assert isinstance(value, IRPInstanceValue)
        retrieved = value.value
        assert retrieved is not None
        assert retrieved.name == target.name
    finally:
        package.delete_from_project()
