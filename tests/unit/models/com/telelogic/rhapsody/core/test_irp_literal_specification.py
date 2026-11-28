"""Fake-COM unit tests for IRPLiteralSpecification."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_literal_specification import IRPLiteralSpecification
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_is_registered() -> None:
    fake = make_fake_element("LiteralSpecification", properties={"value": "hello"})
    wrapped = IRPModelElement.wrap(fake)
    assert isinstance(wrapped, IRPLiteralSpecification)


def test_value_returns_stored_string() -> None:
    fake = make_fake_element("LiteralSpecification", properties={"value": "hello"})
    spec = IRPLiteralSpecification(fake)
    assert spec.value == "hello"


def test_value_setter_delegates_to_com_property() -> None:
    fake = make_fake_element("LiteralSpecification", properties={"value": "old"})
    spec = IRPLiteralSpecification(fake)
    spec.value = "new"
    assert fake.value == "new"
