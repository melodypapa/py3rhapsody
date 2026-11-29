"""`status --format json` returns a machine-readable payload (Task 2).

The table mode must stay byte-identical (asserted by
``test_session_action.py::TestStatusAction``); these tests pin the JSON
payload: ``connected``, ``session`` (dict or null), ``rhapsody``
(``running``, ``version``, ``active_project``, ``hidden_ui``).
No COM in unit tests — ``SessionManager`` and ``RhapsodyApplication.connect``
are patched.
"""

import json
from datetime import datetime, timedelta
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.session.status import StatusAction
from rhapsody_cli.exceptions import RhapsodyConnectionError
from rhapsody_cli.session import SessionManager


@pytest.fixture()
def session_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    directory = tmp_path / ".rhapsody-cli"
    monkeypatch.setattr(SessionManager, "SESSION_DIR", directory)
    return directory


def _write_session(session_dir: Path, *, minutes: int = 10, age_seconds: int = 0) -> None:
    session_dir.mkdir(parents=True, exist_ok=True)
    last_activity = datetime.now() - timedelta(seconds=age_seconds)
    session = {
        "connected": True,
        "instance_type": "attached",
        "connected_at": last_activity.isoformat(),
        "last_activity": last_activity.isoformat(),
        "timeout_minutes": minutes,
    }
    (session_dir / "session.json").write_text(json.dumps(session))


def _live_app() -> MagicMock:
    app = MagicMock()
    app.version.return_value = "9.3.2"
    active = MagicMock()
    active.name = "TestProject"
    app.active_project.return_value = active
    app.is_hidden_ui = True
    return app


def test_status_json_connected(session_dir: Path, capsys: pytest.CaptureFixture) -> None:
    _write_session(session_dir)
    action = StatusAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.status.RhapsodyApplication.connect", return_value=_live_app()):
        action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload["connected"] is True
    assert payload["session"]["instance_type"] == "attached"
    assert payload["rhapsody"]["running"] is True
    assert payload["rhapsody"]["version"] == "9.3.2"
    assert payload["rhapsody"]["active_project"] == "TestProject"
    assert payload["rhapsody"]["hidden_ui"] is True


@pytest.mark.no_session
def test_status_json_not_connected_still_parses(session_dir: Path, capsys: pytest.CaptureFixture) -> None:
    """Runs with the conftest seeding skipped: SESSION_DIR points at an empty dir."""
    action = StatusAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.status.RhapsodyApplication.connect") as mock_connect:
        action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload["connected"] is False
    assert payload["session"] is None
    assert payload["rhapsody"]["running"] is False
    mock_connect.assert_not_called()  # legacy flow: no probe when not connected


def test_status_json_session_timed_out(session_dir: Path, capsys: pytest.CaptureFixture) -> None:
    _write_session(session_dir, minutes=5, age_seconds=600)  # 10 min ago, 5 min timeout
    action = StatusAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.status.RhapsodyApplication.connect") as mock_connect:
        action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload["connected"] is False
    assert payload["session"] is None
    mock_connect.assert_not_called()


def test_status_json_rhapsody_stopped_reports_running_false(session_dir: Path, capsys: pytest.CaptureFixture) -> None:
    _write_session(session_dir)

    def raise_connection_error(attach_only: bool = False, show_gui: bool = True) -> None:
        raise RhapsodyConnectionError("no instance")

    action = StatusAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.status.RhapsodyApplication.connect", side_effect=raise_connection_error):
        action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload["connected"] is True
    assert payload["rhapsody"]["running"] is False
    assert payload["rhapsody"]["version"] is None


def test_status_table_mode_stays_byte_identical(session_dir: Path, capsys: pytest.CaptureFixture) -> None:
    _write_session(session_dir)
    action = StatusAction()
    args = MagicMock(format="table")

    with patch("rhapsody_cli.actions.session.status.RhapsodyApplication.connect", return_value=_live_app()):
        action.execute(args)

    out = capsys.readouterr().out
    assert "Connected to Rhapsody (instance type: attached)" in out
    assert "Rhapsody version: 9.3.2" in out
    assert '"connected"' not in out  # no JSON in table mode
