"""Regression tests for system-test fixture lifecycle ordering."""

import inspect
from unittest.mock import MagicMock

from tests.integration.conftest import reopen_project
from tests.system.cli.conftest import cli_connection


def test_cli_connection_depends_on_rhapsody_owner() -> None:
    """Keep the Rhapsody owner alive until all CLI fixture teardown is done."""
    fixture_function = cli_connection.__wrapped__

    assert "rhapsody_instance" in inspect.signature(fixture_function).parameters


def test_reopen_project_skips_open_project() -> None:
    """Reopening an already-open project raises RPC_E_SERVERFAULT in Rhapsody."""
    app = MagicMock()
    active = MagicMock()
    active.get_full_path_name.return_value = "Project.rpyx"
    app.active_project.return_value = active

    assert reopen_project(app, "Project.rpyx") is active

    app.open_project.assert_not_called()


def test_reopen_project_closes_open_projects_when_switching() -> None:
    """Switching projects must close hidden duplicates that block COM."""
    app = MagicMock()
    inactive = MagicMock()
    inactive.get_full_path_name.return_value = "Other.rpyx"
    app.active_project.return_value = inactive
    first, second = MagicMock(), MagicMock()
    app.projects = [first, second]
    app.open_project.return_value = MagicMock()

    reopen_project(app, "Project.rpyx")

    first.close.assert_called_once_with()
    second.close.assert_called_once_with()
    app.open_project.assert_called_once_with("Project.rpyx")
