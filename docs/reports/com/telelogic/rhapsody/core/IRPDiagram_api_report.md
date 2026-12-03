# Rhapsody API Validation: IRPDiagram

## Summary
- Java package: `com.telelogic.rhapsody.core`
- Target wrapper: `IRPDiagram` (`src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diagrams.py`)
- Members: Python `33`, Java `33`, pywin32 `25`
- Deviation items: `15` (actionable `7`, expected binding differences `8`, wrapper backlog `0`)
- Status legend: `MATCH` verified binding · `UNAVAILABLE_DOCUMENTED` pywin32 lacks the member (NotImplementedError stub) · `JAVA_API_NOT_IMPLEMENTED` Java API reports 'Not implemented' (NotImplementedError stub) · `ALIAS_DOCUMENTED` documented alias · actionable rows are named by code in `Comparison details`

## Comparison details

| Python model wrapper | Java API | pywin32 | Comparison status | Recommended change |
| --- | --- | --- | --- | --- |
| create_diagram_view() (no static COM member) | createDiagramView (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| get_custom_views() (no static COM member); set_custom_views() (no static COM member) | getCustomViews (method); setCustomViews (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| get_diagram_view_of() (no static COM member) | getDiagramViewOf (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| get_diagram_views() (no static COM member) | getDiagramViews (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| is_diagram_view() (no static COM member) | isDiagramView (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| rearrange_ports() (no static COM member) | rearrangePorts (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |
| update_view_on_server() (no static COM member) | updateViewOnServer (method) | — | PYWIN32_MEMBER_MISSING | Use a member exposed by the registered type library or verify the Rhapsody version. |

<details>
<summary>Correct items (17) — bindings verified against pywin32</summary>


## Correct Items

| Python model wrapper | Java API | pywin32 | Status | Recommended change |
| --- | --- | --- | --- | --- |
| close_diagram() -> closeDiagram | closeDiagram (method) | closeDiagram (method) | MATCH | — |
| complete_relations() -> completeRelations | completeRelations (method) | completeRelations (method) | MATCH | — |
| get_corresponding_graphic_elements() -> getCorrespondingGraphicElements | getCorrespondingGraphicElements (method) | getCorrespondingGraphicElements (method) | MATCH | — |
| get_elements_in_diagram() -> getElementsInDiagram | getElementsInDiagram (method) | getElementsInDiagram (method) | MATCH | — |
| graphical_elements (property) -> graphicalElements | getGraphicalElements (method) | graphicalElements (property) | MATCH | — |
| is_open() -> isOpen | isOpen (method) | isOpen (method) | MATCH | — |
| is_show_diagram_frame() -> isShowDiagramFrame | isShowDiagramFrame (method) | isShowDiagramFrame (method) | MATCH | — |
| get_last_visualization_modified_time() -> getLastVisualizationModifiedTime | getLastVisualizationModifiedTime (method) | getLastVisualizationModifiedTime (method) | MATCH | — |
| open_diagram() -> openDiagram | openDiagram (method) | openDiagram (method) | MATCH | — |
| get_picture() -> getPicture | getPicture (method) | getPicture (method) | MATCH | — |
| get_picture_as() -> getPictureAs | getPictureAs (method) | getPictureAs (method) | MATCH | — |
| get_picture_as_divided_metafiles() -> getPictureAsDividedMetafiles | getPictureAsDividedMetafiles (method) | getPictureAsDividedMetafiles (method) | MATCH | — |
| get_picture_ex() -> getPictureEx | getPictureEx (method) | getPictureEx (method) | MATCH | — |
| get_pictures_with_image_map() -> getPicturesWithImageMap | getPicturesWithImageMap (method) | getPicturesWithImageMap (method) | MATCH | — |
| populate_diagram() -> populateDiagram | populateDiagram (method) | populateDiagram (method) | MATCH | — |
| remove_graph_elements() -> removeGraphElements | removeGraphElements (method) | removeGraphElements (method) | MATCH | — |
| set_show_diagram_frame() -> setShowDiagramFrame | setShowDiagramFrame (method) | setShowDiagramFrame (method) | MATCH | — |

</details>

## AI Fix Guidance

### PYWIN32_MEMBER_MISSING (7 findings)
- **Target:** `IRPDiagram` in `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_diagrams.py`
- **Affected call(s):** create_diagram_view() (no static COM member); get_custom_views() (no static COM member); set_custom_views() (no static COM member); get_diagram_view_of() (no static COM member); get_diagram_views() (no static COM member); is_diagram_view() (no static COM member); rearrange_ports() (no static COM member); update_view_on_server() (no static COM member)
- **Recommended change:** Use a member exposed by the registered type library or verify the Rhapsody version.
- **Test action:** Add or update a unit test with a fake COM object that verifies the selected member/property and returned value.
