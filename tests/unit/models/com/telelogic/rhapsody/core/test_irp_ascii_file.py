"""Unit tests for IRPASCIIFile."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_ascii_file import IRPASCIIFile
from tests.unit.models.fakes import make_fake_element


class TestIRPASCIIFile:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("ASCIIFile", properties={"interfaceName": "IRPASCIIFile"})
        assert IRPASCIIFile(fake).interface_name == "IRPASCIIFile"

    def test_close_binding(self) -> None:
        fake = make_fake_element("ASCIIFile")
        assert IRPASCIIFile(fake).close() is None
        fake.close.assert_called_once_with()

    def test_open_binding(self) -> None:
        fake = make_fake_element("ASCIIFile")
        assert IRPASCIIFile(fake).open("/tmp/file") is None
        fake.open.assert_called_once_with("/tmp/file")

    def test_write_binding(self) -> None:
        fake = make_fake_element("ASCIIFile")
        assert IRPASCIIFile(fake).write("data") is None
        fake.write.assert_called_once_with("data")
