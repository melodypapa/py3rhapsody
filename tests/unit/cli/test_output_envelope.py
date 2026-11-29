"""The CLI must expose a stable JSON envelope for agent consumers.

Task 1 of the agent-UX plan: `CliExecutionError` carries `category`/`hint`,
and with the global `--format json` the failure paths emit one JSON object
on **stderr** (result data stays on stdout) instead of the plain log line.
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.cli.cli import main
from rhapsody_cli.exceptions import CliExecutionError


def test_cli_error_carries_category_and_hint() -> None:
    exc = CliExecutionError(
        "Cannot connect to Rhapsody",
        exit_code=3,
        category="connection",
        hint="Check that Rhapsody is running, then run 'rhapsody-cli connect'.",
    )
    assert exc.category == "connection"
    assert exc.hint.startswith("Check that")
    assert str(exc) == "Cannot connect to Rhapsody"


def test_cli_error_defaults_keep_existing_behavior() -> None:
    exc = CliExecutionError("boom")
    assert exc.exit_code == 1
    assert exc.category == "execution"
    assert exc.hint == ""


def test_json_error_is_emitted_on_stderr(capsys: pytest.CaptureFixture) -> None:
    entry = MagicMock()
    entry.run.side_effect = CliExecutionError("boom", exit_code=4, category="validation", hint="check args")
    namespace = MagicMock(format="json", verbose=False, entry=entry)
    with patch("sys.argv", ["rhapsody-cli", "--format", "json", "demo"]):
        with patch("rhapsody_cli.cli.cli.build_registry", return_value={"demo": entry}):
            with patch("rhapsody_cli.cli.cli.build_root_parser") as mock_build:
                parser = MagicMock()
                parser.parse_args.return_value = namespace
                mock_build.return_value = parser
                with pytest.raises(SystemExit) as exc_info:
                    main()
    assert exc_info.value.code == 4
    err = capsys.readouterr().err
    payload = json.loads(err)
    assert payload["ok"] is False
    assert payload["error"]["category"] == "validation"
    assert payload["error"]["message"] == "boom"
    assert payload["error"]["hint"] == "check args"


def test_table_mode_error_keeps_plain_log_path(capsys: pytest.CaptureFixture) -> None:
    entry = MagicMock()
    entry.run.side_effect = CliExecutionError("boom", exit_code=4, category="validation")
    namespace = MagicMock(format="table", verbose=False, entry=entry)
    with patch("sys.argv", ["rhapsody-cli", "demo"]):
        with patch("rhapsody_cli.cli.cli.build_registry", return_value={"demo": entry}):
            with patch("rhapsody_cli.cli.cli.build_root_parser") as mock_build:
                parser = MagicMock()
                parser.parse_args.return_value = namespace
                mock_build.return_value = parser
                with pytest.raises(SystemExit) as exc_info:
                    main()
    assert exc_info.value.code == 4
    err = capsys.readouterr().err
    assert '"ok"' not in err  # no JSON envelope in table mode


def test_generic_exception_gets_internal_category_in_json(capsys: pytest.CaptureFixture) -> None:
    entry = MagicMock()
    entry.run.side_effect = RuntimeError("kaboom")
    namespace = MagicMock(format="json", verbose=False, entry=entry)
    with patch("sys.argv", ["rhapsody-cli", "--format", "json", "demo"]):
        with patch("rhapsody_cli.cli.cli.build_registry", return_value={"demo": entry}):
            with patch("rhapsody_cli.cli.cli.build_root_parser") as mock_build:
                parser = MagicMock()
                parser.parse_args.return_value = namespace
                mock_build.return_value = parser
                with pytest.raises(SystemExit) as exc_info:
                    main()
    assert exc_info.value.code == 1
    payload = json.loads(capsys.readouterr().err)
    assert payload["ok"] is False
    assert payload["error"]["category"] == "internal"
    assert payload["error"]["message"] == "kaboom"
