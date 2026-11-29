"""Codegen command group - dispatches to per-subcommand Action classes."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.codegen import CodegenBuildAction, CodegenCleanAction, CodegenGenerateAction
from rhapsody_cli.commands.abstract_command import AbstractCommand


class CodegenCommand(AbstractCommand):
    """Codegen command group - handles codegen subcommands (generate, build, clean)."""

    def get_actions(self) -> List[AbstractAction]:
        """Return the codegen subcommand actions."""
        return [CodegenGenerateAction(), CodegenBuildAction(), CodegenCleanAction()]
