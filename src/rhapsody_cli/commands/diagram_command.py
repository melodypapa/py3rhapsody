"""Diagram command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.diagram import DiagramExportAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class DiagramCommand(AbstractCommand):
    """Diagram command group - handles diagram subcommands (export)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the diagram subcommand actions."""
        return [DiagramExportAction()]
