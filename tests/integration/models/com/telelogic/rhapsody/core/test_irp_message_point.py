"""Integration tests for IRPMessagePoint with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier_role import IRPClassifierRole
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message_point import IRPMessagePoint
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPMessagePointIntegration:
    """Integration tests for IRPMessagePoint with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _message_point(self, pkg: IRPPackage) -> tuple[IRPMessagePoint, IRPMessage, IRPClassifierRole, IRPClassifierRole]:
        """Add a real message and return one of the message points it creates."""
        diagram = pkg.add_collaboration_diagram(self._unique("MpDiagram"))
        collaboration = IRPCollaboration(diagram.get_logical_collaboration()._com)
        sender_class = pkg.add_class(self._unique("MpSenderClass"))
        receiver_class = pkg.add_class(self._unique("MpReceiverClass"))
        sender = collaboration.add_classifier_role(self._unique("MpSender"), sender_class)
        receiver = collaboration.add_classifier_role(self._unique("MpReceiver"), receiver_class)
        operation = sender_class.add_operation(self._unique("MpOperation"))

        message = collaboration.add_message(operation, "", sender, receiver)
        points = [point for point in collaboration.message_points]
        assert points
        point = points[0]
        assert isinstance(point, IRPMessagePoint)
        return point, message, sender, receiver

    def test_message(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MpMessagePkg"))
        try:
            point, message, _, _ = self._message_point(pkg)

            assert point.message == message
        finally:
            pkg.delete_from_project()

    def test_type(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MpTypePkg"))
        try:
            point, _, _, _ = self._message_point(pkg)

            # Live contract: the point of a sent message reports the type
            # value 'SENT' (JavaDoc documents no constants for getType).
            assert point.type == "SENT"
        finally:
            pkg.delete_from_project()

    def test_classifier_role(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MpRolePkg"))
        try:
            point, _, sender, receiver = self._message_point(pkg)

            assert point.get_classifier_role() in (sender, receiver)
        finally:
            pkg.delete_from_project()

    def test_interaction_occurrence(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MpOccurrencePkg"))
        try:
            point, _, _, _ = self._message_point(pkg)

            assert point.interaction_occurrence is None
        finally:
            pkg.delete_from_project()

    def test_interaction_operator(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MpOperatorPkg"))
        try:
            point, _, _, _ = self._message_point(pkg)

            assert point.interaction_operator is None
        finally:
            pkg.delete_from_project()
