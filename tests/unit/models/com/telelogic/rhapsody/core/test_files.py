from typing import cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file import IRPFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file_fragment import IRPFileFragment
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_controlled_file import IRPControlledFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_files import (
    IRPASCIIFile,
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


