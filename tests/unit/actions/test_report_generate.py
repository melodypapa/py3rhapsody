"""`report generate` — ReporterPLUS report generation (agent-UX Task 11a).

``IRPProject.generate_report`` takes six arguments in order:
``(model_scope, template_name, doc_type, file_path, show_document, silent_mode)``.
CI-safe defaults are ``show_document=0`` and ``silent_mode=1``.
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.report.generate import ReportGenerateAction
from rhapsody_cli.exceptions import CliExecutionError


def _args(**overrides: object) -> MagicMock:
    defaults = {
        "scope": "Pkg",
        "template": "tpl.rtf",
        "doc_type": "html",
        "file": "out.html",
        "show": False,
        "dry_run": False,
        "yes": True,
        "format": "json",
    }
    defaults.update(overrides)
    return MagicMock(**defaults)


def test_generate_passes_six_arguments_in_order() -> None:
    action = ReportGenerateAction()
    project = MagicMock()
    project.name = "Demo"

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(_args())

    project.generate_report.assert_called_once_with("Pkg", "tpl.rtf", "html", "out.html", 0, 1)


def test_scope_defaults_to_project_name_and_document_stays_hidden() -> None:
    action = ReportGenerateAction()
    project = MagicMock()
    project.name = "Demo"

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(_args(scope=None))

    project.generate_report.assert_called_once_with("Demo", "tpl.rtf", "html", "out.html", 0, 1)


def test_show_flag_opens_the_document() -> None:
    action = ReportGenerateAction()
    project = MagicMock()
    project.name = "Demo"

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(_args(show=True))

    assert project.generate_report.call_args.args[4] == 1


def test_dry_run_reports_plan_without_com(capsys: pytest.CaptureFixture) -> None:
    action = ReportGenerateAction()

    with patch.object(action, "_get_active_project") as get_project:
        action.execute(_args(dry_run=True))

    get_project.assert_not_called()
    payload = json.loads(capsys.readouterr().out)
    assert payload["planned"] == "generate_report"
    assert payload["file"] == "out.html"


def test_non_interactive_without_yes_refuses() -> None:
    action = ReportGenerateAction()
    project = MagicMock()

    with patch.object(action, "_get_active_project", return_value=project):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(_args(yes=False))

    assert exc_info.value.exit_code == 2
    assert exc_info.value.category == "validation"
    project.generate_report.assert_not_called()


def test_success_payload_reports_generation(capsys: pytest.CaptureFixture) -> None:
    action = ReportGenerateAction()
    project = MagicMock()
    project.name = "Demo"

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(_args())

    payload = json.loads(capsys.readouterr().out)
    assert payload["generated"] is True
    assert payload["scope"] == "Pkg"
    assert payload["silent_mode"] == 1
