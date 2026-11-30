from typing import TYPE_CHECKING, cast

from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_codegen import (
    IRPCodeGenerator,
    IRPExternalCodeGeneratorInvoker,
    IRPRoundTrip,
)
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diag_synth_api import IRPDiagSynthAPI
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_base_external_code_generator_tool import IRPBaseExternalCodeGeneratorTool
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_query import IRPSearchQuery
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_search_manager import IRPSearchManager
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


