# Rhapsody API Validation: IRPGraphElement

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPGraphElement` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_graph_element.py`)
- Members: Python `19`, Java `22`, pywin32 `19`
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
<summary>Correct items (16) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_property() -> addProperty | addProperty (method) | addProperty (method) | MATCH | — |
| apply_default_format() -> applyDefaultFormat | applyDefaultFormat (method) | applyDefaultFormat (method) | MATCH | — |
| associated_image (property) -> associatedImage | getAssociatedImage (method); setAssociatedImage (method) | associatedImage (property) | MATCH | — |
| get_all_graphical_properties() -> getAllGraphicalProperties | getAllGraphicalProperties (method) | getAllGraphicalProperties (method) | MATCH | — |
| get_all_properties() -> getAllProperties | getAllProperties (method) | getAllProperties (method) | MATCH | — |
| get_diagram() -> getDiagram | getDiagram (method) | getDiagram (method) | MATCH | — |
| get_graphical_property() -> getGraphicalProperty; set_graphical_property() -> setGraphicalProperty | getGraphicalProperty (method); setGraphicalProperty (method) | getGraphicalProperty (method); setGraphicalProperty (method) | MATCH | — |
| get_graphical_property_of_text() -> getGraphicalPropertyOfText; set_graphical_property_of_text() -> setGraphicalPropertyOfText | getGraphicalPropertyOfText (method); setGraphicalPropertyOfText (method) | getGraphicalPropertyOfText (method); setGraphicalPropertyOfText (method) | MATCH | — |
| get_local_properties() -> getLocalProperties | getLocalProperties (method) | getLocalProperties (method) | MATCH | — |
| get_property_value() -> getPropertyValue; set_property_value() -> setPropertyValue | getPropertyValue (method); setPropertyValue (method) | getPropertyValue (method); setPropertyValue (method) | MATCH | — |
| graphical_parent (property) -> graphicalParent | getGraphicalParent (method) | graphicalParent (property) | MATCH | — |
| image_layout (property) -> imageLayout | getImageLayout (method); setImageLayout (method) | imageLayout (property) | MATCH | — |
| interface_name (property) -> interfaceName | getInterfaceName (method) | interfaceName (property) | MATCH | — |
| model_object (property) -> modelObject | getModelObject (method) | modelObject (property) | MATCH | — |
| remove_property() -> removeProperty | removeProperty (method) | removeProperty (method) | MATCH | — |
| selected_image (property) -> selectedImage | getSelectedImage (method); setSelectedImage (method) | selectedImage (property) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
