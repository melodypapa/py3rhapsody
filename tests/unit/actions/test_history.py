"""`history undo|redo` — expose Rhapsody's own undo stack (Task 11a).

``can_undo()`` / ``can_redo()`` gate the call; when the stack is empty the
command fails with an actionable message instead of invoking COM blindly.
Transaction APIs (``start_undo_transaction``) stay unexposed until their
semantics are confirmed live (plan risk #3).
"""

import json
from unittest.mock import MagicMock, patch

import pytest

from rhapsody_cli.actions.history.redo import HistoryRedoAction
from rhapsody_cli.actions.history.undo import HistoryUndoAction
from rhapsody_cli.exceptions import CliExecutionError


def test_undo_checks_then_calls_undo(capsys: pytest.CaptureFixture) -> None:
    action = HistoryUndoAction()
    app = MagicMock()
    app.can_undo.return_value = 1

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(format="json"))

    app.can_undo.assert_called_once_with()
    app.undo.assert_called_once_with()
    assert json.loads(capsys.readouterr().out)["undone"] is True


def test_undo_unavailable_raises_without_calling_undo() -> None:
    action = HistoryUndoAction()
    app = MagicMock()
    app.can_undo.return_value = 0

    with patch.object(action, "_connect_app", return_value=app):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(MagicMock(format="json"))

    app.undo.assert_not_called()
    assert "undo" in str(exc_info.value).lower()
    assert exc_info.value.hint


def test_redo_checks_then_calls_redo(capsys: pytest.CaptureFixture) -> None:
    action = HistoryRedoAction()
    app = MagicMock()
    app.can_redo.return_value = 1

    with patch.object(action, "_connect_app", return_value=app):
        action.execute(MagicMock(format="json"))

    app.can_redo.assert_called_once_with()
    app.redo.assert_called_once_with()
    assert json.loads(capsys.readouterr().out)["redone"] is True


def test_redo_unavailable_raises_without_calling_redo() -> None:
    action = HistoryRedoAction()
    app = MagicMock()
    app.can_redo.return_value = 0

    with patch.object(action, "_connect_app", return_value=app):
        with pytest.raises(CliExecutionError) as exc_info:
            action.execute(MagicMock(format="json"))

    app.redo.assert_not_called()
    assert "redo" in str(exc_info.value).lower()
