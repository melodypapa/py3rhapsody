"""`diagram export` — EMF export through IRPDiagram (Task 11a).

Only EMF output exists in the Java API; raster export is not available.
``get_pictures_with_image_map(first_file_name, diagram_map)`` also fills the
image-map collection, while ``get_picture_as_divided_metafiles`` splits large
diagrams by the documented ``firstFileNameZ_X_Y`` convention.
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.diagram.export import DiagramExportAction
from rhapsody_cli.exceptions import CliExecutionError


def _args(**overrides: object) -> MagicMock:
    defaults = {
        "file": "out.emf",
        "path": "Pkg/Diagram",
        "split": False,
        "dry_run": False,
        "yes": True,
        "format": "json",
    }
    defaults.update(overrides)
    return MagicMock(**defaults)


def _created(*names: str) -> MagicMock:
    collection = MagicMock()
    collection.__iter__.return_value = iter(list(names))
    return collection


def test_export_uses_image_map_member_with_base_file() -> None:
    action = DiagramExportAction()
    app = MagicMock()
    diagram = MagicMock()
    diagram.get_pictures_with_image_map.return_value = _created("out.emf")

    with patch.object(action, "_connect_app", return_value=app), patch.object(action, "_get_active_root", return_value=MagicMock()), patch.object(
        action, "_resolve_container_or_element", return_value=MagicMock()
    ), patch("rhapsody_cli.actions.diagram.export.IRPDiagram", return_value=diagram):
        action.execute(_args())

    app.create_new_collection.assert_called_once_with()
    base_file = diagram.get_pictures_with_image_map.call_args.args[0]
    assert base_file == "out.emf"


def test_split_flag_uses_divided_metafiles(capsys: pytest.CaptureFixture) -> None:
    action = DiagramExportAction()
    app = MagicMock()
    diagram = MagicMock()
    diagram.get_picture_as_divided_metafiles.return_value = _created("out.emf")

    with patch.object(action, "_connect_app", return_value=app), patch.object(action, "_get_active_root", return_value=MagicMock()), patch.object(
        action, "_resolve_container_or_element", return_value=MagicMock()
    ), patch("rhapsody_cli.actions.diagram.export.IRPDiagram", return_value=diagram):
        action.execute(_args(split=True))

    diagram.get_picture_as_divided_metafiles.assert_called_once_with("out.emf")
    diagram.get_pictures_with_image_map.assert_not_called()
    payload = json.loads(capsys.readouterr().out)
    assert payload["split"] is True
    assert payload["files"] == ["out.emf"]


def test_missing_path_is_a_validation_error() -> None:
    action = DiagramExportAction()

    with pytest.raises(CliExecutionError) as exc_info:
        action.execute(_args(path=None))

    assert exc_info.value.exit_code == 2
    assert exc_info.value.category == "validation"
    assert "--path" in exc_info.value.hint


def test_dry_run_reports_plan_without_com(capsys: pytest.CaptureFixture) -> None:
    action = DiagramExportAction()

    with patch.object(action, "_get_active_root") as get_root:
        action.execute(_args(dry_run=True))

    get_root.assert_not_called()
    payload = json.loads(capsys.readouterr().out)
    assert payload["planned"] == "export_diagram"
    assert payload["file"] == "out.emf"


def test_non_interactive_without_yes_refuses() -> None:
    action = DiagramExportAction()

    with pytest.raises(CliExecutionError) as exc_info:
        action.execute(_args(yes=False))

    assert exc_info.value.exit_code == 2
    assert exc_info.value.category == "validation"
