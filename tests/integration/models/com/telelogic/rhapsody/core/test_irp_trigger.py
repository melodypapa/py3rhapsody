"""Integration tests for IRPTrigger with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_trigger import IRPTrigger


@pytest.mark.integration
class TestIRPTriggerIntegration:
    """Integration tests for IRPTrigger with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _trigger(self, project: IRPProject) -> tuple[IRPPackage, IRPTrigger]:
        package = project.add_package(self._unique("TriggerPkg"))
        classifier = package.add_class(self._unique("TriggerClass"))
        statechart = classifier.add_statechart()
        assert statechart is not None
        statechart.create_graphics()
        root_state = statechart.root_state
        assert root_state is not None
        source_state = root_state.add_state(self._unique("TriggerSource"))
        target_state = root_state.add_state(self._unique("TriggerTarget"))
        transition = source_state.add_transition(target_state)
        trigger = transition.set_its_trigger("evt")
        assert isinstance(trigger, IRPTrigger)
        return package, trigger

    def test_body(self, test_project: IRPProject) -> None:
        package, trigger = self._trigger(test_project)
        try:
            trigger.body = "evt2"

            assert trigger.body == "evt2"
        finally:
            package.delete_from_project()

    def test_get_its_operation(self, test_project: IRPProject) -> None:
        package, trigger = self._trigger(test_project)
        try:
            # Live contract (2026-11-30): a string trigger is an operation
            # trigger whose "operation" resolves to the trigger event.
            operation = trigger.get_its_operation()

            assert operation is not None
            assert operation.name == "evt"
        finally:
            package.delete_from_project()

    def test_is_operation(self, test_project: IRPProject) -> None:
        package, trigger = self._trigger(test_project)
        try:
            # Live contract (2026-11-30): a string trigger is an operation
            # trigger.
            assert trigger.is_operation() == 1
        finally:
            package.delete_from_project()

    def test_is_timeout(self, test_project: IRPProject) -> None:
        package, trigger = self._trigger(test_project)
        try:
            assert trigger.is_timeout() == 0
        finally:
            package.delete_from_project()
