"""Wrapper for the Java interface ``com.telelogic.rhapsody.core.IRPDestructionEvent``."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPDestructionEvent(IRPMessage):
    """Wraps ``IRPDestructionEvent``: a destruction event in a sequence diagram.

    The JavaDoc interface declares no members of its own; it inherits the
    ``IRPMessage`` API.
    """

    # IRPDestructionEvent method parity checklist:
    # (no owned members)
    # [inherited] irp_message methods (covered by irp_message checklist)
    # [inherited] irp_model_element methods (covered by irp_model_element checklist)
    # No deprecated IRPDestructionEvent methods.

    pass


IRPModelElement.register_wrapper("DestructionEvent", IRPDestructionEvent)
