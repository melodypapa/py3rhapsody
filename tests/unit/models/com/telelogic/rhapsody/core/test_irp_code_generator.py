"""Unit tests for IRPCodeGenerator."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_code_generator import IRPCodeGenerator
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPCodeGenerator:
    def test_interface_name_binding(self) -> None:
        fake = make_fake_element("CodeGenerator", properties={"interfaceName": "IRPCodeGenerator"})
        assert IRPCodeGenerator(fake).interface_name == "IRPCodeGenerator"

    def test_get_code_annotations_binding(self) -> None:
        fake = make_fake_element("CodeGenerator")
        fake.getCodeAnnotations.return_value = make_fake_collection([make_fake_element("X")])
        element = IRPModelElement(make_fake_element("Class"))
        result = IRPCodeGenerator(fake).get_code_annotations(element, 1)
        assert len(result) == 1
        fake.getCodeAnnotations.assert_called_once_with(element._com, 1)

    def test_get_generated_file_names_binding(self) -> None:
        fake = make_fake_element("CodeGenerator")
        fake.getGeneratedFileNames.return_value = make_fake_collection([make_fake_element("X")])
        element = IRPModelElement(make_fake_element("Class"))
        result = IRPCodeGenerator(fake).get_generated_file_names(element)
        assert len(result) == 1
        fake.getGeneratedFileNames.assert_called_once_with(element._com)
