"""Unit tests for IRPConnector."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPConnector
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state import IRPState
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex import IRPStateVertex
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_swimlane import IRPSwimlane
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPConnector:
    def test_is_registered(self) -> None:
        fake = make_fake_element("Connector", properties={"name": "conn1"})

        assert isinstance(IRPModelElement.wrap(fake), IRPConnector)

    def test_is_state_vertex(self) -> None:
        fake = make_fake_element("Connector", properties={"name": "conn1"})

        assert isinstance(IRPConnector(fake), IRPStateVertex)

    def test_connector_type_reads_com_property(self) -> None:
        fake = make_fake_element("Connector", properties={"connectorType": "Junction"})

        assert IRPConnector(fake).connector_type == "Junction"
        fake.getConnectorType.assert_not_called()

    def test_create_default_transition_passes_com_object(self) -> None:
        fake = make_fake_element("Connector")
        fake.createDefaultTransition.return_value = make_fake_element("Transition", properties={"name": "t1"})
        state = make_fake_element("State")

        result = IRPConnector(fake).create_default_transition(IRPState(state))

        assert result.name == "t1"
        fake.createDefaultTransition.assert_called_once_with(state)

    def test_get_derived_in_edges_wraps_collection(self) -> None:
        fake = make_fake_element("Connector")
        fake.getDerivedInEdges.return_value = make_fake_collection([make_fake_element("Transition")])

        assert IRPConnector(fake).get_derived_in_edges().count == 1

    def test_get_derived_out_edge_wraps_result(self) -> None:
        fake = make_fake_element("Connector")
        fake.getDerivedOutEdge.return_value = make_fake_element("Transition", properties={"name": "out"})

        assert IRPConnector(fake).get_derived_out_edge().name == "out"

    def test_get_its_swimlane_wraps_result(self) -> None:
        fake = make_fake_element("Connector")
        fake.getItsSwimlane.return_value = make_fake_element("Swimlane", properties={"name": "lane"})

        assert IRPConnector(fake).get_its_swimlane().name == "lane"

    def test_get_of_state_wraps_result(self) -> None:
        fake = make_fake_element("Connector")
        fake.getOfState.return_value = make_fake_element("State", properties={"name": "st"})

        assert IRPConnector(fake).get_of_state().name == "st"

    def test_is_condition_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isConditionConnector.return_value = 1

        assert IRPConnector(fake).is_condition_connector() == 1

    def test_is_diagram_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isDiagramConnector.return_value = 0

        assert IRPConnector(fake).is_diagram_connector() == 0

    def test_is_fork_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isForkConnector.return_value = 1

        assert IRPConnector(fake).is_fork_connector() == 1

    def test_is_history_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isHistoryConnector.return_value = 0

        assert IRPConnector(fake).is_history_connector() == 0

    def test_is_join_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isJoinConnector.return_value = 1

        assert IRPConnector(fake).is_join_connector() == 1

    def test_is_junction_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isJunctionConnector.return_value = 1

        assert IRPConnector(fake).is_junction_connector() == 1

    def test_is_stub_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isStubConnector.return_value = 0

        assert IRPConnector(fake).is_stub_connector() == 0

    def test_is_termination_connector(self) -> None:
        fake = make_fake_element("Connector")
        fake.isTerminationConnector.return_value = 1

        assert IRPConnector(fake).is_termination_connector() == 1

    def test_set_its_swimlane_passes_com_object(self) -> None:
        fake = make_fake_element("Connector")
        swimlane = make_fake_element("Swimlane")

        IRPConnector(fake).set_its_swimlane(IRPSwimlane(swimlane))

        fake.setItsSwimlane.assert_called_once_with(swimlane)

    def test_set_of_state_passes_com_object(self) -> None:
        fake = make_fake_element("Connector")
        state = make_fake_element("State")

        IRPConnector(fake).set_of_state(IRPState(state))

        fake.setOfState.assert_called_once_with(state)
