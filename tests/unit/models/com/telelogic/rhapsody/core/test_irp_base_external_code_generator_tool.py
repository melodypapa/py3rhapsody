"""Unit tests for IRPBaseExternalCodeGeneratorTool."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_base_external_code_generator_tool import IRPBaseExternalCodeGeneratorTool
from tests.unit.models.fakes import make_fake_element


class TestIRPBaseExternalCodeGeneratorTool:
    def test_advance_code_gen_progress_bar_binding(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        assert IRPBaseExternalCodeGeneratorTool(fake).advance_code_gen_progress_bar() is None  # type: ignore[func-returns-value]
        fake.advanceCodeGenProgressBar.assert_called_once_with()

    def test_should_abort_code_generation_binding(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        fake.shouldAbortCodeGeneration.return_value = 1
        assert IRPBaseExternalCodeGeneratorTool(fake).should_abort_code_generation() == 1
        fake.shouldAbortCodeGeneration.assert_called_once_with()

    def test_write_code_gen_message_binding(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        assert IRPBaseExternalCodeGeneratorTool(fake).write_code_gen_message("msg") is None  # type: ignore[func-returns-value]
        fake.writeCodeGenMessage.assert_called_once_with("msg")
