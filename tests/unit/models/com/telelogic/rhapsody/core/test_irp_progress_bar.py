"""Unit tests for IRPProgressBar."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_progress_bar import IRPProgressBar
from tests.unit.models.fakes import make_fake_element


class TestIRPProgressBar:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("ProgressBar", properties={"interfaceName": "IRPProgressBar"})
        assert IRPProgressBar(fake).interface_name == "IRPProgressBar"

    def test_reset_binding(self) -> None:
        fake = make_fake_element("ProgressBar")
        assert IRPProgressBar(fake).reset() is None  # type: ignore[func-returns-value]
        fake.reset.assert_called_once_with()

    def test_tick_binding(self) -> None:
        fake = make_fake_element("ProgressBar")
        assert IRPProgressBar(fake).tick(5) is None  # type: ignore[func-returns-value]
        fake.tick.assert_called_once_with(5)
