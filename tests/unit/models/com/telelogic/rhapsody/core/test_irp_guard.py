"""Unit tests for the ``IRPGuard`` wrapper."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_guard import IRPGuard
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPGuard:
    """Unit tests for the ``IRPGuard`` COM bindings."""

    def test_is_model_element(self) -> None:
        fake = make_fake_element("Guard", properties={"name": "G1"})
        guard = IRPGuard(fake)
        assert isinstance(guard, IRPModelElement)
        assert guard.name == "G1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("Guard", properties={"name": "G1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPGuard)

    def test_body_reads_property(self) -> None:
        fake = make_fake_element("Guard", properties={"body": "x > 0"})
        guard = IRPGuard(fake)
        assert guard.body == "x > 0"

    def test_body_writes_property(self) -> None:
        fake = make_fake_element("Guard", properties={"body": "x > 0"})
        guard = IRPGuard(fake)
        guard.body = "x > 1"
        assert fake.body == "x > 1"
