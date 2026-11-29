"""Unit tests for the ``IRPEventReception`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event import IRPEvent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event_reception import IRPEventReception
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPEventReception:
    """Unit tests for the ``IRPEventReception`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("EventReception", properties={"name": "ER1"})
        reception = IRPEventReception(fake)
        assert isinstance(reception, IRPModelElement)
        assert reception.name == "ER1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("EventReception", properties={"name": "ER1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPEventReception)

    def test_get_event_wraps_result(self) -> None:
        fake = make_fake_element("EventReception")
        event = make_fake_element("Event", properties={"name": "Evt1"})
        fake.getEvent.return_value = event
        reception = IRPEventReception(fake)
        result = reception.get_event()
        assert result is not None
        assert result.name == "Evt1"
        fake.getEvent.assert_called_once_with()

    def test_get_event_none(self) -> None:
        fake = make_fake_element("EventReception")
        fake.getEvent.return_value = None
        reception = IRPEventReception(fake)
        assert reception.get_event() is None

    def test_set_event_calls_com_method(self) -> None:
        fake = make_fake_element("EventReception")
        event = make_fake_element("Event", properties={"name": "Evt1"})
        reception = IRPEventReception(fake)
        reception.set_event(IRPEvent(event))
        fake.setEvent.assert_called_once_with(event)
