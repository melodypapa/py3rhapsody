"""Unit tests for IRPDiagSynthAPI."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diag_synth_api import IRPDiagSynthAPI
from tests.unit.models.fakes import make_fake_element


class TestIRPDiagSynthAPI:

    def test_get_interface_name_binding(self) -> None:
        fake = make_fake_element("X", properties={"interfaceName": "IRPDiagSynthAPI"})
        assert IRPDiagSynthAPI(fake).interface_name == "IRPDiagSynthAPI"

    def test_add_instance_binding(self) -> None:
        fake = make_fake_element("X")
        fake.AddInstance.return_value = 1
        result = IRPDiagSynthAPI(fake).add_instance(1, "x")
        assert result is not None
        fake.AddInstance.assert_called_once_with(1, "x")

    def test_add_synth_sd_to_model2_binding(self) -> None:
        fake = make_fake_element("X")
        fake.AddSynthSDToModel2.return_value = 1
        arg_p_msc_orig = make_fake_element("Y")
        result = IRPDiagSynthAPI(fake).add_synth_sd_to_model2(arg_p_msc_orig, 1, 1)
        assert result is not None
        fake.AddSynthSDToModel2.assert_called_once_with(arg_p_msc_orig._com, 1, 1)

    def test_create_sd2_binding(self) -> None:
        fake = make_fake_element("X")
        fake.CreateSD2.return_value = 1
        arg_p_msc_orig = make_fake_element("Y")
        result = IRPDiagSynthAPI(fake).create_sd2(arg_p_msc_orig, "x")
        assert result is not None
        fake.CreateSD2.assert_called_once_with(arg_p_msc_orig._com, "x")

    def test_receive_message_binding(self) -> None:
        fake = make_fake_element("X")
        IRPDiagSynthAPI(fake).receive_message(1, 1)
        fake.ReceiveMessage.assert_called_once_with(1, 1)

    def test_remove_synth_sd_to_model2_binding(self) -> None:
        fake = make_fake_element("X")
        fake.RemoveSynthSDToModel2.return_value = 1
        arg_p_msc_orig = make_fake_element("Y")
        result = IRPDiagSynthAPI(fake).remove_synth_sd_to_model2(arg_p_msc_orig)
        assert result is not None
        fake.RemoveSynthSDToModel2.assert_called_once_with(arg_p_msc_orig._com)

    def test_s_d_add_condition_mark_binding(self) -> None:
        fake = make_fake_element("X")
        fake.SDAddConditionMark.return_value = 1
        result = IRPDiagSynthAPI(fake).s_d_add_condition_mark(1, "x", "x", "x")
        assert result is not None
        fake.SDAddConditionMark.assert_called_once_with(1, "x", "x", "x")

    def test_send_message_binding(self) -> None:
        fake = make_fake_element("X")
        fake.SendMessage.return_value = 1
        result = IRPDiagSynthAPI(fake).send_message(1, "x", "x", "x", "x", "x")
        assert result is not None
        fake.SendMessage.assert_called_once_with(1, "x", "x", "x", "x", "x")
