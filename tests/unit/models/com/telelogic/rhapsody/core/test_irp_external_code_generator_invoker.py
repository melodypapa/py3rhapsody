"""Unit tests for IRPExternalCodeGeneratorInvoker."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_external_code_generator_invoker import IRPExternalCodeGeneratorInvoker
from tests.unit.models.fakes import make_fake_element


class TestIRPExternalCodeGeneratorInvoker:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("ExternalCodeGeneratorInvoker", properties={"interfaceName": "IRPExternalCodeGeneratorInvoker"})
        assert IRPExternalCodeGeneratorInvoker(fake).interface_name == "IRPExternalCodeGeneratorInvoker"

    def test_notify_generation_done_binding(self) -> None:
        fake = make_fake_element("ExternalCodeGeneratorInvoker")
        assert IRPExternalCodeGeneratorInvoker(fake).notify_generation_done() is None  # type: ignore[func-returns-value]
        fake.notifyGenerationDone.assert_called_once_with()
