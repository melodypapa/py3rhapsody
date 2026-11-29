"""Fake-COM unit tests for IRPInstanceSlot."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_slot import IRPInstanceSlot
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_is_registered() -> None:
    fake = make_fake_element("InstanceSlot")
    assert isinstance(IRPModelElement.wrap(fake), IRPInstanceSlot)


def test_add_element_value_delegates_and_wraps() -> None:
    fake = make_fake_element("InstanceSlot")
    val = make_fake_element("Class")
    result = make_fake_element("InstanceValue", properties={"name": "iv"})
    fake.addElementValue.return_value = result
    wrapped = IRPInstanceSlot(fake).add_element_value(IRPModelElement(val))
    assert wrapped.name == "iv"
    fake.addElementValue.assert_called_once_with(val)


def test_add_string_value_delegates_and_wraps() -> None:
    fake = make_fake_element("InstanceSlot")
    result = make_fake_element("LiteralSpecification", properties={"name": "ls"})
    fake.addStringValue.return_value = result
    wrapped = IRPInstanceSlot(fake).add_string_value("hello")
    assert wrapped.name == "ls"
    fake.addStringValue.assert_called_once_with("hello")


def test_slot_property_returns_wrapped_element() -> None:
    prop = make_fake_element("Attribute", properties={"name": "attr"})
    fake = make_fake_element("InstanceSlot", properties={"slotProperty": prop})
    result = IRPInstanceSlot(fake).slot_property
    assert result is not None
    assert result.name == "attr"


def test_slot_property_setter_delegates_to_com_property() -> None:
    fake = make_fake_element("InstanceSlot")
    prop = make_fake_element("Attribute")
    IRPInstanceSlot(fake).slot_property = IRPModelElement(prop)
    assert fake.slotProperty is prop


def test_values_returns_collection() -> None:
    value = make_fake_element("InstanceValue", properties={"name": "v"})
    fake = make_fake_element("InstanceSlot", properties={"values": make_fake_collection([value])})
    result = IRPInstanceSlot(fake).values
    assert isinstance(result, IRPCollection)
    assert [item.name for item in result] == ["v"]
