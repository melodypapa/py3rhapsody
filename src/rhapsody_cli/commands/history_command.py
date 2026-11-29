"""History command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.history import HistoryRedoAction, HistoryUndoAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class HistoryCommand(AbstractCommand):
    """History command group - handles history subcommands (undo, redo)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the history subcommand actions."""
        return [HistoryUndoAction(), HistoryRedoAction()]
