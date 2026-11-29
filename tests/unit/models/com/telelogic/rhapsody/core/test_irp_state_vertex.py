"""Fake-COM tests for the JavaDoc-owned IRPStateVertex API."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_state_vertex import IRPStateVertex
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_statemachine import IRPState
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_transition import IRPTransition
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_state_vertex_is_registered_model_element() -> None:
    fake = make_fake_element("StateVertex", properties={"name": "SV1"})
    vertex = IRPStateVertex(fake)

    assert isinstance(vertex, IRPModelElement)
    assert vertex.name == "SV1"
    assert isinstance(IRPModelElement.wrap(fake), IRPStateVertex)


def test_add_flow_unwraps_target_and_wraps_transition() -> None:
    fake = make_fake_element("StateVertex")
    target = make_fake_element("StateVertex")
    transition = make_fake_element("Transition")
    fake.addFlow.return_value = transition

    result = IRPStateVertex(fake).add_flow("ControlFlow", IRPStateVertex(target))

    fake.addFlow.assert_called_once_with("ControlFlow", target)
    assert isinstance(result, IRPTransition)
    assert result._com is transition


def test_add_transition_unwraps_target_and_wraps_transition() -> None:
    fake = make_fake_element("StateVertex")
    target = make_fake_element("StateVertex")
    transition = make_fake_element("Transition")
    fake.addTransition.return_value = transition

    result = IRPStateVertex(fake).add_transition(IRPStateVertex(target))

    fake.addTransition.assert_called_once_with(target)
    assert isinstance(result, IRPTransition)
    assert result._com is transition


def test_delete_transition_unwraps_transition() -> None:
    fake = make_fake_element("StateVertex")
    transition = make_fake_element("Transition")

    IRPStateVertex(fake).delete_transition(IRPTransition(transition))

    fake.deleteTransition.assert_called_once_with(transition)


def test_get_in_transitions_wraps_collection() -> None:
    fake = make_fake_element("StateVertex")
    incoming = make_fake_collection([make_fake_element("Transition")])
    fake.getInTransitions.return_value = incoming

    result = IRPStateVertex(fake).get_in_transitions()

    fake.getInTransitions.assert_called_once_with()
    assert isinstance(result, IRPCollection)
    assert result._com is incoming


def test_get_out_transitions_wraps_collection() -> None:
    fake = make_fake_element("StateVertex")
    outgoing = make_fake_collection([make_fake_element("Transition")])
    fake.getOutTransitions.return_value = outgoing

    result = IRPStateVertex(fake).get_out_transitions()

    fake.getOutTransitions.assert_called_once_with()
    assert isinstance(result, IRPCollection)
    assert result._com is outgoing


def test_parent_property_wraps_parent_state() -> None:
    parent_com = make_fake_element("State")
    fake = make_fake_element("StateVertex", properties={"parent": parent_com})

    result = IRPStateVertex(fake).parent

    assert isinstance(result, IRPState)
    assert result._com is parent_com


def test_parent_setter_writes_com_property() -> None:
    fake = make_fake_element("StateVertex")
    parent_com = make_fake_element("State")
    vertex = IRPStateVertex(fake)

    vertex.parent = IRPState(parent_com)

    assert fake.parent is parent_com
