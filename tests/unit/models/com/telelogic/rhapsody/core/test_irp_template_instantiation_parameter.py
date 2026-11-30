"""Unit tests for IRPTemplateInstantiationParameter (fake COM, no Rhapsody)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_instantiation_parameter import IRPTemplateInstantiationParameter
from tests.unit.models.fakes import make_fake_element


class TestIRPTemplateInstantiationParameter:
    def test_is_model_element(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", properties={"name": "p1"})
        parameter = IRPTemplateInstantiationParameter(fake)
        assert isinstance(parameter, IRPModelElement)
        assert parameter.name == "p1"

    def test_is_registered(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", properties={"name": "p1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTemplateInstantiationParameter)

    def test_arg_value_reads_com_property(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter", properties={"argValue": "int"})
        parameter = IRPTemplateInstantiationParameter(fake)
        assert parameter.arg_value == "int"

    def test_arg_value_writes_com_property(self) -> None:
        fake = make_fake_element("TemplateInstantiationParameter")
        parameter = IRPTemplateInstantiationParameter(fake)
        parameter.arg_value = "int"
        assert fake.argValue == "int"

    def test_type_wraps_com_property(self) -> None:
        classifier = make_fake_element("Class", properties={"name": "C1"})
        fake = make_fake_element("TemplateInstantiationParameter", properties={"type": classifier})
        parameter = IRPTemplateInstantiationParameter(fake)
        result = parameter.type
        assert isinstance(result, IRPClassifier)
        assert result.name == "C1"

    def test_type_writes_com_property(self) -> None:
        classifier = make_fake_element("Class", properties={"name": "C1"})
        fake = make_fake_element("TemplateInstantiationParameter")
        parameter = IRPTemplateInstantiationParameter(fake)
        parameter.type = IRPClassifier(classifier)
        assert fake.type is classifier
