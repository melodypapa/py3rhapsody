"""Fake-COM unit tests for IRPValueSpecification."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_value_specification import IRPValueSpecification
from tests.unit.models.fakes import make_fake_element


def test_is_registered() -> None:
    fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
    assert isinstance(IRPModelElement.wrap(fake), IRPValueSpecification)


def test_can_be_instantiated() -> None:
    fake = make_fake_element("ValueSpecification", properties={"name": "VS1"})
    assert IRPValueSpecification(fake).name == "VS1"
