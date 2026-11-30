"""Unit tests for IRPTag (fake COM, no Rhapsody)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPVariable
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_tag import IRPTag
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPTag:
    def test_tag_is_a_variable(self) -> None:
        fake = make_fake_element("Tag", properties={"name": "MyTag"})
        tag = IRPTag(fake)
        assert isinstance(tag, IRPVariable)
        assert tag.name == "MyTag"

    def test_tag_is_registered_for_meta_class_tag(self) -> None:
        fake = make_fake_element("Tag", properties={"name": "MyTag"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTag)

    def test_base_wraps_com_property(self) -> None:
        base = make_fake_element("Tag", properties={"name": "BaseTag"})
        fake = make_fake_element("Tag", properties={"base": base})
        tag = IRPTag(fake)
        result = tag.base
        assert isinstance(result, IRPTag)
        assert result.name == "BaseTag"

    def test_from_profile_wraps_com_property(self) -> None:
        profile = make_fake_element("Profile", properties={"name": "P1"})
        fake = make_fake_element("Tag", properties={"fromProfile": profile})
        tag = IRPTag(fake)
        result = tag.from_profile
        assert result is not None and result.name == "P1"

    def test_multiplicity_reads_com_property(self) -> None:
        fake = make_fake_element("Tag", properties={"multiplicity": "0..*"})
        assert IRPTag(fake).multiplicity == "0..*"

    def test_multiplicity_writes_com_property(self) -> None:
        fake = make_fake_element("Tag")
        IRPTag(fake).multiplicity = "1"
        assert fake.multiplicity == "1"

    def test_tag_meta_class_reads_com_property(self) -> None:
        fake = make_fake_element("Tag", properties={"tagMetaClass": "Class"})
        assert IRPTag(fake).tag_meta_class == "Class"

    def test_tag_meta_class_writes_com_property(self) -> None:
        fake = make_fake_element("Tag")
        IRPTag(fake).tag_meta_class = "Class"
        assert fake.tagMetaClass == "Class"

    def test_value_reads_com_property(self) -> None:
        fake = make_fake_element("Tag", properties={"value": "v1"})
        assert IRPTag(fake).value == "v1"

    def test_value_writes_com_property(self) -> None:
        fake = make_fake_element("Tag")
        IRPTag(fake).value = "v1"
        assert fake.value == "v1"

    def test_set_tag_context_value_delegates_to_com(self) -> None:
        fake = make_fake_element("Tag")
        elements = IRPCollection(make_fake_collection([]))
        multiplicities = IRPCollection(make_fake_collection([]))
        IRPTag(fake).set_tag_context_value(elements, multiplicities)
        fake.setTagContextValue.assert_called_once_with(elements._com, multiplicities._com)
