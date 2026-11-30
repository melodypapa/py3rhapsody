"""Integration tests for IRPCollaboration with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_action_block import IRPActionBlock
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier_role import IRPClassifierRole
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration_diagram import IRPCollaborationDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPCollaborationIntegration:
    """Integration tests for IRPCollaboration with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _collaboration(pkg: IRPPackage) -> tuple[IRPPackage, IRPCollaboration]:
        diagram = pkg.add_collaboration_diagram(f"Collaboration_{uuid.uuid4().hex[:8]}")
        assert isinstance(diagram, IRPCollaborationDiagram)
        collaboration = diagram.get_logical_collaboration()
        assert isinstance(collaboration, IRPCollaboration)
        return pkg, collaboration

    def test_activation_condition(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Activation_ConditionPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            # No documented API populates this read-only property on a fresh collaboration.
            assert collaboration.activation_condition in (0, 1, "", None)
        finally:
            pkg.delete_from_project()

    def test_activation_mode(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Activation_ModePkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            assert collaboration.activation_mode == "Invariant"
        finally:
            pkg.delete_from_project()

    def test_associations(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("AssociationsPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            # No documented API populates this read-only property on a fresh collaboration.
            assert len(list(collaboration.associations)) == 0
        finally:
            pkg.delete_from_project()

    def test_classifier(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ClassifierPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            classifier = pkg.add_class(self._unique("Classifier"))
            role = collaboration.add_classifier_role(self._unique("InstanceLine"), classifier)

            assert role in list(collaboration.classifier)
        finally:
            pkg.delete_from_project()

    def test_execution_occurrences(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Execution_OccurrencesPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            # No documented API populates this read-only property on a fresh collaboration.
            assert len(list(collaboration.execution_occurrences)) == 0
        finally:
            pkg.delete_from_project()

    def test_interaction_occurrences(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Interaction_OccurrencesPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            occurrence = collaboration.add_interaction_occurrence()
            assert occurrence in list(collaboration.interaction_occurrences)
        finally:
            pkg.delete_from_project()

    def test_interaction_operators(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Interaction_OperatorsPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            operator = collaboration.add_interaction_operator()
            assert operator in list(collaboration.interaction_operators)
        finally:
            pkg.delete_from_project()

    def test_message_points(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Message_PointsPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            # No documented API populates this read-only property on a fresh collaboration.
            assert len(list(collaboration.message_points)) == 0
        finally:
            pkg.delete_from_project()

    def test_messages(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("MessagesPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender_class = pkg.add_class(self._unique("SenderClass"))
            receiver_class = pkg.add_class(self._unique("ReceiverClass"))
            sender = collaboration.add_classifier_role(self._unique("Sender"), sender_class)
            receiver = collaboration.add_classifier_role(self._unique("Receiver"), receiver_class)
            operation = sender_class.add_operation(self._unique("MessageOperation"))

            message = collaboration.add_message(operation, "", sender, receiver)

            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_mode(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ModePkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            assert collaboration.mode == "EXISTENTIAL"
        finally:
            pkg.delete_from_project()

    @staticmethod
    def _roles(pkg: IRPPackage, collaboration: IRPCollaboration) -> tuple[IRPClassifierRole, IRPClassifierRole]:
        sender_class = pkg.add_class(f"Sender_{uuid.uuid4().hex[:8]}")
        receiver_class = pkg.add_class(f"Receiver_{uuid.uuid4().hex[:8]}")
        sender = collaboration.add_classifier_role(f"Sender_{uuid.uuid4().hex[:8]}", sender_class)
        receiver = collaboration.add_classifier_role(f"Receiver_{uuid.uuid4().hex[:8]}", receiver_class)
        return sender, receiver

    def test_add_action_block(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Action_BlockPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            action_block = collaboration.add_action_block(sender)
            assert isinstance(action_block, IRPActionBlock)
            assert action_block in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_cancelled_timeout(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Cancelled_TimeoutPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            _, receiver = self._roles(pkg, collaboration)
            message = collaboration.add_cancelled_timeout(receiver)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_condition_mark(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Condition_MarkPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            message = collaboration.add_condition_mark(sender)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_destruction_event(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Destruction_EventPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            message = collaboration.add_destruction_event(sender)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_found_message(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Found_MessagePkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            _, receiver = self._roles(pkg, collaboration)
            message = collaboration.add_found_message(receiver)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_lost_message(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Lost_MessagePkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            message = collaboration.add_lost_message(sender)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_state_invariant_with_time_constraint(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("State_InvariantPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            state_invariant = collaboration.add_state_invariant("ready", sender)
            assert state_invariant in list(collaboration.messages)
            time_constraint = collaboration.add_time_constraint("10ms", state_invariant)
            assert time_constraint in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_time_observation(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Time_ObservationPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender, _ = self._roles(pkg, collaboration)
            state_invariant = collaboration.add_state_invariant("ready", sender)
            time_observation = collaboration.add_time_observation("10ms", state_invariant)
            assert time_observation in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_time_interval(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Time_IntervalPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            _, receiver = self._roles(pkg, collaboration)
            message = collaboration.add_time_interval(receiver)
            assert message in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_system_border(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("System_BorderPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            system_border = collaboration.add_system_border()
            assert system_border in list(collaboration.classifier)
        finally:
            pkg.delete_from_project()

    def test_add_ctor_and_dtor(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Ctor_DtorPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender_class = pkg.add_class(self._unique("SenderClass"))
            sender = collaboration.add_classifier_role(self._unique("Sender"), sender_class)
            # JavaDoc scopes addCtor/addDtor to a real constructor/destructor of
            # the classifier role; a plain operation makes Rhapsody reject both
            # calls with E_FAIL.
            ctor_operation = sender_class.add_constructor("")
            dtor_operation = sender_class.add_destructor()
            ctor = collaboration.add_ctor(ctor_operation, "", sender, sender)
            assert ctor in list(collaboration.messages)
            dtor = collaboration.add_dtor(dtor_operation, "", sender, sender)
            assert dtor in list(collaboration.messages)
        finally:
            pkg.delete_from_project()

    def test_add_reply_message_and_timeout(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("Reply_TimeoutPkg"))
        try:
            _, collaboration = self._collaboration(pkg)
            sender_class = pkg.add_class(self._unique("SenderClass"))
            sender = collaboration.add_classifier_role(self._unique("Sender"), sender_class)
            operation = sender_class.add_operation(self._unique("ReplyOperation"))
            reply = collaboration.add_reply_message(operation, "", sender, sender)
            assert reply in list(collaboration.messages)
            timeout = collaboration.add_timeout(operation, "", sender, sender)
            assert timeout in list(collaboration.messages)
        finally:
            pkg.delete_from_project()
