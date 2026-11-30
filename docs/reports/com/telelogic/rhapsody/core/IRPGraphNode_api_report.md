# Rhapsody API Validation: IRPGraphNode

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPGraphNode` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_node.py`)
- Members: Python `6`, Java `7`, pywin32 `6`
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
<summary>Correct items (6) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| bring_to_front() -> bringToFront | bringToFront (method) | bringToFront (method) | MATCH | — |
| hide_all_ports() -> hideAllPorts | hideAllPorts (method) | hideAllPorts (method) | MATCH | — |
| is_panel_widget (property) -> isPanelWidget | getIsPanelWidget (method) | isPanelWidget (property) | MATCH | — |
| panel_widget_instance_path (property) -> panelWidgetInstancePath | getPanelWidgetInstancePath (method); setPanelWidgetInstancePath (method) | panelWidgetInstancePath (property) | MATCH | — |
| send_to_back() -> sendToBack | sendToBack (method) | sendToBack (method) | MATCH | — |
| show_all_ports() -> showAllPorts | showAllPorts (method) | showAllPorts (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
