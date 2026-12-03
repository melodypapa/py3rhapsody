"""Integration tests for IRPPlugInWindow with live Rhapsody COM API."""

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_plug_in_window import IRPPlugInWindow


@pytest.mark.integration
class TestIRPPlugInWindowIntegration:
    """Integration tests for IRPPlugInWindow with real Rhapsody COM API."""

    @staticmethod
    def _window(rhapsody_app: RhapsodyApplication) -> IRPPlugInWindow:
        window = IRPPlugInWindow(rhapsody_app.get_plug_in_window(0, 0, 1))
        return window

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        assert self._window(rhapsody_app).interface_name == "IRPPlugInWindow"

    def test_docking(self, rhapsody_app: RhapsodyApplication) -> None:
        window = self._window(rhapsody_app)
        # 2026-11-30 live: SetDocking does not persist; the getter keeps -1.
        window.set_docking(1)
        assert window.get_docking() == -1

    def test_pos_string(self, rhapsody_app: RhapsodyApplication) -> None:
        window = self._window(rhapsody_app)
        # 2026-11-30 live: SetPosString does not persist; getter returns a
        # server-managed 'DM-1;X..;Y..;W..;H..;' string.
        window.set_pos_string("100,100,200,200")
        observed = window.get_pos_string()
        assert "X" in observed and "Y" in observed

    def test_set_title(self, rhapsody_app: RhapsodyApplication) -> None:
        window = self._window(rhapsody_app)
        # Catalog exposes SetTitle only (no getter); verify the call succeeds.
        result = window.set_title("IntegrationWindow")  # type: ignore[func-returns-value]
        assert result is None

    def test_window_handle(self, rhapsody_app: RhapsodyApplication) -> None:
        assert isinstance(self._window(rhapsody_app).get_window_handle(), int)
