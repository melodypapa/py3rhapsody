"""Integration tests for IRPExecutionOccurrence with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPExecutionOccurrenceIntegration:
    """Integration tests for IRPExecutionOccurrence with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _message(self, pkg: IRPPackage) -> IRPMessage:
        diagram = pkg.add_collaboration_diagram(self._unique("ExecutionDiagram"))
        collaboration = IRPCollaboration(diagram.get_logical_collaboration()._com)
        sender_class = pkg.add_class(self._unique("ExecutionSenderClass"))
        receiver_class = pkg.add_class(self._unique("ExecutionReceiverClass"))
        sender = collaboration.add_classifier_role(self._unique("ExecutionSender"), sender_class)
        receiver = collaboration.add_classifier_role(self._unique("ExecutionReceiver"), receiver_class)
        operation = sender_class.add_operation(self._unique("ExecutionOperation"))

        message = collaboration.add_message(operation, "", sender, receiver)
        assert isinstance(message, IRPMessage)
        return message

    def test_message(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ExecutionMessagePkg"))
        try:
            message = self._message(pkg)
            occurrence = message.add_target_execution_occurrence()

            assert occurrence.message is not None
            assert occurrence.message.sequence_number == message.sequence_number
        finally:
            pkg.delete_from_project()
