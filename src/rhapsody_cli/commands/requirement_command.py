"""Requirement command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.requirement import RequirementGetByIdAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class RequirementCommand(AbstractCommand):
    """Requirement command group - handles requirement subcommands (get-by-id)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the requirement subcommand actions."""
        return [RequirementGetByIdAction()]
