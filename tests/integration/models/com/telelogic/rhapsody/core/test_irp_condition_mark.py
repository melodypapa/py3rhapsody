"""Integration tests for IRPConditionMark.

``IRPConditionMark`` declares no members of its own: its surface is inherited
from ``IRPMessage`` and ``IRPModelElement``, which are covered by their own
mirrored files. The single case below therefore verifies the one behavior the
class does own — the meta-class registration that turns a live condition mark
into an ``IRPConditionMark`` instance.
"""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collaboration import IRPCollaboration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_condition_mark import IRPConditionMark
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject


@pytest.mark.integration
class TestIRPConditionMarkIntegration:
    def test_condition_mark_resolves_to_wrapper(self, test_project: IRPProject) -> None:
        """A condition mark created on a live sequence diagram wraps correctly."""
        package = test_project.add_package(f"ConditionMarkPkg_{uuid.uuid4().hex}")
        try:
            diagram = package.add_sequence_diagram(f"ConditionMarkDiagram_{uuid.uuid4().hex}")
            collaboration = IRPCollaboration(diagram.get_logical_collaboration()._com)
            lifeline_class = package.add_class(f"ConditionMarkClass_{uuid.uuid4().hex}")
            lifeline = collaboration.add_classifier_role(f"ConditionMarkLifeline_{uuid.uuid4().hex}", lifeline_class)
            condition_mark = collaboration.add_condition_mark(lifeline)

            assert isinstance(condition_mark, IRPConditionMark)
        finally:
            package.delete_from_project()
