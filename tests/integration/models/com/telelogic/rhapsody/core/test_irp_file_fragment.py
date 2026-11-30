"""Integration tests for IRPFileFragment with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component import IRPComponent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file_fragment import IRPFileFragment
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPFileFragmentIntegration:
    """Integration tests for IRPFileFragment with real Rhapsody COM API."""

    @staticmethod
    def _fragment(test_project: IRPProject) -> tuple[IRPComponent, IRPFileFragment, object]:
        component: IRPComponent = test_project.add_component(f"FragComp_{uuid.uuid4().hex[:8]}")
        file = component.add_file(f"Frag_{uuid.uuid4().hex[:8]}")
        created_class = test_project.add_package(f"FragPkg_{uuid.uuid4().hex[:8]}").add_class("FragClass")
        file.add_model_element(created_class, "textFragment")
        fragments = list(file.file_fragments)
        assert fragments
        return component, IRPFileFragment(fragments[0]._com), created_class

    def test_fragment_element(self, test_project: IRPProject) -> None:
        component, fragment, created_class = self._fragment(test_project)
        try:
            assert fragment.fragment_element is not None
            assert fragment.fragment_element.name == created_class.name  # type: ignore[attr-defined, union-attr, unused-ignore]
        finally:
            component.delete_from_project()

    def test_fragment_text(self, test_project: IRPProject) -> None:
        component, fragment, _ = self._fragment(test_project)
        try:
            # 2026-11-30 live: a fresh text fragment has no generated text.
            assert fragment.fragment_text == ""
        finally:
            component.delete_from_project()

    def test_fragment_type(self, test_project: IRPProject) -> None:
        component, fragment, _ = self._fragment(test_project)
        try:
            assert fragment.fragment_type == "textFragment"
        finally:
            component.delete_from_project()
