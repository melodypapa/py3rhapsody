"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.IRPGeneralization."""

from typing import cast

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPGeneralization
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_generalization_is_a_model_element() -> None:
    fake = make_fake_element("Generalization")
    gen = IRPGeneralization(fake)

    assert isinstance(gen, IRPModelElement)


def test_generalization_is_registered_for_meta_class_generalization() -> None:
    fake = make_fake_element("Generalization")

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPGeneralization)


def test_base_class_property_reads_and_writes_catalogued_com_property() -> None:
    base = make_fake_element("Class", properties={"name": "Base"})
    other = make_fake_element("Class", properties={"name": "Other"})
    gen = IRPGeneralization(make_fake_element("Generalization", properties={"baseClass": base}))

    assert gen.base_class.name == "Base"

    gen.base_class = cast(IRPClassifier, IRPModelElement.wrap(other))

    assert gen.base_class.name == "Other"


def test_derived_class_property_reads_and_writes_catalogued_com_property() -> None:
    derived = make_fake_element("Class", properties={"name": "Derived"})
    other = make_fake_element("Class", properties={"name": "Other"})
    gen = IRPGeneralization(make_fake_element("Generalization", properties={"derivedClass": derived}))

    assert gen.derived_class.name == "Derived"

    gen.derived_class = cast(IRPClassifier, IRPModelElement.wrap(other))

    assert gen.derived_class.name == "Other"


def test_extension_point_property_reads_and_writes_catalogued_com_property() -> None:
    gen = IRPGeneralization(make_fake_element("Generalization", properties={"extensionPoint": "Point"}))

    assert gen.extension_point == "Point"

    gen.extension_point = "Other"

    assert gen.extension_point == "Other"


def test_is_virtual_property_reads_and_writes_catalogued_com_property() -> None:
    gen = IRPGeneralization(make_fake_element("Generalization", properties={"isVirtual": 1}))

    assert gen.is_virtual == 1

    gen.is_virtual = 0

    assert gen.is_virtual == 0


def test_visibility_property_reads_and_writes_catalogued_com_property() -> None:
    gen = IRPGeneralization(make_fake_element("Generalization", properties={"visibility": "public"}))

    assert gen.visibility == "public"

    gen.visibility = "private"

    assert gen.visibility == "private"
