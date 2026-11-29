"""Config command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.config import ConfigInitAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class ConfigCommand(AbstractCommand):
    """Config command group - handles config subcommands (init)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the config subcommand actions."""
        return [ConfigInitAction()]
