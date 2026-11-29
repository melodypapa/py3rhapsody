"""Unit tests for the ``IRPMessage`` wrapper."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_association_role import IRPAssociationRole
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier_role import IRPClassifierRole
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_execution_occurrence import IRPExecutionOccurrence
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interface_item import IRPInterfaceItem
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_port import IRPPort
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sysml_port import IRPSysMLPort


class TestIRPMessage:
    """Unit tests for the ``IRPMessage`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("Message", properties={"name": "Msg1"})
        msg = IRPMessage(fake)
        assert isinstance(msg, IRPModelElement)
        assert msg.name == "Msg1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("Message", properties={"name": "Msg1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPMessage)

    def test_actual_parameter_list_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"actualParameterList": make_fake_collection([make_fake_element("Class")])})
        msg = IRPMessage(fake)
        assert isinstance(msg.actual_parameter_list, IRPCollection)

    def test_set_actual_parameter_list_calls_com_method(self) -> None:
        fake = make_fake_element("Message")
        collection = IRPCollection(make_fake_collection([make_fake_element("Class")]))
        msg = IRPMessage(fake)
        msg.set_actual_parameter_list(collection)
        fake.setActualParameterList.assert_called_once_with(collection._com)

    def test_communication_connection_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"communicationConnection": make_fake_element("AssociationRole", properties={"name": "conn"})})
        msg = IRPMessage(fake)
        result = msg.communication_connection
        assert cast("IRPAssociationRole", result).name == "conn"

    def test_condition_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"condition": "old"})
        msg = IRPMessage(fake)
        assert msg.condition == "old"
        msg.condition = "new"
        assert fake.condition == "new"

    def test_duration_constraint_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"durationConstraint": "1s"})
        msg = IRPMessage(fake)
        assert msg.duration_constraint == "1s"
        msg.duration_constraint = "2s"
        assert fake.durationConstraint == "2s"

    def test_duration_observation_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"durationObservation": "{d}"})
        msg = IRPMessage(fake)
        assert msg.duration_observation == "{d}"
        msg.duration_observation = "{e}"
        assert fake.durationObservation == "{e}"

    def test_flow_port_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"flowPort": make_fake_element("SysMLPort", properties={"name": "fp"})})
        msg = IRPMessage(fake)
        assert cast("IRPSysMLPort", msg.flow_port).name == "fp"
        replacement = make_fake_element("SysMLPort", properties={"name": "fp2"})
        msg.flow_port = cast("IRPSysMLPort", IRPModelElement(replacement))
        assert fake.flowPort == replacement

    def test_formal_interface_item_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"formalInterfaceItem": make_fake_element("Operation", properties={"name": "op"})})
        msg = IRPMessage(fake)
        assert cast("IRPInterfaceItem", msg.formal_interface_item).name == "op"

    def test_set_formal_interface_item_calls_com_method(self) -> None:
        fake = make_fake_element("Message")
        item = make_fake_element("Operation", properties={"name": "op"})
        msg = IRPMessage(fake)
        msg.set_formal_interface_item(cast("IRPInterfaceItem", IRPModelElement(item)))
        fake.setFormalInterfaceItem.assert_called_once_with(item)

    def test_formal_type_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"formalType": make_fake_element("Class", properties={"name": "FT"})})
        msg = IRPMessage(fake)
        assert cast(IRPModelElement, msg.formal_type).name == "FT"
        replacement = make_fake_element("Class", properties={"name": "FT2"})
        msg.formal_type = IRPModelElement(replacement)
        assert fake.formalType == replacement

    def test_invariant_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"invariant": "inv"})
        msg = IRPMessage(fake)
        assert msg.invariant == "inv"
        msg.invariant = "inv2"
        assert fake.invariant == "inv2"

    def test_message_type_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"messageType": "asynch"})
        msg = IRPMessage(fake)
        assert msg.message_type == "asynch"

    def test_port_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"Port": make_fake_element("Port", properties={"name": "p"})})
        msg = IRPMessage(fake)
        assert cast("IRPPort", msg.port).name == "p"
        replacement = make_fake_element("Port", properties={"name": "p2"})
        msg.port = cast("IRPPort", IRPModelElement(replacement))
        assert fake.Port == replacement

    def test_return_value_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"returnValue": "result"})
        msg = IRPMessage(fake)
        assert msg.return_value == "result"
        msg.return_value = "result2"
        assert fake.returnValue == "result2"

    def test_sequence_number_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"sequenceNumber": "1"})
        msg = IRPMessage(fake)
        assert msg.sequence_number == "1"

    def test_source_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"source": make_fake_element("ClassifierRole", properties={"name": "src"})})
        msg = IRPMessage(fake)
        assert cast("IRPClassifierRole", msg.source).name == "src"

    def test_source_execution_occurrence_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"sourceExecutionOccurrence": make_fake_element("ExecutionOccurrence", properties={"name": "seo"})})
        msg = IRPMessage(fake)
        assert cast("IRPExecutionOccurrence", msg.source_execution_occurrence).name == "seo"

    def test_target_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"target": make_fake_element("ClassifierRole", properties={"name": "tgt"})})
        msg = IRPMessage(fake)
        assert cast("IRPClassifierRole", msg.target).name == "tgt"

    def test_target_execution_occurrence_reads_property(self) -> None:
        fake = make_fake_element("Message", properties={"targetExecutionOccurrence": make_fake_element("ExecutionOccurrence", properties={"name": "teo"})})
        msg = IRPMessage(fake)
        assert cast("IRPExecutionOccurrence", msg.target_execution_occurrence).name == "teo"

    def test_time_constraint_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"timeConstraint": "{t}"})
        msg = IRPMessage(fake)
        assert msg.time_constraint == "{t}"
        msg.time_constraint = "{u}"
        assert fake.timeConstraint == "{u}"

    def test_time_observation_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"timeObservation": "{now}"})
        msg = IRPMessage(fake)
        assert msg.time_observation == "{now}"
        msg.time_observation = "{later}"
        assert fake.timeObservation == "{later}"

    def test_timer_value_reads_and_writes_property(self) -> None:
        fake = make_fake_element("Message", properties={"timerValue": "100"})
        msg = IRPMessage(fake)
        assert msg.timer_value == "100"
        msg.timer_value = "200"
        assert fake.timerValue == "200"

    def test_add_source_execution_occurrence_wraps_result(self) -> None:
        fake = make_fake_element("Message")
        occurrence = make_fake_element("ExecutionOccurrence", properties={"name": "EO1"})
        fake.addSourceExecutionOccurrence.return_value = occurrence
        msg = IRPMessage(fake)
        assert msg.add_source_execution_occurrence().name == "EO1"
        fake.addSourceExecutionOccurrence.assert_called_once_with()

    def test_add_target_execution_occurrence_wraps_result(self) -> None:
        fake = make_fake_element("Message")
        occurrence = make_fake_element("ExecutionOccurrence", properties={"name": "EO2"})
        fake.addTargetExecutionOccurrence.return_value = occurrence
        msg = IRPMessage(fake)
        assert msg.add_target_execution_occurrence().name == "EO2"
        fake.addTargetExecutionOccurrence.assert_called_once_with()

    def test_get_signature_calls_com_method(self) -> None:
        fake = make_fake_element("Message")
        fake.getSignature.return_value = "sig"
        msg = IRPMessage(fake)
        assert msg.get_signature() == "sig"
        fake.getSignature.assert_called_once_with()

    def test_reroute_calls_com_method(self) -> None:
        fake = make_fake_element("Message")
        msg = IRPMessage(fake)
        msg.reroute()
        fake.reroute.assert_called_once_with()
