"""Unit tests for the ``IRPDestructionEvent`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_destruction_event import IRPDestructionEvent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_message import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPDestructionEvent:
    """Unit tests for the ``IRPDestructionEvent`` COM bindings."""

    def test_is_message(self) -> None:
        fake = make_fake_element("DestructionEvent", properties={"name": "DE1"})
        event = IRPDestructionEvent(fake)
        assert isinstance(event, IRPMessage)
        assert event.name == "DE1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("DestructionEvent", properties={"name": "DE1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPDestructionEvent)
