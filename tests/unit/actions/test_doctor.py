"""`doctor` command: environment diagnostics (Task 3).

Checks: python, session_file, session_valid, rhapsody_running, version,
active_project, license_hint — each ``{ok: bool, detail: str}``. Exit code
0 when all critical checks pass, 3 otherwise (diagnostics). Everything is
injected; no COM in unit tests.
"""

import json
from datetime import datetime
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.session.doctor import DoctorAction
from rhapsody_cli.exceptions import CliExecutionError, RhapsodyConnectionError
from rhapsody_cli.session import SessionManager

EXPECTED_CHECKS = {
    "python",
    "session_file",
    "session_valid",
    "rhapsody_running",
    "version",
    "active_project",
    "license_hint",
}


def _live_app() -> MagicMock:
    app = MagicMock()
    app.version.return_value = "9.3.2"
    active = MagicMock()
    active.name = "TestProject"
    app.active_project.return_value = active
    app.is_hidden_ui = True
    return app


@pytest.fixture()
def seeded_session(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    directory = tmp_path / ".rhapsody-cli"
    directory.mkdir(parents=True, exist_ok=True)
    session = {
        "connected": True,
        "instance_type": "attached",
        "connected_at": datetime.now().isoformat(),
        "last_activity": datetime.now().isoformat(),
        "timeout_minutes": 30,
    }
    (directory / "session.json").write_text(json.dumps(session))
    monkeypatch.setattr(SessionManager, "SESSION_DIR", directory)
    return directory


def test_doctor_json_all_checks_present(seeded_session: Path, capsys: pytest.CaptureFixture) -> None:
    action = DoctorAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.doctor.RhapsodyApplication.connect", return_value=_live_app()):
        action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert set(payload["checks"]) == EXPECTED_CHECKS
    for check in payload["checks"].values():
        assert set(check) == {"ok", "detail"}
    assert payload["checks"]["rhapsody_running"]["ok"] is True
    assert payload["checks"]["version"]["detail"] == "9.3.2"
    assert payload["checks"]["active_project"]["detail"] == "TestProject"
    assert payload["checks"]["session_valid"]["ok"] is True


def test_doctor_exits_zero_when_critical_checks_pass(seeded_session: Path) -> None:
    action = DoctorAction()
    args = MagicMock(format="json")

    with patch("rhapsody_cli.actions.session.doctor.RhapsodyApplication.connect", return_value=_live_app()):
        action.execute(args)  # no raise


def test_doctor_exits_3_when_rhapsody_stopped(seeded_session: Path) -> None:
    action = DoctorAction()
    args = MagicMock(format="json")

    def raise_connection_error(attach_only: bool = False, show_gui: bool = True) -> None:
        raise RhapsodyConnectionError("no running instance")

    with patch("rhapsody_cli.actions.session.doctor.RhapsodyApplication.connect", side_effect=raise_connection_error):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(args)

    assert exc_info.value.exit_code == 3
    assert exc_info.value.category == "diagnostics"


def test_doctor_license_hint_derives_from_failure_text(seeded_session: Path, capsys: pytest.CaptureFixture) -> None:
    action = DoctorAction()
    args = MagicMock(format="json")

    def raise_connection_error(attach_only: bool = False, show_gui: bool = True) -> None:
        raise RhapsodyConnectionError("licence checkout failed")

    with patch("rhapsody_cli.actions.session.doctor.RhapsodyApplication.connect", side_effect=raise_connection_error):
        with pytest.raises(CliExecutionError):
            action.execute(args)

    payload = json.loads(capsys.readouterr().out)
    assert payload["checks"]["license_hint"]["ok"] is False
    assert "licence checkout failed" in payload["checks"]["license_hint"]["detail"]


def test_doctor_table_mode_lists_checks(seeded_session: Path, capsys: pytest.CaptureFixture) -> None:
    action = DoctorAction()
    args = MagicMock(format="table")

    with patch("rhapsody_cli.actions.session.doctor.RhapsodyApplication.connect", return_value=_live_app()):
        action.execute(args)  # all critical checks pass: no raise

    out = capsys.readouterr().out
    for check in EXPECTED_CHECKS:
        assert check in out


def test_doctor_registered_in_registry() -> None:
    from rhapsody_cli.cli.cli import build_registry

    assert "doctor" in build_registry()
