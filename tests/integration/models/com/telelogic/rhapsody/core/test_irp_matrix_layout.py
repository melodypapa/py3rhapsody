"""Integration tests for IRPMatrixLayout with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_layout import IRPMatrixLayout
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view import IRPMatrixView
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPMatrixLayoutIntegration:
    """Integration tests for IRPMatrixLayout with real Rhapsody COM API.

    A fresh ``addNewAggr("MatrixView")`` view has no layout attached (live COM
    faults ``GetItsMatrixLayout`` with ``Unspecified error`` until one is set),
    so the fixture creates a matrix layout through ``addNewAggr("MatrixLayout")``
    and attaches it with ``setItsMatrixLayout`` before reading it back
    (live-verified 2026-11-30 through the Java API bridge).
    """

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _layout(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPMatrixLayout]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        view = package.add_new_aggr("MatrixView", self._unique(f"{prefix}View"))
        assert isinstance(view, IRPMatrixView)
        created = package.add_new_aggr("MatrixLayout", self._unique(f"{prefix}Layout"))
        assert isinstance(created, IRPMatrixLayout)
        view.set_its_matrix_layout(created)
        layout = view.get_its_matrix_layout()
        assert isinstance(layout, IRPMatrixLayout)
        return package, layout

    def test_get_cell_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixCell")
        try:
            cell_types = layout.get_cell_element_types()

            assert isinstance(cell_types, IRPCollection)
        finally:
            package.delete_from_project()

    def test_set_cell_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetCell")
        try:
            cell_types = layout.get_cell_element_types()

            layout.set_cell_element_types(cell_types)

            assert layout.get_cell_element_types().count == cell_types.count
        finally:
            package.delete_from_project()

    def test_get_from_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixFrom")
        try:
            from_types = layout.get_from_element_types()

            assert isinstance(from_types, IRPCollection)
        finally:
            package.delete_from_project()

    def test_set_from_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetFrom")
        try:
            from_types = layout.get_from_element_types()

            layout.set_from_element_types(from_types)

            assert layout.get_from_element_types().count == from_types.count
        finally:
            package.delete_from_project()

    def test_get_from_element_types_query_to_use(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixFromQuery")
        try:
            assert layout.get_from_element_types_query_to_use() is None
        finally:
            package.delete_from_project()

    def test_set_from_element_types_query_to_use(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetFromQuery")
        try:
            layout.set_from_element_types_query_to_use(None)

            assert layout.get_from_element_types_query_to_use() is None
        finally:
            package.delete_from_project()

    def test_get_from_element_types_use_query_or_elements_list(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixFromMode")
        try:
            assert layout.get_from_element_types_use_query_or_elements_list() in (0, 1)
        finally:
            package.delete_from_project()

    def test_set_from_element_types_use_query_or_elements_list(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetFromMode")
        try:
            layout.set_from_element_types_use_query_or_elements_list(1)

            assert layout.get_from_element_types_use_query_or_elements_list() == 1
        finally:
            package.delete_from_project()

    def test_get_to_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixTo")
        try:
            to_types = layout.get_to_element_types()

            assert isinstance(to_types, IRPCollection)
        finally:
            package.delete_from_project()

    def test_set_to_element_types(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetTo")
        try:
            to_types = layout.get_to_element_types()

            layout.set_to_element_types(to_types)

            assert layout.get_to_element_types().count == to_types.count
        finally:
            package.delete_from_project()

    def test_get_to_element_types_query_to_use(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixToQuery")
        try:
            assert layout.get_to_element_types_query_to_use() is None
        finally:
            package.delete_from_project()

    def test_set_to_element_types_query_to_use(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetToQuery")
        try:
            layout.set_to_element_types_query_to_use(None)

            assert layout.get_to_element_types_query_to_use() is None
        finally:
            package.delete_from_project()

    def test_get_to_element_types_use_query_or_elements_list(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixToMode")
        try:
            assert layout.get_to_element_types_use_query_or_elements_list() in (0, 1)
        finally:
            package.delete_from_project()

    def test_set_to_element_types_use_query_or_elements_list(self, test_project: IRPProject) -> None:
        package, layout = self._layout(test_project, "MatrixSetToMode")
        try:
            layout.set_to_element_types_use_query_or_elements_list(0)

            assert layout.get_to_element_types_use_query_or_elements_list() == 0
        finally:
            package.delete_from_project()
