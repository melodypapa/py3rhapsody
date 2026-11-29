"""`requirement get-by-id` — look up requirements by identifier (Task 11a).

``IRPProject.get_requirements_by_id(requirement_id, return_first_found_only)``
returns an ``IRPCollection``; ``0`` lists every match, ``1`` stops at the first.
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.requirement.get_by_id import RequirementGetByIdAction


def _element(name: str, meta_class: str, guid: str) -> MagicMock:
    element = MagicMock()
    element.name = name
    element.metaClass = meta_class
    element.GUID = guid
    return element


def _project_with(*results: MagicMock) -> MagicMock:
    project = MagicMock()
    project.get_requirements_by_id.return_value = list(results)
    return project


def test_list_mode_passes_zero_and_renders_rows(capsys: pytest.CaptureFixture) -> None:
    action = RequirementGetByIdAction()
    project = _project_with(_element("REQ-1", "Requirement", "g1"), _element("REQ-1b", "Requirement", "g2"))

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(MagicMock(requirement_id="REQ-1", first=False, format="json"))

    project.get_requirements_by_id.assert_called_once_with("REQ-1", 0)
    payload = json.loads(capsys.readouterr().out)
    assert [row["name"] for row in payload] == ["REQ-1", "REQ-1b"]
    assert payload[0]["guid"] == "g1"


def test_first_flag_passes_one(capsys: pytest.CaptureFixture) -> None:
    action = RequirementGetByIdAction()
    project = _project_with(_element("REQ-1", "Requirement", "g1"))

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(MagicMock(requirement_id="REQ-1", first=True, format="json"))

    project.get_requirements_by_id.assert_called_once_with("REQ-1", 1)
    payload = json.loads(capsys.readouterr().out)
    assert len(payload) == 1


def test_empty_result_renders_empty_list(capsys: pytest.CaptureFixture) -> None:
    action = RequirementGetByIdAction()
    project = _project_with()

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(MagicMock(requirement_id="missing", first=False, format="json"))

    assert json.loads(capsys.readouterr().out) == []


def test_table_mode_lists_requirement_names(capsys: pytest.CaptureFixture) -> None:
    action = RequirementGetByIdAction()
    project = _project_with(_element("REQ-1", "Requirement", "g1"))

    with patch.object(action, "_get_active_project", return_value=project):
        action.execute(MagicMock(requirement_id="REQ-1", first=False, format="table"))

    out = capsys.readouterr().out
    assert "REQ-1" in out
    assert '"name"' not in out
