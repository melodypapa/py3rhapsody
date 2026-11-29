"""`model check` — run checkModel and parse the output window (Task 7).

Snapshot mechanics: clear_output_window(title) exists (irp_application.py:822)
→ check_model() → get_output_window_text() (irp_application.py:2169). The
parse reliability of real check output is live-gated (Task 13); here the
line-shape contract is pinned with fakes. Exit 1 when errors are found.
"""

from typing import Any
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.model.check import ModelCheckAction
from rhapsody_cli.exceptions import CliExecutionError


def _app_with_output(text: str) -> MagicMock:
    app = MagicMock()
    app.check_model.return_value = None
    app.get_output_window_text.return_value = text
    return app


def test_check_runs_and_parses_errors_and_warnings(capsys: pytest.CaptureFixture) -> None:

    action = ModelCheckAction()
    app = _app_with_output("Model check complete\n" "Error: Class 'Broken' has no body\n" "Warning: Package 'Empty' is unused\n")

    with patch_check(action, app):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(MagicMock(format="json"))

    assert exc_info.value.exit_code == 1
    # stdout carried the report before the raise
    import json as _json

    payload = _json.loads(capsys.readouterr().out)
    assert payload["errors"] == ["Error: Class 'Broken' has no body"]
    assert payload["warnings"] == ["Warning: Package 'Empty' is unused"]
    assert "Model check complete" in payload["raw"]


def test_check_exits_1_when_errors_found() -> None:
    action = ModelCheckAction()
    app = _app_with_output("Error: something is broken\n")

    with patch_check(action, app):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(MagicMock(format="json"))

    assert exc_info.value.exit_code == 1
    assert exc_info.value.category == "validation"


def test_check_passes_clean_model(capsys: pytest.CaptureFixture) -> None:
    import json

    action = ModelCheckAction()
    app = _app_with_output("Model check complete\nNo issues found\n")

    with patch_check(action, app):
        action.execute(MagicMock(format="json"))

    payload = json.loads(capsys.readouterr().out)
    assert payload["errors"] == []
    assert payload["warnings"] == []


def test_check_clears_window_before_running() -> None:
    action = ModelCheckAction()
    app = _app_with_output("")

    with patch_check(action, app):
        action.execute(MagicMock(format="json"))

    call_order = [call[0] for call in app.mock_calls if call[0] in ("clear_output_window", "check_model", "get_output_window_text")]
    assert call_order == ["clear_output_window", "check_model", "get_output_window_text"]


def test_check_table_mode_lists_counts(capsys: pytest.CaptureFixture) -> None:
    action = ModelCheckAction()
    app = _app_with_output("Error: a\nWarning: b\nWarning: c\n")

    with patch_check(action, app):
        with pytest.raises(CliExecutionError):
            action.execute(MagicMock(format="table"))

    out = capsys.readouterr().out
    assert '"errors"' not in out  # table mode, no JSON payload
    assert "Error" in out and "a" in out
    assert "Warning" in out and "c" in out


def patch_check(action: ModelCheckAction, app: MagicMock) -> Any:
    """Patch _connect_app; the patcher is usable as a context manager."""
    return patch.object(action, "_connect_app", return_value=app)
