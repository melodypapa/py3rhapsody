"""Integration tests for IRPImageMap with live Rhapsody COM API."""

import uuid
from pathlib import Path

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_image_map import IRPImageMap
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPImageMapIntegration:
    """Integration tests for IRPImageMap with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _image_map(self, project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> tuple[IRPPackage, IRPImageMap]:
        """Export a diagram with one class node and return its first image map."""
        package = project.add_package(self._unique("ImageMapPkg"))
        diagram = IRPDiagram(package.add_object_model_diagram(self._unique("ImageMapDiagram"))._com)
        created_class = package.add_class(self._unique("ImageMapClass"))
        diagram.add_new_node_for_element(created_class, 20, 20, 80, 50)
        image_maps = rhapsody_app.create_new_collection()

        created_files = diagram.get_pictures_with_image_map(str(tmp_path / "diagram-map.emf"), image_maps)
        assert len(created_files) == 1

        # Live COM fills a new out collection; the wrapper rebinds image_maps to it.
        maps = list(image_maps)
        assert maps
        image_map = maps[0]
        assert isinstance(image_map, IRPImageMap)
        return package, image_map

    def test_interface_name(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.interface_name != ""
        finally:
            package.delete_from_project()

    def test_is_guid(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.is_guid in (0, 1)
        finally:
            package.delete_from_project()

    def test_name(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.name != ""
        finally:
            package.delete_from_project()

    def test_picture_file_name(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.picture_file_name != ""
        finally:
            package.delete_from_project()

    def test_points(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.points != ""
        finally:
            package.delete_from_project()

    def test_shape(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.shape != ""
        finally:
            package.delete_from_project()

    def test_target(self, test_project: IRPProject, rhapsody_app: RhapsodyApplication, tmp_path: Path) -> None:
        package, image_map = self._image_map(test_project, rhapsody_app, tmp_path)
        try:
            assert image_map.target != ""
        finally:
            package.delete_from_project()
