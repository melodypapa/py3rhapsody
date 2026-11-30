"""Integration tests for IRPCodeGenSimplifiersRegistry with live Rhapsody COM API."""

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_code_gen_simplifiers_registry import IRPCodeGenSimplifiersRegistry


@pytest.mark.integration
class TestIRPCodeGenSimplifiersRegistryIntegration:
    """Integration tests for IRPCodeGenSimplifiersRegistry with real Rhapsody COM API."""

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        registry = rhapsody_app.get_code_gen_simplifiers_registry()
        assert isinstance(registry, IRPCodeGenSimplifiersRegistry)
        assert registry.interface_name == "IRPCodeGenSimplifiersRegistry"

    def test_notify_simplification_done(self, rhapsody_app: RhapsodyApplication) -> None:
        registry = rhapsody_app.get_code_gen_simplifiers_registry()
        assert registry.notify_simplification_done() is None  # type: ignore[func-returns-value]
