"""Unit tests for the ``IRPEvent`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event import IRPEvent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPEvent:
    """Unit tests for the ``IRPEvent`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("Event", properties={"name": "Evt1"})
        event = IRPEvent(fake)
        assert isinstance(event, IRPModelElement)
        assert event.name == "Evt1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("Event", properties={"name": "Evt1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPEvent)

    def test_base_event_reads_property(self) -> None:
        fake = make_fake_element("Event", properties={"baseEvent": make_fake_element("Event", properties={"name": "Base"})})
        event = IRPEvent(fake)
        assert event.base_event is not None
        assert event.base_event.name == "Base"

    def test_base_event_writes_property(self) -> None:
        fake = make_fake_element("Event")
        base = make_fake_element("Event", properties={"name": "Base"})
        event = IRPEvent(fake)
        event.base_event = IRPEvent(base)
        assert fake.baseEvent == base

    def test_super_event_reads_property(self) -> None:
        fake = make_fake_element("Event", properties={"superEvent": make_fake_element("Event", properties={"name": "Super"})})
        event = IRPEvent(fake)
        assert event.super_event is not None
        assert event.super_event.name == "Super"

    def test_super_event_writes_property(self) -> None:
        fake = make_fake_element("Event")
        super_event = make_fake_element("Event", properties={"name": "Super"})
        event = IRPEvent(fake)
        event.super_event = IRPEvent(super_event)
        assert fake.superEvent == super_event
