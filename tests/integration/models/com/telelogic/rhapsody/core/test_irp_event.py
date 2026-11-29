"""Integration tests for IRPEvent with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_event import IRPEvent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPEventIntegration:
    """Integration tests for IRPEvent with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _event(pkg: IRPPackage, name: str) -> IRPEvent:
        event = pkg.add_event(name)
        assert isinstance(event, IRPEvent)
        return event

    def test_base_event(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("EventBasePkg"))
        try:
            event = self._event(pkg, self._unique("EventBase"))
            base = self._event(pkg, self._unique("EventBaseParent"))

            event.base_event = base

            assert event.base_event is not None
            assert event.base_event.name == base.name
        finally:
            pkg.delete_from_project()

    def test_super_event(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("EventSuperPkg"))
        try:
            event = self._event(pkg, self._unique("EventSuper"))
            super_event = self._event(pkg, self._unique("EventSuperParent"))

            event.super_event = super_event

            assert event.super_event is not None
            assert event.super_event.name == super_event.name
        finally:
            pkg.delete_from_project()
