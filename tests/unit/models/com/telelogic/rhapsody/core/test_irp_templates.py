"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_templates classes."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPTemplateInstantiationParameter
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestRPTemplateInstantiationParameter:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", properties={"name": "p1"})
        param = IRPTemplateInstantiationParameter(fake)
        assert isinstance(param, IRPModelElement)
        assert param.name == "p1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", properties={"name": "p1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTemplateInstantiationParameter)

    def test_get_arg_value_returns_string(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", getArgValue="int")
        param = IRPTemplateInstantiationParameter(fake)
        assert param.get_arg_value() == "int"

    def test_get_type_wraps_result(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter")
        clf = make_fake_element("Class", properties={"name": "C1"})
        fake.getType.return_value = clf
        param = IRPTemplateInstantiationParameter(fake)
        wrapped = param.get_type()
        assert wrapped.name == "C1"

    def test_set_arg_value_delegates(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter")
        param = IRPTemplateInstantiationParameter(fake)
        param.set_arg_value("int")
        fake.setArgValue.assert_called_once_with("int")

    def test_set_type_delegates(self) -> None:
        from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier

        fake = make_fake_element("TemplateInstantiationParameter")
        clf = make_fake_element("Class", properties={"name": "C1"})
        param = IRPTemplateInstantiationParameter(fake)
        param.set_type(IRPClassifier(clf))
        fake.setType.assert_called_once_with(clf)
