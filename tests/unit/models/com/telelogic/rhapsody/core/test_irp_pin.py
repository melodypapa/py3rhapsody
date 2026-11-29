"""Unit tests for IRPPin."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPClass, IRPConnector, IRPPin
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPPin:
    def test_is_registered(self) -> None:
        fake = make_fake_element("Pin", properties={"name": "pin1"})

        assert isinstance(IRPModelElement.wrap(fake), IRPPin)

    def test_is_connector(self) -> None:
        fake = make_fake_element("Pin", properties={"name": "pin1"})

        assert isinstance(IRPPin(fake), IRPConnector)

    def test_is_parameter_reads_com_property(self) -> None:
        fake = make_fake_element("Pin", properties={"isParameter": 1})

        assert IRPPin(fake).is_parameter == 1
        fake.getIsParameter.assert_not_called()

    def test_is_parameter_writes_com_property(self) -> None:
        fake = make_fake_element("Pin", properties={"isParameter": 1})

        IRPPin(fake).is_parameter = 0

        assert fake.isParameter == 0
        fake.setIsParameter.assert_not_called()

    def test_pin_direction_reads_com_property(self) -> None:
        fake = make_fake_element("Pin", properties={"pinDirection": "In"})

        assert IRPPin(fake).pin_direction == "In"
        fake.getPinDirection.assert_not_called()

    def test_pin_direction_writes_com_property(self) -> None:
        fake = make_fake_element("Pin", properties={"pinDirection": "In"})

        IRPPin(fake).pin_direction = "Out"

        assert fake.pinDirection == "Out"
        fake.setPinDirection.assert_not_called()

    def test_pin_type_reads_com_property(self) -> None:
        fake = make_fake_element("Pin")
        fake.pinType = make_fake_element("Class", properties={"name": "ValueType"})

        pin_type = IRPPin(fake).pin_type

        assert pin_type is not None and pin_type.name == "ValueType"
        fake.getPinType.assert_not_called()

    def test_pin_type_writes_com_property(self) -> None:
        fake = make_fake_element("Pin")
        classifier = make_fake_element("Class")

        IRPPin(fake).pin_type = IRPClass(classifier)

        assert fake.pinType is classifier
        fake.setPinType.assert_not_called()
