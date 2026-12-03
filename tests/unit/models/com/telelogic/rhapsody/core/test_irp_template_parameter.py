"""Unit tests for IRPTemplateParameter (fake COM, no Rhapsody)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_parameter import IRPTemplateParameter
from tests.unit.models.fakes import make_fake_element


class TestIRPTemplateParameter:
    def test_is_registered(self) -> None:
        fake = make_fake_element("TemplateParameter", properties={"name": "tp1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTemplateParameter)

    def test_parameter_kind_reads_com_property(self) -> None:
        fake = make_fake_element("TemplateParameter", properties={"parameterKind": "class"})
        tp = IRPTemplateParameter(fake)
        assert tp.parameter_kind == "class"

    def test_parameter_kind_writes_com_property(self) -> None:
        fake = make_fake_element("TemplateParameter")
        tp = IRPTemplateParameter(fake)
        tp.parameter_kind = "type"
        assert fake.parameterKind == "type"

    def test_representative_wraps_com_property(self) -> None:
        representative = make_fake_element("Class", properties={"name": "C1"})
        fake = make_fake_element("TemplateParameter", properties={"representative": representative})
        tp = IRPTemplateParameter(fake)
        result = tp.representative
        assert result is not None and result.name == "C1"

    def test_representative_writes_com_property(self) -> None:
        representative = make_fake_element("Class", properties={"name": "C1"})
        fake = make_fake_element("TemplateParameter")
        tp = IRPTemplateParameter(fake)
        tp.representative = IRPModelElement(representative)
        assert fake.representative is representative

    def test_set_class_type_calls_com_without_arguments(self) -> None:
        fake = make_fake_element("TemplateParameter")
        tp = IRPTemplateParameter(fake)
        tp.set_class_type()
        fake.setClassType.assert_called_once_with()
