"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_values classes."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPValueSpecification
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestRPValueSpecification:
    def test_is_registered(self) -> None:
        fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPValueSpecification)

    def test_can_be_instantiated(self) -> None:
        fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
        vs = IRPValueSpecification(fake)
        assert vs.name == "VS1"
