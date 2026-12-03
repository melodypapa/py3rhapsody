from typing import cast

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_internal_oem_plugin import IRPInternalOEMPlugin
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestRPInternalOEMPlugin:
    def test_active_project_about_to_change_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.ActiveProjectAboutToChange.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.active_project_about_to_change()
        fake.ActiveProjectAboutToChange.assert_called_once_with()
        assert result == 1

    def test_active_project_has_changed_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.ActiveProjectHasChanged.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.active_project_has_changed()
        fake.ActiveProjectHasChanged.assert_called_once_with()
        assert result == 1

    def test_on_menu_item_select_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.OnMenuItemSelect.return_value = "value"
        obj = IRPInternalOEMPlugin(fake)
        result = obj.on_menu_item_select("x")
        fake.OnMenuItemSelect.assert_called_once_with("x")
        assert result == "value"

    def test_on_menu_item_select_with_parameters_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.OnMenuItemSelectWithParameters.return_value = "value"
        obj = IRPInternalOEMPlugin(fake)
        result = obj.on_menu_item_select_with_parameters("x", "x")
        fake.OnMenuItemSelectWithParameters.assert_called_once_with("x", "x")
        assert result == "value"

    def test_rhap_plugin_animation_stopped_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhapPluginAnimationStopped.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhap_plugin_animation_stopped()
        fake.RhapPluginAnimationStopped.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_animation_started_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpPluginAnimationStarted.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_animation_started()
        fake.RhpPluginAnimationStarted.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_cleanup_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpPluginCleanup.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_cleanup()
        fake.RhpPluginCleanup.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_do_command_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        obj = IRPInternalOEMPlugin(fake)
        obj.rhp_plugin_do_command("x")
        fake.RhpPluginDoCommand.assert_called_once_with("x")

    def test_rhp_plugin_final_cleanup_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpPluginFinalCleanup.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_final_cleanup()
        fake.RhpPluginFinalCleanup.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_init_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpPluginInit.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_init()
        fake.RhpPluginInit.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_invoke_item_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpPluginInvokeItem.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_invoke_item()
        fake.RhpPluginInvokeItem.assert_called_once_with()
        assert result == 1

    def test_rhp_plugin_on_i_d_e_build_done_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        obj = IRPInternalOEMPlugin(fake)
        obj.rhp_plugin_on_ide_build_done("x")
        fake.RhpPluginOnIDEBuildDone.assert_called_once_with("x")

    def test_rhp_plugin_set_application_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        target = make_fake_element("X")
        fake.RhpPluginSetApplication.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_plugin_set_application(cast(RhapsodyApplication, IRPModelElement.wrap(target)))
        fake.RhpPluginSetApplication.assert_called_once_with(target)
        assert result == 1

    def test_rhp_saving_project_delegates_to_com(self) -> None:
        fake = make_fake_element("InternalOEMPlugin")
        fake.RhpSavingProject.return_value = 1
        obj = IRPInternalOEMPlugin(fake)
        result = obj.rhp_saving_project()
        fake.RhpSavingProject.assert_called_once_with()
        assert result == 1
