"""Unit tests for IRPJavaPlugins."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_java_plugins import IRPJavaPlugins
from tests.unit.models.fakes import make_fake_element


class TestIRPJavaPlugins:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("JavaPlugins", properties={"interfaceName": "IRPJavaPlugins"})
        assert IRPJavaPlugins(fake).interface_name == "IRPJavaPlugins"
