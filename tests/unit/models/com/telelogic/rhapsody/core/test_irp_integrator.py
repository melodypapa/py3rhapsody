"""Unit tests for IRPIntegrator."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_integrator import IRPIntegrator
from tests.unit.models.fakes import make_fake_element


class TestIRPIntegrator:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("Integrator", properties={"interfaceName": "IRPIntegrator"})
        assert IRPIntegrator(fake).interface_name == "IRPIntegrator"
