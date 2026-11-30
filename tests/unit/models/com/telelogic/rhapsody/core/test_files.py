from typing import cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file import IRPFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file_fragment import IRPFileFragment
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_files import (
    IRPASCIIFile,
    IRPControlledFile,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestRPASCIIFile:
    def test_close_delegates_to_com(self) -> None:
        fake = make_fake_element("ASCIIFile")
        obj = IRPASCIIFile(fake)
        obj.close()
        fake.close.assert_called_once_with()

    def test_open_delegates_to_com(self) -> None:
        fake = make_fake_element("ASCIIFile")
        obj = IRPASCIIFile(fake)
        obj.open("x")
        fake.open.assert_called_once_with("x")

    def test_write_delegates_to_com(self) -> None:
        fake = make_fake_element("ASCIIFile")
        obj = IRPASCIIFile(fake)
        obj.write("x")
        fake.write.assert_called_once_with("x")


class TestRPControlledFile:
    def test_get_full_path_file_name_delegates_to_com(self) -> None:
        fake = make_fake_element("ControlledFile")
        fake.getFullPathFileName.return_value = "value"
        obj = IRPControlledFile(fake)
        assert obj.get_full_path_file_name() == "value"

    def test_open_delegates_to_com(self) -> None:
        fake = make_fake_element("ControlledFile")
        obj = IRPControlledFile(fake)
        obj.open()
        fake.open.assert_called_once_with()

    def test_set_target_delegates_to_com(self) -> None:
        fake = make_fake_element("ControlledFile")
        obj = IRPControlledFile(fake)
        obj.set_target("file.txt")
        fake.setTarget.assert_called_once_with("file.txt")


