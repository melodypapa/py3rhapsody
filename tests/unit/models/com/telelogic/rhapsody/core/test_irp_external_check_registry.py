"""Unit tests for IRPExternalCheckRegistry."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_external_check_registry import IRPExternalCheckRegistry
from tests.unit.models.fakes import make_fake_element


class TestIRPExternalCheckRegistry:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("ExternalCheckRegistry", properties={"interfaceName": "IRPExternalCheckRegistry"})
        assert IRPExternalCheckRegistry(fake).interface_name == "IRPExternalCheckRegistry"

    def test_append_failed_elements_comments_binding(self) -> None:
        fake = make_fake_element("ExternalCheckRegistry")
        IRPExternalCheckRegistry(fake).append_failed_elements_comments("note")
        fake.appendFailedElementsComments.assert_called_once_with("note")

    def test_set_failed_elements_comments_binding(self) -> None:
        fake = make_fake_element("ExternalCheckRegistry")
        IRPExternalCheckRegistry(fake).set_failed_elements_comments("note")
        fake.setFailedElementsComments.assert_called_once_with("note")
