# Rhapsody API Validation: IRPDiagram

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPDiagram` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diagram.py`)
- Members: Python `33`, Java `33`, pywin32 `27`
- Deviation items: `0` (actionable `0`, expected binding differences `0`, wrapper backlog `0`)
- Resolved stubs (not counted as deviations): `7` (JavaDoc member implemented as a NotImplementedError stub; `UNAVAILABLE_DOCUMENTED` or `JAVA_API_NOT_IMPLEMENTED`)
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
| create_diagram_view() (no static COM member) | createDiagramView (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_custom_views() (no static COM member); set_custom_views() (no static COM member) | getCustomViews (method); setCustomViews (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_diagram_view_of() (no static COM member) | getDiagramViewOf (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| get_diagram_views() (no static COM member) | getDiagramViews (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| is_diagram_view() (no static COM member) | isDiagramView (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| rearrange_ports() (no static COM member) | rearrangePorts (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |
| update_view_on_server() (no static COM member) | updateViewOnServer (method) | — | UNAVAILABLE_DOCUMENTED | Documented decision: intentionally unsupported; no change. |

## Wrapper Backlog

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| — | — | — | — | — |

<details>
<summary>Correct items (25) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| add_free_shape_by_type() -> AddFreeShapeByType | addFreeShapeByType (method) | AddFreeShapeByType (method); addFreeShapeByType (method) | MATCH | — |
| add_image() -> AddImage | addImage (method) | AddImage (method) | MATCH | — |
| add_new_edge_by_type() -> AddNewEdgeByType | addNewEdgeByType (method) | AddNewEdgeByType (method) | MATCH | — |
| add_new_edge_for_element() -> AddNewEdgeForElement | addNewEdgeForElement (method) | AddNewEdgeForElement (method) | MATCH | — |
| add_new_node_by_type() -> AddNewNodeByType | addNewNodeByType (method) | AddNewNodeByType (method) | MATCH | — |
| add_new_node_for_element() -> AddNewNodeForElement | addNewNodeForElement (method) | AddNewNodeForElement (method) | MATCH | — |
| add_text_box() -> AddTextBox | addTextBox (method) | AddTextBox (method) | MATCH | — |
| close_diagram() -> closeDiagram | closeDiagram (method) | closeDiagram (method) | MATCH | — |
| complete_relations() -> completeRelations | completeRelations (method) | completeRelations (method) | MATCH | — |
| get_corresponding_graphic_elements() -> getCorrespondingGraphicElements | getCorrespondingGraphicElements (method) | getCorrespondingGraphicElements (method) | MATCH | — |
| get_elements_in_diagram() -> getElementsInDiagram | getElementsInDiagram (method) | getElementsInDiagram (method) | MATCH | — |
| get_last_visualization_modified_time() -> getLastVisualizationModifiedTime | getLastVisualizationModifiedTime (method) | getLastVisualizationModifiedTime (method) | MATCH | — |
| get_picture() -> getPicture | getPicture (method) | getPicture (method) | MATCH | — |
| get_picture_as() -> getPictureAs | getPictureAs (method) | getPictureAs (method) | MATCH | — |
| get_picture_as_divided_metafiles() -> getPictureAsDividedMetafiles | getPictureAsDividedMetafiles (method) | getPictureAsDividedMetafiles (method) | MATCH | — |
| get_picture_ex() -> getPictureEx | getPictureEx (method) | getPictureEx (method) | MATCH | — |
| get_pictures_with_image_map() -> getPicturesWithImageMap | getPicturesWithImageMap (method) | getPicturesWithImageMap (method) | MATCH | — |
| graphical_elements (property) -> graphicalElements | getGraphicalElements (method) | graphicalElements (property) | MATCH | — |
| is_open() -> isOpen | isOpen (method) | isOpen (method) | MATCH | — |
| is_show_diagram_frame() -> isShowDiagramFrame | isShowDiagramFrame (method) | isShowDiagramFrame (method) | MATCH | — |
| open_diagram() -> openDiagram | openDiagram (method) | openDiagram (method) | MATCH | — |
| open_diagram_view() -> openDiagramView | openDiagramView (method) | OpenDiagramView (method); openDiagramView (method) | MATCH | — |
| populate_diagram() -> populateDiagram | populateDiagram (method) | populateDiagram (method) | MATCH | — |
| remove_graph_elements() -> removeGraphElements | removeGraphElements (method) | removeGraphElements (method) | MATCH | — |
| set_show_diagram_frame() -> setShowDiagramFrame | setShowDiagramFrame (method) | setShowDiagramFrame (method) | MATCH | — |

</details>

## AI Fix Guidance
No deviations require changes.
