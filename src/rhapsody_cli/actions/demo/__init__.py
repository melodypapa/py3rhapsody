"""Demo actions: runnable examples from the Rhapsody API getting-started guide."""

from typing import List

from rhapsody_cli.actions.abstract_action import AbstractAction
from rhapsody_cli.actions.demo.model_elements import ModelElementsDemoAction

DEMO_ACTIONS: List[AbstractAction] = [ModelElementsDemoAction()]

__all__ = ["DEMO_ACTIONS"]
