"""Integration tests for IRPExternalCheckRegistry with live Rhapsody COM API."""

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_external_check_registry import IRPExternalCheckRegistry


@pytest.mark.integration
class TestIRPExternalCheckRegistryIntegration:
    """Integration tests for IRPExternalCheckRegistry with real Rhapsody COM API."""

    @staticmethod
    def _registry(rhapsody_app: RhapsodyApplication) -> IRPExternalCheckRegistry:
        registry = rhapsody_app.get_external_checker_registry()
        assert isinstance(registry, IRPExternalCheckRegistry)
        return registry

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        assert self._registry(rhapsody_app).interface_name == "IRPExternalCheckRegistry"

    def test_failed_elements_comments(self, rhapsody_app: RhapsodyApplication) -> None:
        registry = self._registry(rhapsody_app)
        assert registry.append_failed_elements_comments("integration note") is None  # type: ignore[func-returns-value]
        assert registry.set_failed_elements_comments("integration note") is None  # type: ignore[func-returns-value]
