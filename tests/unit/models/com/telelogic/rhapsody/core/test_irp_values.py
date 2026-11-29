"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_values classes."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import (
    IRPInstanceSlot,
    IRPInstanceValue,
    IRPValueSpecification,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestRPInstanceSlot:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("InstanceSlot", properties={"name": "Slot1"})
        slot = IRPInstanceSlot(fake)
        assert isinstance(slot, IRPModelElement)
        assert slot.name == "Slot1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("InstanceSlot", properties={"name": "Slot1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInstanceSlot)

    def test_add_element_value_delegates_and_wraps(self) -> None:
        fake = make_fake_element("InstanceSlot")
        val = make_fake_element("Class", properties={"name": "Cls1"})
        result = make_fake_element("InstanceValue", properties={"name": "IV1"})
        fake.addElementValue.return_value = result
        slot = IRPInstanceSlot(fake)
        wrapped = slot.add_element_value(IRPModelElement(val))
        assert wrapped.name == "IV1"
        fake.addElementValue.assert_called_once_with(val)

    def test_add_string_value_delegates_and_wraps(self) -> None:
        fake = make_fake_element("InstanceSlot")
        result = make_fake_element("LiteralSpecification", properties={"name": "LS1"})
        fake.addStringValue.return_value = result
        slot = IRPInstanceSlot(fake)
        wrapped = slot.add_string_value("hello")
        assert wrapped.name == "LS1"
        fake.addStringValue.assert_called_once_with("hello")

    def test_get_slot_property_wraps_result(self) -> None:
        fake = make_fake_element("InstanceSlot")
        prop = make_fake_element("Attribute", properties={"name": "attr1"})
        fake.getSlotProperty.return_value = prop
        slot = IRPInstanceSlot(fake)
        wrapped = slot.get_slot_property()
        assert wrapped is not None and wrapped.name == "attr1"

    def test_get_values_returns_collection(self) -> None:
        fake = make_fake_element("InstanceSlot")
        v = make_fake_element("InstanceValue", properties={"name": "v1"})
        fake.getValues.return_value = make_fake_collection([v])
        slot = IRPInstanceSlot(fake)
        result = slot.get_values()
        assert isinstance(result, IRPCollection)

    def test_set_slot_property_delegates(self) -> None:
        fake = make_fake_element("InstanceSlot")
        prop = make_fake_element("Attribute", properties={"name": "attr1"})
        fake.setSlotProperty.return_value = None
        slot = IRPInstanceSlot(fake)
        slot.set_slot_property(IRPModelElement(prop))
        fake.setSlotProperty.assert_called_once_with(prop)


class TestRPInstanceValue:
    def test_is_registered(self) -> None:
        fake = make_fake_element("InstanceValue", properties={"name": "IV1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPInstanceValue)

    def test_get_value_wraps_result(self) -> None:
        fake = make_fake_element("InstanceValue")
        val = make_fake_element("Class", properties={"name": "C1"})
        fake.getValue.return_value = val
        iv = IRPInstanceValue(fake)
        wrapped = iv.get_value()
        assert wrapped is not None and wrapped.name == "C1"

    def test_set_value_delegates(self) -> None:
        fake = make_fake_element("InstanceValue")
        val = make_fake_element("Class", properties={"name": "C1"})
        fake.setValue.return_value = None
        iv = IRPInstanceValue(fake)
        iv.set_value(IRPModelElement(val))
        fake.setValue.assert_called_once_with(val)


class TestRPValueSpecification:
    def test_is_registered(self) -> None:
        fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPValueSpecification)

    def test_can_be_instantiated(self) -> None:
        fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
        vs = IRPValueSpecification(fake)
        assert vs.name == "VS1"
