"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.IRPAssociationRole."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPAssociationRole, IRPInstance
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


def test_association_role_is_an_instance() -> None:
    fake = make_fake_element("AssociationRole")
    role = IRPAssociationRole(fake)

    assert isinstance(role, IRPInstance)


def test_association_role_is_registered_for_meta_class_association_role() -> None:
    fake = make_fake_element("AssociationRole")

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPAssociationRole)


def test_get_classifier_roles_calls_catalogued_method() -> None:
    roles = make_fake_collection([make_fake_element("ClassifierRole", properties={"name": "Role"})])
    fake = make_fake_element("AssociationRole", getClassifierRoles=roles)
    role = IRPAssociationRole(fake)

    result = role.get_classifier_roles()

    fake.getClassifierRoles.assert_called_once_with()
    assert len(result) == 1


def test_get_formal_relations_calls_catalogued_method() -> None:
    relations = make_fake_collection([make_fake_element("Relation", properties={"name": "Rel"})])
    fake = make_fake_element("AssociationRole", getFormalRelations=relations)
    role = IRPAssociationRole(fake)

    result = role.get_formal_relations()

    fake.getFormalRelations.assert_called_once_with()
    assert len(result) == 1


def test_role_type_property_reads_catalogued_com_property() -> None:
    role_type = make_fake_element("Class", properties={"name": "RoleClass"})
    fake = make_fake_element("AssociationRole", properties={"roleType": role_type})

    assert IRPAssociationRole(fake).role_type.name == "RoleClass"
