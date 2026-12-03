"""Integration tests for IRPMatrixView with live Rhapsody COM API."""

import uuid

import pytest
from win32com.client import CastTo

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_layout import IRPMatrixLayout
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view import IRPMatrixView
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPMatrixViewIntegration:
    """Integration tests for IRPMatrixView with real Rhapsody COM API.

    The fixture creates the view and its layout through ``addNewAggr``, then
    attaches them through the documented ``setItsMatrixLayout`` method. The
    five members absent from the pywin32 catalog raise ``NotImplementedError``
    before dispatch and are asserted here with their documented evidence.
    """

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _matrix_view(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPMatrixView]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        matrix_view = package.add_new_aggr("MatrixView", self._unique(f"{prefix}View"))
        matrix_layout = package.add_new_aggr("MatrixLayout", self._unique(f"{prefix}Layout"))
        assert isinstance(matrix_view, IRPMatrixView)
        assert isinstance(matrix_layout, IRPMatrixLayout)
        view = IRPMatrixView(CastTo(matrix_view._com, "IRPMatrixView"))
        layout = IRPMatrixLayout(CastTo(matrix_layout._com, "IRPMatrixLayout"))
        view.set_its_matrix_layout(layout)
        view.open()
        return package, view

    def test_include_descendants_from_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewFromScope")
        try:
            view.include_descendants_from_scope = 1

            assert view.include_descendants_from_scope == 1
        finally:
            package.delete_from_project()

    def test_include_descendants_to_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewToScope")
        try:
            view.include_descendants_to_scope = 1

            assert view.include_descendants_to_scope == 1
        finally:
            package.delete_from_project()

    def test_get_content(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewContent")
        try:
            assert isinstance(view.get_content("CSV"), str)
        finally:
            package.delete_from_project()

    def test_get_from_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewFromScopeCollection")
        try:
            scope_class = package.add_class(self._unique("FromScopeClass"))
            view.set_from_scope(package.classes)

            assert any(element.name == scope_class.name for element in view.get_from_scope())
        finally:
            package.delete_from_project()

    def test_set_from_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewSetFromScope")
        try:
            scope_class = package.add_class(self._unique("FromScopeClass"))

            view.set_from_scope(package.classes)

            assert any(element.name == scope_class.name for element in view.get_from_scope())
        finally:
            package.delete_from_project()

    def test_get_html_content(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewHtml")
        try:
            assert isinstance(view.get_html_content(), str)
        finally:
            package.delete_from_project()

    def test_get_image_collection(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewImages")
        try:
            images = view.get_image_collection(self._unique("images"), "matrix", ".png")

            assert isinstance(images, IRPCollection)
        finally:
            package.delete_from_project()

    def test_get_its_matrix_layout(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewLayout")
        try:
            assert isinstance(view.get_its_matrix_layout(), IRPMatrixLayout)
        finally:
            package.delete_from_project()

    def test_set_its_matrix_layout(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewSetLayout")
        try:
            layout = view.get_its_matrix_layout()

            view.set_its_matrix_layout(layout)

            assert view.get_its_matrix_layout() == layout
        finally:
            package.delete_from_project()

    def test_get_to_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewToScopeCollection")
        try:
            scope_class = package.add_class(self._unique("ToScopeClass"))
            view.set_to_scope(package.classes)

            assert any(element.name == scope_class.name for element in view.get_to_scope())
        finally:
            package.delete_from_project()

    def test_set_to_scope(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewSetToScope")
        try:
            scope_class = package.add_class(self._unique("ToScopeClass"))

            view.set_to_scope(package.classes)

            assert any(element.name == scope_class.name for element in view.get_to_scope())
        finally:
            package.delete_from_project()

    def test_open(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewOpen")
        try:
            view.open()

            assert view.include_descendants_from_scope in (0, 1)
        finally:
            package.delete_from_project()

    def test_get_cell_elements_is_not_exposed(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewCellElements")
        try:
            with pytest.raises(NotImplementedError):
                view.get_cell_elements(0, 0)
        finally:
            package.delete_from_project()

    def test_get_cell_string_is_not_exposed(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewCellString")
        try:
            with pytest.raises(NotImplementedError):
                view.get_cell_string(0, 0)
        finally:
            package.delete_from_project()

    def test_get_column_count_is_not_exposed(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewColumns")
        try:
            with pytest.raises(NotImplementedError):
                view.get_column_count()
        finally:
            package.delete_from_project()

    def test_get_row_count_is_not_exposed(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewRows")
        try:
            with pytest.raises(NotImplementedError):
                view.get_row_count()
        finally:
            package.delete_from_project()

    def test_update_view_on_server_is_not_exposed(self, test_project: IRPProject) -> None:
        package, view = self._matrix_view(test_project, "MatrixViewUpdate")
        try:
            with pytest.raises(NotImplementedError):
                view.update_view_on_server(1)
        finally:
            package.delete_from_project()
