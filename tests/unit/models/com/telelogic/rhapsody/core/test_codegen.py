from typing import TYPE_CHECKING, cast

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_codegen import (
    IRPBaseExternalCodeGeneratorTool,
    IRPCodeGenerator,
    IRPCodeGenSimplifiersRegistry,
    IRPDiagSynthAPI,
    IRPExternalCheckRegistry,
    IRPExternalCodeGeneratorInvoker,
    IRPRhapsodyServer,
    IRPRoundTrip,
    IRPSearchManager,
    IRPSearchResult,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_layout import IRPTableLayout
from tests.unit.models.fakes import make_fake_collection, make_fake_element

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view import IRPMatrixView
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_stereotype import IRPStereotype
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_table_view import IRPTableView


class TestRPBaseExternalCodeGeneratorTool:
    def test_advance_code_gen_progress_bar_delegates_to_com(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        obj = IRPBaseExternalCodeGeneratorTool(fake)
        obj.advance_code_gen_progress_bar()
        fake.advanceCodeGenProgressBar.assert_called_once_with()

    def test_should_abort_code_generation_delegates_to_com(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        fake.shouldAbortCodeGeneration.return_value = 1
        obj = IRPBaseExternalCodeGeneratorTool(fake)
        result = obj.should_abort_code_generation()
        fake.shouldAbortCodeGeneration.assert_called_once_with()
        assert result == 1

    def test_write_code_gen_message_delegates_to_com(self) -> None:
        fake = make_fake_element("BaseExternalCodeGeneratorTool")
        obj = IRPBaseExternalCodeGeneratorTool(fake)
        obj.write_code_gen_message("x")
        fake.writeCodeGenMessage.assert_called_once_with("x")


class TestRPCodeGenerator:
    def test_get_code_annotations_delegates_to_com(self) -> None:
        fake = make_fake_element("CodeGenerator")
        target = make_fake_element("X")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getCodeAnnotations.return_value = make_fake_collection([inner])
        obj = IRPCodeGenerator(fake)
        result = obj.get_code_annotations(cast(IRPModelElement, IRPModelElement.wrap(target)), 1)
        fake.getCodeAnnotations.assert_called_once_with(target, 1)
        assert isinstance(result, IRPCollection)
        assert len(result) == 1

    def test_get_generated_file_names_delegates_to_com(self) -> None:
        fake = make_fake_element("CodeGenerator")
        target = make_fake_element("X")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getGeneratedFileNames.return_value = make_fake_collection([inner])
        obj = IRPCodeGenerator(fake)
        result = obj.get_generated_file_names(cast(IRPModelElement, IRPModelElement.wrap(target)))
        fake.getGeneratedFileNames.assert_called_once_with(target)
        assert isinstance(result, IRPCollection)
        assert len(result) == 1


class TestRPDiagSynthAPI:
    def test_add_instance_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        fake.addInstance.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.add_instance(1, "x")
        fake.addInstance.assert_called_once_with(1, "x")
        assert result == 1

    def test_add_synth_s_d_to_model2_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        target = make_fake_element("X")
        fake.addSynthSDToModel2.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.add_synth_sd_to_model2(cast(IRPSequenceDiagram, IRPModelElement.wrap(target)), 1, 1)
        fake.addSynthSDToModel2.assert_called_once_with(target, 1, 1)
        assert result == 1

    def test_create_s_d2_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        target = make_fake_element("X")
        fake.createSD2.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.create_sd2(cast("IRPSequenceDiagram", IRPModelElement.wrap(target)), "x")
        fake.createSD2.assert_called_once_with(target, "x")
        assert result == 1

    def test_receive_message_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        obj = IRPDiagSynthAPI(fake)
        obj.receive_message(1, 1)
        fake.receiveMessage.assert_called_once_with(1, 1)

    def test_remove_synth_s_d_to_model2_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        target = make_fake_element("X")
        fake.removeSynthSDToModel2.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.remove_synth_sd_to_model2(cast(IRPSequenceDiagram, IRPModelElement.wrap(target)))
        fake.removeSynthSDToModel2.assert_called_once_with(target)
        assert result == 1

    def test_s_d_add_condition_mark_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        fake.sDAddConditionMark.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.s_d_add_condition_mark(1, "x", "x", "x")
        fake.sDAddConditionMark.assert_called_once_with(1, "x", "x", "x")
        assert result == 1

    def test_send_message_delegates_to_com(self) -> None:
        fake = make_fake_element("DiagSynthAPI")
        fake.sendMessage.return_value = 1
        obj = IRPDiagSynthAPI(fake)
        result = obj.send_message(1, "x", "x", "x", "x", "x")
        fake.sendMessage.assert_called_once_with(1, "x", "x", "x", "x", "x")
        assert result == 1


class TestRPExternalCheckRegistry:
    def test_append_failed_elements_comments_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalCheckRegistry")
        obj = IRPExternalCheckRegistry(fake)
        obj.append_failed_elements_comments("x")
        fake.appendFailedElementsComments.assert_called_once_with("x")

    def test_set_failed_elements_comments_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalCheckRegistry")
        obj = IRPExternalCheckRegistry(fake)
        obj.set_failed_elements_comments("file.txt")
        fake.setFailedElementsComments.assert_called_once_with("file.txt")


class TestRPRhapsodyServer:
    def test_get_application_delegates_to_com(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        app_fake = make_fake_element("Application")
        fake.getApplication.return_value = app_fake
        obj = IRPRhapsodyServer(fake)
        result = obj.get_application()
        assert isinstance(result, RhapsodyApplication)

    def test_get_hidden_application_delegates_to_com(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        app_fake = make_fake_element("Application")
        fake.getHiddenApplication.return_value = app_fake
        obj = IRPRhapsodyServer(fake)
        result = obj.get_hidden_application()
        assert isinstance(result, RhapsodyApplication)

    def test_get_uninitialized_application_delegates_to_com(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        app_fake = make_fake_element("Application")
        fake.getUninitializedApplication.return_value = app_fake
        obj = IRPRhapsodyServer(fake)
        result = obj.get_uninitialized_application()
        assert isinstance(result, RhapsodyApplication)

    def test_initialize_application_delegates_to_com(self) -> None:
        fake = make_fake_element("RhapsodyServer")
        target = make_fake_element("X")
        obj = IRPRhapsodyServer(fake)
        obj.initialize_application(cast(RhapsodyApplication, IRPModelElement.wrap(target)))
        fake.initializeApplication.assert_called_once_with(target)


class TestRPRoundTrip:
    def test_roundtrip_file_delegates_to_com(self) -> None:
        fake = make_fake_element("RoundTrip")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.roundtripFile.return_value = make_fake_collection([inner])
        obj = IRPRoundTrip(fake)
        result = obj.roundtrip_file("x", 1)
        fake.roundtripFile.assert_called_once_with("x", 1)
        assert isinstance(result, IRPCollection)
        assert len(result) == 1


class TestRPSearchManager:
    def test_create_search_query_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchManager")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.CreateSearchQuery.return_value = inner
        obj = IRPSearchManager(fake)
        result = obj.create_search_query()
        fake.CreateSearchQuery.assert_called_once_with()
        assert isinstance(result, IRPSearchQuery)

    def test_search_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchManager")
        target = make_fake_element("X")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.Search.return_value = make_fake_collection([inner])
        obj = IRPSearchManager(fake)
        result = obj.search(cast(IRPSearchQuery, IRPModelElement.wrap(target)))
        fake.Search.assert_called_once_with(target)
        assert isinstance(result, IRPCollection)
        assert len(result) == 1

    def test_search_and_show_results_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchManager")
        target = make_fake_element("X")
        obj = IRPSearchManager(fake)
        obj.search_and_show_results(cast(IRPSearchQuery, IRPModelElement.wrap(target)))
        fake.SearchAndShowResults.assert_called_once_with(target)

    def test_search_async_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchManager")
        target = make_fake_element("X")
        obj = IRPSearchManager(fake)
        obj.search_async(cast(IRPSearchQuery, IRPModelElement.wrap(target)))
        fake.SearchAsync.assert_called_once_with(target)


class TestRPSearchResult:
    def test_get_matched_field_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchResult")
        fake.getMatchedField.return_value = "value"
        obj = IRPSearchResult(fake)
        assert obj.get_matched_field() == "value"

    def test_get_matched_fields_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchResult")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getMatchedFields.return_value = make_fake_collection([inner])
        obj = IRPSearchResult(fake)
        result = obj.get_matched_fields()
        assert isinstance(result, IRPCollection)
        assert len(result) == 1

    def test_get_matched_object_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchResult")
        inner = make_fake_element("X", properties={"name": "y"})
        fake.getMatchedObject.return_value = inner
        obj = IRPSearchResult(fake)
        result = obj.get_matched_object()
        assert result is not None and result.name == "y"

    def test_get_name_delegates_to_com(self) -> None:
        fake = make_fake_element("SearchResult")
        fake.name = "value"
        obj = IRPSearchResult(fake)
        assert obj.get_name() == "value"


class TestRPCodeGenSimplifiersRegistry:
    def test_notify_simplification_done_delegates_to_com(self) -> None:
        fake = make_fake_element("CodeGenSimplifiersRegistry")
        obj = IRPCodeGenSimplifiersRegistry(fake)
        obj.notify_simplification_done()
        fake.notifySimplificationDone.assert_called_once_with()


class TestRPExternalCodeGeneratorInvoker:
    def test_notify_generation_done_delegates_to_com(self) -> None:
        fake = make_fake_element("ExternalCodeGeneratorInvoker")
        obj = IRPExternalCodeGeneratorInvoker(fake)
        obj.notify_generation_done()
        fake.notifyGenerationDone.assert_called_once_with()


def test_search_manager_constructor_casts_generic_pywin_dispatch() -> None:
    import sys
    from types import ModuleType
    from unittest.mock import Mock, patch

    class RawDispatch:
        pass

    class TypedDispatch:
        pass

    raw = RawDispatch()
    typed = TypedDispatch()
    cast_to = Mock(return_value=typed)
    client_module = ModuleType("win32com.client")
    client_module.__dict__.update({"CastTo": cast_to, "DispatchBaseClass": RawDispatch})
    parent_module = ModuleType("win32com")
    parent_module.__dict__["client"] = client_module

    with patch.dict(sys.modules, {"win32com": parent_module, "win32com.client": client_module}):
        wrapped = IRPSearchManager(raw)

    cast_to.assert_called_once_with(raw, "IRPSearchManager")
    assert wrapped._com is typed
