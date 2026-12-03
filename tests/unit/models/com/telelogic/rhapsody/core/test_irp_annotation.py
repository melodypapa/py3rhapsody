"""Fake-COM tests for the JavaDoc-owned IRPAnnotation API."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_annotation import IRPAnnotation
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_unit import IRPUnit
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_annotation_is_a_registered_unit() -> None:
    fake = make_fake_element("Annotation", properties={"name": "Note1"})
    annotation = IRPAnnotation(fake)

    assert isinstance(annotation, IRPUnit)
    assert annotation.name == "Note1"
    assert isinstance(IRPModelElement.wrap(fake), IRPAnnotation)


def test_add_anchor_unwraps_target() -> None:
    fake = make_fake_element("Annotation")
    target = make_fake_element("Class")

    IRPAnnotation(fake).add_anchor(IRPModelElement(target))

    fake.addAnchor.assert_called_once_with(target)


def test_anchored_by_me_property_wraps_collection() -> None:
    anchored = make_fake_collection([make_fake_element("Class")])
    fake = make_fake_element("Annotation", properties={"anchoredByMe": anchored})

    result = IRPAnnotation(fake).anchored_by_me

    assert isinstance(result, IRPCollection)
    assert result._com is anchored


def test_body_property_reads_and_writes() -> None:
    fake = make_fake_element("Annotation", properties={"body": "Some note text"})
    annotation = IRPAnnotation(fake)

    assert annotation.body == "Some note text"

    annotation.body = "New note text"

    assert fake.body == "New note text"


def test_specification_property_reads_and_writes() -> None:
    fake = make_fake_element("Annotation", properties={"specification": "Some spec text"})
    annotation = IRPAnnotation(fake)

    assert annotation.specification == "Some spec text"

    annotation.specification = "New spec text"

    assert fake.specification == "New spec text"


def test_specification_rtf_property_reads_and_writes() -> None:
    fake = make_fake_element("Annotation", properties={"specificationRTF": "{\\rtf1}"})
    annotation = IRPAnnotation(fake)

    assert annotation.specification_rtf == "{\\rtf1}"

    annotation.specification_rtf = "{\\rtf1 new}"

    assert fake.specificationRTF == "{\\rtf1 new}"


def test_is_specification_rtf_uses_catalog_method() -> None:
    fake = make_fake_element("Annotation")
    fake.isSpecificationRTF.return_value = 1

    result = IRPAnnotation(fake).is_specification_rtf()

    fake.isSpecificationRTF.assert_called_once_with()
    assert result is True


def test_remove_anchor_unwraps_target() -> None:
    fake = make_fake_element("Annotation")
    target = make_fake_element("Class")

    IRPAnnotation(fake).remove_anchor(IRPModelElement(target))

    fake.removeAnchor.assert_called_once_with(target)


def test_annotation_declares_pywin_interface_for_generic_dispatch() -> None:
    # addNewAggr returns an IRPModelElement-typed dispatch; the base constructor
    # must cast it to IRPAnnotation so the annotation-owned members are callable.
    assert IRPAnnotation._PYWIN_INTERFACE == "IRPAnnotation"
