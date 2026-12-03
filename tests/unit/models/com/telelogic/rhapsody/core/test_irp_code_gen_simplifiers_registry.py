"""Unit tests for IRPCodeGenSimplifiersRegistry."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_code_gen_simplifiers_registry import IRPCodeGenSimplifiersRegistry
from tests.unit.models.fakes import make_fake_element


class TestIRPCodeGenSimplifiersRegistry:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("CodeGenSimplifiersRegistry", properties={"interfaceName": "IRPCodeGenSimplifiersRegistry"})
        assert IRPCodeGenSimplifiersRegistry(fake).interface_name == "IRPCodeGenSimplifiersRegistry"

    def test_notify_simplification_done_binding(self) -> None:
        fake = make_fake_element("CodeGenSimplifiersRegistry")
        assert IRPCodeGenSimplifiersRegistry(fake).notify_simplification_done() is None  # type: ignore[func-returns-value]
        fake.notifySimplificationDone.assert_called_once_with()
