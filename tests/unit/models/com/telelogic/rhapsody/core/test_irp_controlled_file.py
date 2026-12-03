"""Unit tests for IRPControlledFile."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_controlled_file import IRPControlledFile
from tests.unit.models.fakes import make_fake_element


class TestIRPControlledFile:
    def test_full_path_file_name_binding(self) -> None:
        fake = make_fake_element("ControlledFile", properties={"fullPathFileName": "/tmp/file"})
        assert IRPControlledFile(fake).full_path_file_name == "/tmp/file"

    def test_open_binding(self) -> None:
        fake = make_fake_element("ControlledFile")
        assert IRPControlledFile(fake).open() is None  # type: ignore[func-returns-value]
        fake.open.assert_called_once_with()

    def test_set_target_binding(self) -> None:
        fake = make_fake_element("ControlledFile")
        assert IRPControlledFile(fake).set_target("/tmp/target") is None  # type: ignore[func-returns-value]
        fake.setTarget.assert_called_once_with("/tmp/target")
