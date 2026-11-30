"""Unit tests for IRPFile."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file import IRPFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestIRPFile:

    def test_add_element_binding(self) -> None:
        fake = make_fake_element("File")
        arg_element = make_fake_element("X")
        IRPFile(fake).add_element(IRPModelElement.wrap(arg_element), "x")  # type: ignore[arg-type]
        fake.addElement.assert_called_once_with(arg_element, "x")

    def test_add_model_element_binding(self) -> None:
        fake = make_fake_element("File")
        arg_element = make_fake_element("X")
        IRPFile(fake).add_model_element(IRPModelElement.wrap(arg_element), "x")  # type: ignore[arg-type]
        fake.addModelElement.assert_called_once_with(arg_element, "x")

    def test_add_package_to_scope_binding(self) -> None:
        fake = make_fake_element("File")
        arg_p = make_fake_element("X")
        IRPFile(fake).add_package_to_scope(IRPModelElement.wrap(arg_p))  # type: ignore[arg-type]
        fake.addPackageToScope.assert_called_once_with(arg_p)

    def test_add_text_element_binding(self) -> None:
        fake = make_fake_element("File")
        IRPFile(fake).add_text_element("x")
        fake.addTextElement.assert_called_once_with("x")

    def test_add_to_scope_binding(self) -> None:
        fake = make_fake_element("File")
        arg_element = make_fake_element("X")
        IRPFile(fake).add_to_scope(IRPModelElement.wrap(arg_element))  # type: ignore[arg-type]
        fake.addToScope.assert_called_once_with(arg_element)

    def test_get_elements_binding(self) -> None:
        inner = make_fake_collection([make_fake_element("X")])
        fake = make_fake_element("File", properties={"elements": inner})
        result = IRPFile(fake).elements
        assert isinstance(result, IRPCollection)
        assert result.count == 1

    def test_get_file_fragments_binding(self) -> None:
        inner = make_fake_collection([make_fake_element("X")])
        fake = make_fake_element("File", properties={"fileFragments": inner})
        result = IRPFile(fake).file_fragments
        assert isinstance(result, IRPCollection)
        assert result.count == 1

    def test_get_file_type_binding(self) -> None:
        inner = "v"
        fake = make_fake_element("File", properties={"fileType": inner})
        result = IRPFile(fake).file_type
        assert result == inner

    def test_get_files_binding(self) -> None:
        inner = make_fake_collection([make_fake_element("X")])
        fake = make_fake_element("File", properties={"files": inner})
        result = IRPFile(fake).files
        assert isinstance(result, IRPCollection)
        assert result.count == 1

    def test_get_imp_name_binding(self) -> None:
        fake = make_fake_element("File")
        fake.getImpName.return_value = "v"
        result = IRPFile(fake).get_imp_name(1)
        assert result is not None
        fake.getImpName.assert_called_once_with(1)

    def test_get_path_binding(self) -> None:
        fake = make_fake_element("File")
        fake.path.return_value = "v"
        result = IRPFile(fake).get_path(1)
        assert result is not None
        fake.path.assert_called_once_with(1)

    def test_get_spec_name_binding(self) -> None:
        fake = make_fake_element("File")
        fake.getSpecName.return_value = "v"
        result = IRPFile(fake).get_spec_name(1)
        assert result is not None
        fake.getSpecName.assert_called_once_with(1)

    def test_is_empty_binding(self) -> None:
        fake = make_fake_element("File")
        fake.isEmpty.return_value = 1
        result = IRPFile(fake).is_empty()
        assert result is not None
        fake.isEmpty.assert_called_once_with()

    def test_set_file_type_binding(self) -> None:
        fake = make_fake_element("File", properties={})
        IRPFile(fake).file_type = "v"
        assert fake.fileType == "v"

    def test_set_path_binding(self) -> None:
        fake = make_fake_element("File")
        IRPFile(fake).set_path("x")
        fake.setPath.assert_called_once_with("x")
