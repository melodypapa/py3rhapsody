from typing import cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file import IRPFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_files import (
    IRPASCIIFile,
    IRPControlledFile,
    IRPFileFragment,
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


class TestRPFileFragment:
    def test_get_fragment_element_delegates_to_com(self) -> None:
        fake = make_fake_element("FileFragment")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getFragmentElement.return_value = inner
        obj = IRPFileFragment(fake)
        result = obj.get_fragment_element()
        assert result is not None and result.name == "y"

    def test_get_fragment_text_delegates_to_com(self) -> None:
        fake = make_fake_element("FileFragment")
        fake.getFragmentText.return_value = "value"
        obj = IRPFileFragment(fake)
        assert obj.get_fragment_text() == "value"

    def test_get_fragment_type_delegates_to_com(self) -> None:
        fake = make_fake_element("FileFragment")
        fake.getFragmentType.return_value = "value"
        obj = IRPFileFragment(fake)
        assert obj.get_fragment_type() == "value"

    def test_move_fragment_in_owner_delegates_to_com(self) -> None:
        fake = make_fake_element("FileFragment")
        obj = IRPFileFragment(fake)
        obj.move_fragment_in_owner(1)
        fake.moveFragmentInOwner.assert_called_once_with(1)

    def test_set_fragment_text_delegates_to_com(self) -> None:
        fake = make_fake_element("FileFragment")
        obj = IRPFileFragment(fake)
        obj.set_fragment_text("file.txt")
        fake.setFragmentText.assert_called_once_with("file.txt")
