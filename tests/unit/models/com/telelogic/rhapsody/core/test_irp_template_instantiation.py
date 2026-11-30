"""Unit tests for IRPTemplateInstantiation (fake COM, no Rhapsody)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_instantiation import IRPTemplateInstantiation
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPTemplateInstantiation:
    def test_is_registered(self) -> None:
        fake = make_fake_element("TemplateInstantiation", properties={"name": "TI1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTemplateInstantiation)

    def test_template_instantiation_parameters_returns_collection(self) -> None:
        parameter = make_fake_element("TemplateInstantiationParameter", properties={"name": "p1"})
        fake = make_fake_element("TemplateInstantiation", properties={"templateInstantiationParameters": make_fake_collection([parameter])})
        ti = IRPTemplateInstantiation(fake)

        result = ti.template_instantiation_parameters

        assert isinstance(result, IRPCollection)
        assert [item.name for item in result] == ["p1"]
