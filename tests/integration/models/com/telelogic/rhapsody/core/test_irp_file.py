"""Integration tests for IRPFile with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component import IRPComponent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file import IRPFile
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPFileIntegration:
    """Integration tests for IRPFile with real Rhapsody COM API."""

    @staticmethod
    def _file(test_project: IRPProject) -> tuple[IRPComponent, IRPFile]:
        component = test_project.add_component(f"FileComp_{uuid.uuid4().hex[:8]}")
        file = component.add_file(f"File_{uuid.uuid4().hex[:8]}")
        assert isinstance(file, IRPFile)
        return component, file

    def test_elements(self, test_project: IRPProject) -> None:
        component, file = self._file(test_project)
        created_class = test_project.add_package(f"FileElemPkg_{uuid.uuid4().hex[:8]}").add_class("FileElemClass")
        try:
            file.add_model_element(created_class, "textFragment")
            assert created_class in list(file.elements)
        finally:
            component.delete_from_project()

    def test_file_fragments(self, test_project: IRPProject) -> None:
        component, file = self._file(test_project)
        created_class = test_project.add_package(f"FileFragPkg_{uuid.uuid4().hex[:8]}").add_class("FileFragClass")
        try:
            file.add_model_element(created_class, "textFragment")
            assert created_class.name in [item.name for item in file.file_fragments]
        finally:
            component.delete_from_project()

    def test_file_type(self, test_project: IRPProject) -> None:
        component, file = self._file(test_project)
        try:
            # 2026-11-30 live: a fresh component file reports 'logical'; every
            # attempted write (C/C++/Java/Source/...) faults with COM E_FAIL.
            assert file.file_type == "logical"
        finally:
            component.delete_from_project()

    def test_is_empty(self, test_project: IRPProject) -> None:
        component, file = self._file(test_project)
        try:
            assert file.is_empty() in (0, 1)
        finally:
            component.delete_from_project()

    def test_get_path(self, test_project: IRPProject) -> None:
        component, file = self._file(test_project)
        try:
            assert isinstance(file.get_path(0), str)
        finally:
            component.delete_from_project()
