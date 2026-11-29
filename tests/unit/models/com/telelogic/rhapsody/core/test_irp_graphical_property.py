"""Unit tests for IRPGraphicalProperty."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGraphicalProperty
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPGraphicalProperty:
    def test_is_registered(self) -> None:
        fake = make_fake_element("GraphicalProperty", properties={"name": "gp1"})

        wrapped = IRPModelElement.wrap(fake)

        assert isinstance(wrapped, IRPGraphicalProperty)

    def test_interface_name_reads_com_property(self) -> None:
        fake = make_fake_element("GraphicalProperty", properties={"interfaceName": "int"})

        assert IRPGraphicalProperty(fake).interface_name == "int"
        fake.getInterfaceName.assert_not_called()

    def test_key_reads_com_property(self) -> None:
        fake = make_fake_element("GraphicalProperty", properties={"key": "FillColor"})

        assert IRPGraphicalProperty(fake).key == "FillColor"
        fake.getKey.assert_not_called()

    def test_value_reads_com_property(self) -> None:
        fake = make_fake_element("GraphicalProperty", properties={"value": "255,0,0"})

        assert IRPGraphicalProperty(fake).value == "255,0,0"
        fake.getValue.assert_not_called()
