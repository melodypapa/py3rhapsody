from typing import cast

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_ide import (
    IRPAXViewCtrl,
    IRPExternalIDERegistry,
    IRPInternalOEMPlugin,
    IRPowListListener,
    IRPowPaneMgr,
    IRPowTextListener,
    IRPPlugInWindow,
    IRPProgressBar,
    IRPSelection,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestRPAXViewCtrl:
    def test_do_command_delegates_to_com(self) -> None:
        fake = make_fake_element("AXViewCtrl")
        obj = IRPAXViewCtrl(fake)
        obj.do_command(1)
        fake.DoCommand.assert_called_once_with(1)

    def test_execute_command_delegates_to_com(self) -> None:
        fake = make_fake_element("AXViewCtrl")
        coll = IRPCollection(make_fake_collection([make_fake_element("X")]))
        obj = IRPAXViewCtrl(fake)
        obj.execute_command("x", coll, coll)
        fake.ExecuteCommand.assert_called_once_with("x", coll._com, coll._com)


class TestRPExternalIDERegistry:
    def test_progress_task_asynch_callback_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalIDERegistry")
        obj = IRPExternalIDERegistry(fake)
        obj.progress_task_asynch_callback(1, 1)
        fake.ProgressTaskAsynchCallback.assert_called_once_with(1, 1)

    def test_progress_task_asynch_eliminate_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalIDERegistry")
        obj = IRPExternalIDERegistry(fake)
        obj.progress_task_asynch_eliminate(1, 1)
        fake.ProgressTaskAsynchEliminate.assert_called_once_with(1, 1)

    def test_send_i_d_e_text_message_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalIDERegistry")
        obj = IRPExternalIDERegistry(fake)
        obj.send_ide_text_message("x")
        fake.SendIDETextMessage.assert_called_once_with("x")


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


class TestRPPlugInWindow:
    def test_destroy_window_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        obj = IRPPlugInWindow(fake)
        obj.destroy_window()
        fake.DestroyWindow.assert_called_once_with()

    def test_get_docking_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        fake.getDocking.return_value = 1
        obj = IRPPlugInWindow(fake)
        assert obj.get_docking() == 1

    def test_get_pos_string_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        fake.getPosString.return_value = "value"
        obj = IRPPlugInWindow(fake)
        assert obj.get_pos_string() == "value"

    def test_get_window_handle_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        fake.getWindowHandle.return_value = 1
        obj = IRPPlugInWindow(fake)
        assert obj.get_window_handle() == 1

    def test_set_docking_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        obj = IRPPlugInWindow(fake)
        obj.set_docking(1)
        fake.setDocking.assert_called_once_with(1)

    def test_set_pos_string_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        obj = IRPPlugInWindow(fake)
        obj.set_pos_string("file.txt")
        fake.setPosString.assert_called_once_with("file.txt")

    def test_set_title_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        obj = IRPPlugInWindow(fake)
        obj.set_title("file.txt")
        fake.setTitle.assert_called_once_with("file.txt")

    def test_show_window_delegates_to_com(self) -> None:
        fake = make_fake_element("PlugInWindow")
        obj = IRPPlugInWindow(fake)
        obj.show_window(1)
        fake.ShowWindow.assert_called_once_with(1)


class TestRPProgressBar:
    def test_reset_delegates_to_com(self) -> None:
        fake = make_fake_element("ProgressBar")
        obj = IRPProgressBar(fake)
        obj.reset()
        fake.reset.assert_called_once_with()

    def test_tick_delegates_to_com(self) -> None:
        fake = make_fake_element("ProgressBar")
        obj = IRPProgressBar(fake)
        obj.tick(1)
        fake.tick.assert_called_once_with(1)


class TestRPSelection:
    def test_can_copy_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.canCopy.return_value = 1
        obj = IRPSelection(fake)
        result = obj.can_copy()
        fake.canCopy.assert_called_once_with()
        assert result == 1

    def test_can_cut_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.canCut.return_value = 1
        obj = IRPSelection(fake)
        result = obj.can_cut()
        fake.canCut.assert_called_once_with()
        assert result == 1

    def test_can_delete_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.canDelete.return_value = 1
        obj = IRPSelection(fake)
        result = obj.can_delete()
        fake.canDelete.assert_called_once_with()
        assert result == 1

    def test_can_paste_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.canPaste.return_value = 1
        obj = IRPSelection(fake)
        result = obj.can_paste()
        fake.canPaste.assert_called_once_with()
        assert result == 1

    def test_copy_selected_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.copySelected.return_value = 1
        obj = IRPSelection(fake)
        result = obj.copy_selected()
        fake.copySelected.assert_called_once_with()
        assert result == 1

    def test_cut_selected_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.cutSelected.return_value = 1
        obj = IRPSelection(fake)
        result = obj.cut_selected()
        fake.cutSelected.assert_called_once_with()
        assert result == 1

    def test_delete_selected_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.deleteSelected.return_value = 1
        obj = IRPSelection(fake)
        result = obj.delete_selected()
        fake.deleteSelected.assert_called_once_with()
        assert result == 1

    def test_paste_selected_delegates_to_com(self) -> None:
        fake = make_fake_element("Selection")
        fake.pasteSelected.return_value = 1
        obj = IRPSelection(fake)
        result = obj.paste_selected()
        fake.pasteSelected.assert_called_once_with()
        assert result == 1


class TestRPowListListener:
    def test_dbl_click_notify_delegates_to_com(self) -> None:
        fake = make_fake_element("owListListener")
        obj = IRPowListListener(fake)
        obj.dbl_click_notify(1, 1, "x")
        fake.DblClickNotify.assert_called_once_with(1, 1, "x")

    def test_set_obj_i_d_delegates_to_com(self) -> None:
        fake = make_fake_element("owListListener")
        obj = IRPowListListener(fake)
        obj.set_obj_id("file.txt")
        fake.setObjID.assert_called_once_with("file.txt")


class TestRPowPaneMgr:
    def test_add_tab_notify_delegates_to_com(self) -> None:
        fake = make_fake_element("owPaneMgr")
        obj = IRPowPaneMgr(fake)
        obj.add_tab_notify(1, 1, "x", "x")
        fake.AddTabNotify.assert_called_once_with(1, 1, "x", "x")

    def test_close_tab_notify_delegates_to_com(self) -> None:
        fake = make_fake_element("owPaneMgr")
        obj = IRPowPaneMgr(fake)
        obj.close_tab_notify("x")
        fake.CloseTabNotify.assert_called_once_with("x")

    def test_get_o_w_list_listener_delegates_to_com(self) -> None:
        fake = make_fake_element("owPaneMgr")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getOWListListener.return_value = inner
        obj = IRPowPaneMgr(fake)
        result = obj.get_ow_list_listener("x")
        assert isinstance(result, IRPowListListener)

    def test_get_o_w_text_listener_delegates_to_com(self) -> None:
        fake = make_fake_element("owPaneMgr")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getOWTextListener.return_value = inner
        obj = IRPowPaneMgr(fake)
        result = obj.get_ow_text_listener("x")
        assert isinstance(result, IRPowTextListener)


class TestRPowTextListener:
    def test_dbl_click_notify_delegates_to_com(self) -> None:
        fake = make_fake_element("owTextListener")
        obj = IRPowTextListener(fake)
        obj.dbl_click_notify(1, "x")
        fake.DblClickNotify.assert_called_once_with(1, "x")

    def test_set_obj_i_d_delegates_to_com(self) -> None:
        fake = make_fake_element("owTextListener")
        obj = IRPowTextListener(fake)
        obj.set_obj_id("file.txt")
        fake.setObjID.assert_called_once_with("file.txt")
