"""Fake-COM unit tests for IRPInstanceValue."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_value import IRPInstanceValue
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_is_registered() -> None:
    fake = make_fake_element("InstanceValue")
    assert isinstance(IRPModelElement.wrap(fake), IRPInstanceValue)


def test_value_returns_wrapped_element() -> None:
    target = make_fake_element("Class", properties={"name": "Target"})
    fake = make_fake_element("InstanceValue", properties={"value": target})
    result = IRPInstanceValue(fake).value
    assert result is not None
    assert result.name == "Target"


def test_value_setter_delegates_to_com_property() -> None:
    fake = make_fake_element("InstanceValue")
    target = make_fake_element("Class")
    IRPInstanceValue(fake).value = IRPModelElement(target)
    assert fake.value is target
