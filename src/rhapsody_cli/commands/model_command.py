"""Model command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.model import ModelCheckAction, ModelSearchAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class ModelCommand(AbstractCommand):
    """Model command group - handles model subcommands (search, check)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the model subcommand actions."""
        return [ModelSearchAction(), ModelCheckAction()]
