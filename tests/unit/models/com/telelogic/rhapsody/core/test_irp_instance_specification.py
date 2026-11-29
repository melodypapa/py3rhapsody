"""Fake-COM unit tests for IRPInstanceSpecification."""

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification import IRPInstanceSpecification
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_is_registered() -> None:
    fake = make_fake_element("InstanceSpecification")
    assert isinstance(IRPModelElement.wrap(fake), IRPInstanceSpecification)


def test_classifier_returns_wrapped_classifier() -> None:
    classifier_com = make_fake_element("Class", properties={"name": "Cls"})
    fake = make_fake_element("InstanceSpecification", properties={"classifier": classifier_com})
    assert IRPInstanceSpecification(fake).classifier.name == "Cls"


def test_classifier_setter_delegates_to_com_property() -> None:
    fake = make_fake_element("InstanceSpecification")
    classifier_com = make_fake_element("Class")
    IRPInstanceSpecification(fake).classifier = IRPClassifier(classifier_com)
    assert fake.classifier is classifier_com


def test_instance_slots_returns_collection() -> None:
    slot_com = make_fake_element("InstanceSlot", properties={"name": "slot"})
    fake = make_fake_element("InstanceSpecification", properties={"instanceSlots": make_fake_collection([slot_com])})
    result = IRPInstanceSpecification(fake).instance_slots
    assert isinstance(result, IRPCollection)
    assert [item.name for item in result] == ["slot"]


def test_populate_slots_delegates() -> None:
    fake = make_fake_element("InstanceSpecification")
    IRPInstanceSpecification(fake).populate_slots()
    fake.populateSlots.assert_called_once_with()


def test_add_instance_slot_raises_not_implemented() -> None:
    spec = IRPInstanceSpecification(make_fake_element("InstanceSpecification"))
    with pytest.raises(NotImplementedError):
        spec.add_instance_slot("slot", IRPModelElement(make_fake_element("Attribute")))


def test_is_root_instance_specification_raises_not_implemented() -> None:
    spec = IRPInstanceSpecification(make_fake_element("InstanceSpecification"))
    with pytest.raises(NotImplementedError):
        spec.is_root_instance_specification()
