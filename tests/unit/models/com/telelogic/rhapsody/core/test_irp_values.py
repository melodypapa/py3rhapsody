"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_values classes."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import (
    IRPInstanceValue,
    IRPValueSpecification,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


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
