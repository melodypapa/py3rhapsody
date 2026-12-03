"""Integration tests for IRPSelection with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_selection import IRPSelection


@pytest.mark.integration
class TestIRPSelectionIntegration:
    """Integration tests for IRPSelection with real Rhapsody COM API."""

    def test_interface_name(self, rhapsody_app: RhapsodyApplication) -> None:
        selection = rhapsody_app.get_selection()
        assert isinstance(selection, IRPSelection)
        assert selection.interface_name == "IRPSelection"

    def test_can_flags(self, rhapsody_app: RhapsodyApplication) -> None:
        selection = rhapsody_app.get_selection()
        assert selection.can_copy() in (0, 1)
        assert selection.can_cut() in (0, 1)
        assert selection.can_delete() in (0, 1)
        assert selection.can_paste() in (0, 1)

    def test_copy_and_paste_selected(self, rhapsody_app: RhapsodyApplication, test_project: IRPProject) -> None:
        package = test_project.add_package(f"SelectionPkg_{uuid.uuid4().hex[:8]}")
        created_class = package.add_class("SelectionClass")
        elements: IRPCollection = rhapsody_app.create_new_collection()
        elements.add_item(created_class)
        rhapsody_app.select_model_elements(elements)
        try:
            selection = rhapsody_app.get_selection()
            selection.copy_selected()
            selection.paste_selected()
            assert rhapsody_app.get_selection() is not None
        finally:
            empty: IRPCollection = rhapsody_app.create_new_collection()
            rhapsody_app.select_model_elements(empty)
            package.delete_from_project()
