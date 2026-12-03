"""Task 2b: the export/import commands emit machine-readable result payloads.

export → {file, scope_path, elements, skipped}
import → {file, target_path, created, found, warnings, saved}

The exchange layer is mocked here; its stats contract is covered by
tests/unit/exchange/. Table mode renders the same data as summary rows.
"""

import json
from unittest.mock import MagicMock, patch

from rhapsody_cli.actions.transfer.export import ExportAction
from rhapsody_cli.actions.transfer.importer import ImportAction


def test_export_json_payload(capsys: MagicMock) -> None:
    action = ExportAction()
    args = MagicMock(path="Pkg", file="out.yaml", format="json")
    mock_package = MagicMock()

    with patch.object(action, "_connect_app", return_value=MagicMock()):
        with patch.object(action, "_resolve_and_validate_package", return_value=mock_package):
            with patch("rhapsody_cli.actions.transfer.export.RhapsodyExporter") as mock_exporter:
                with patch("rhapsody_cli.actions.transfer.export.RhapsodyYaml"):
                    mock_exporter.return_value.exchange_stats = {"elements": 3, "skipped": [{"name": "X", "meta_class": "Y"}]}
                    action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload == {"file": "out.yaml", "scope_path": "Pkg", "elements": 3, "skipped": [{"name": "X", "meta_class": "Y"}]}


def test_export_json_payload_default_scope(capsys: MagicMock) -> None:
    action = ExportAction()
    args = MagicMock(path=None, file="out.yaml", format="json")

    with patch.object(action, "_connect_app", return_value=MagicMock()):
        with patch.object(action, "_get_active_root", return_value=MagicMock()) as mock_root:
            with patch("rhapsody_cli.actions.transfer.export.RhapsodyExporter") as mock_exporter:
                with patch("rhapsody_cli.actions.transfer.export.RhapsodyYaml"):
                    mock_exporter.return_value.exchange_stats = {"elements": 0, "skipped": []}
                    action.execute(args)

    mock_root.assert_called_once_with()

    payload = json.loads(capsys.readouterr().out)
    assert payload["scope_path"] == "(project root)"


def test_import_json_payload(capsys: MagicMock) -> None:
    action = ImportAction()
    args = MagicMock(path="Target", file="in.yaml", format="json", dry_run=False, no_save=False, strict=False)
    stats = {"created": 2, "found": 1, "skipped": 0, "warnings": ["Cannot resolve return_type 'Missing'"]}

    with patch.object(action, "_connect_app", return_value=MagicMock()):
        with patch.object(action, "_resolve_and_validate_package", return_value=MagicMock()):
            with patch("rhapsody_cli.actions.transfer.importer.RhapsodyImporter") as mock_importer:
                with patch("rhapsody_cli.actions.transfer.importer.RhapsodyYaml"):
                    mock_importer.return_value.import_template.return_value = stats
                    action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload == {
        "file": "in.yaml",
        "target_path": "Target",
        "created": 2,
        "found": 1,
        "warnings": ["Cannot resolve return_type 'Missing'"],
        "unresolved": [],
        "saved": True,
    }


def test_import_table_mode_prints_summary(capsys: MagicMock) -> None:
    action = ImportAction()
    args = MagicMock(path=None, file="in.yaml", format="table", dry_run=False, no_save=False, strict=False)
    stats = {"created": 2, "found": 1, "skipped": 0, "warnings": []}

    with patch.object(action, "_connect_app", return_value=MagicMock()):
        with patch.object(action, "_resolve_and_validate_package", return_value=MagicMock()):
            with patch("rhapsody_cli.actions.transfer.importer.RhapsodyImporter") as mock_importer:
                with patch("rhapsody_cli.actions.transfer.importer.RhapsodyYaml"):
                    mock_importer.return_value.import_template.return_value = stats
                    action.execute(args)

    out = capsys.readouterr().out
    assert '"connected"' not in out
    assert "created" in out
    assert "2" in out
