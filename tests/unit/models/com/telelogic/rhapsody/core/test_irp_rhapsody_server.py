"""Unit tests for IRPRhapsodyServer."""

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_rhapsody_server import IRPRhapsodyServer
from tests.unit.models.fakes import make_fake_element


class TestIRPRhapsodyServer:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("RhapsodyServer", properties={"interfaceName": "IRPRhapsodyServer"})
        assert IRPRhapsodyServer(fake).interface_name == "IRPRhapsodyServer"

    def test_get_application_binding(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        fake.getApplication.return_value = make_fake_element("Application")
        assert isinstance(IRPRhapsodyServer(fake).get_application(), RhapsodyApplication)
        fake.getApplication.assert_called_once_with()

    def test_get_hidden_application_binding(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        fake.getHiddenApplication.return_value = make_fake_element("Application")
        assert isinstance(IRPRhapsodyServer(fake).get_hidden_application(), RhapsodyApplication)
        fake.getHiddenApplication.assert_called_once_with()

    def test_get_uninitialized_application_binding(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        fake.getUninitializedApplication.return_value = make_fake_element("Application")
        assert isinstance(IRPRhapsodyServer(fake).get_uninitialized_application(), RhapsodyApplication)
        fake.getUninitializedApplication.assert_called_once_with()

    def test_initialize_application_binding(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        app_fake = make_fake_element("Application")
        app = RhapsodyApplication(app_fake)
        IRPRhapsodyServer(fake).initialize_application(app)
        fake.initializeApplication.assert_called_once_with(app_fake)
