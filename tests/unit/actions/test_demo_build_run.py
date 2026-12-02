"""Unit tests for the build-run demo action (PDF sections 14-19)."""

import argparse
from pathlib import Path
from typing import cast
from unittest.mock import MagicMock

import pytest

from rhapsody_cli.actions.demo import DEMO_ACTIONS
from rhapsody_cli.actions.demo.build_run import BuildRunDemoAction, run
from rhapsody_cli.application import RhapsodyApplication


def test_action_registration() -> None:
    action = BuildRunDemoAction()
    assert action.command_id == "build-run"
    parser = argparse.ArgumentParser()
    sub = parser.add_subparsers(dest="subcommand")
    action.init_arguments(sub)
    assert parser.parse_args(["build-run"]).keep is False


def test_action_listed_in_demo_command() -> None:
    assert any(isinstance(action, BuildRunDemoAction) for action in DEMO_ACTIONS)


def test_build_run_skips_when_jdk_is_missing(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """An empty configured JDK directory skips generation/build/run cleanly."""
    monkeypatch.setattr("rhapsody_cli.actions.demo.support.DEMO_ROOT", tmp_path)
    monkeypatch.setenv("RHAPSODY_DEMO_JDK", str(tmp_path))
    app = MagicMock()
    project = MagicMock()
    app.open_project.return_value = project

    summary = run(cast(RhapsodyApplication, app))

    assert summary["skipped"] == ["SKIP [2/13] Build and run: no JDK found (set RHAPSODY_DEMO_JDK)"]
    app.generate.assert_not_called()
    app.build.assert_not_called()
    app.run_application.assert_not_called()
    project.close.assert_called_once()
    assert not Path(summary["results"]["project_file"]).exists()
