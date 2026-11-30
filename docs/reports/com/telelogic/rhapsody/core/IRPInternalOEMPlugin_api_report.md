# Rhapsody API Validation: IRPInternalOEMPlugin

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPInternalOEMPlugin` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_internal_oem_plugin.py`)
- Members: Python `14`, Java `14`, pywin32 `15`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `0` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |

## Expected Binding Differences

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Resolved Stubs (not deviations)

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (14) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| active_project_about_to_change() -> ActiveProjectAboutToChange | activeProjectAboutToChange (method) | ActiveProjectAboutToChange (method) | MATCH | — |
| active_project_has_changed() -> ActiveProjectHasChanged | activeProjectHasChanged (method) | ActiveProjectHasChanged (method) | MATCH | — |
| on_menu_item_select() -> OnMenuItemSelect | onMenuItemSelect (method) | OnMenuItemSelect (method) | MATCH | — |
| on_menu_item_select_with_parameters() -> OnMenuItemSelectWithParameters | onMenuItemSelectWithParameters (method) | OnMenuItemSelectWithParameters (method) | MATCH | — |
| rhap_plugin_animation_stopped() -> RhapPluginAnimationStopped | rhapPluginAnimationStopped (method) | RhapPluginAnimationStopped (method) | MATCH | — |
| rhp_plugin_animation_started() -> RhpPluginAnimationStarted | rhpPluginAnimationStarted (method) | RhpPluginAnimationStarted (method) | MATCH | — |
| rhp_plugin_cleanup() -> RhpPluginCleanup | rhpPluginCleanup (method) | RhpPluginCleanup (method) | MATCH | — |
| rhp_plugin_do_command() -> RhpPluginDoCommand | rhpPluginDoCommand (method) | RhpPluginDoCommand (method) | MATCH | — |
| rhp_plugin_final_cleanup() -> RhpPluginFinalCleanup | rhpPluginFinalCleanup (method) | RhpPluginFinalCleanup (method) | MATCH | — |
| rhp_plugin_init() -> RhpPluginInit | rhpPluginInit (method) | RhpPluginInit (method) | MATCH | — |
| rhp_plugin_invoke_item() -> RhpPluginInvokeItem | rhpPluginInvokeItem (method) | RhpPluginInvokeItem (method) | MATCH | — |
| rhp_plugin_on_ide_build_done() -> RhpPluginOnIDEBuildDone | rhpPluginOnIDEBuildDone (method) | RhpPluginOnIDEBuildDone (method) | MATCH | — |
| rhp_plugin_set_application() -> RhpPluginSetApplication | rhpPluginSetApplication (method) | RhpPluginSetApplication (method); rhpPluginSetApplication (method) | MATCH | — |
| rhp_saving_project() -> RhpSavingProject | rhpSavingProject (method) | RhpSavingProject (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
