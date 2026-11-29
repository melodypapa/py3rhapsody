"""Report command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.report import ReportGenerateAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class ReportCommand(AbstractCommand):
    """Report command group - handles report subcommands (generate)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the report subcommand actions."""
        return [ReportGenerateAction()]
