"""Integration coverage for the optional Java API bridge.

These tests attach to the Rhapsody instance already owned by the integration
fixtures; they never launch a second instance. Java-side exception messages are
captured for comparison with the pywin32 COM messages.
"""

import uuid
from typing import Iterator

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from tests.java_api_bridge import JavaApiBridge
from tests.java_api_bridge import java_bridge as _java_bridge_body


@pytest.fixture(scope="module")
def java_bridge() -> Iterator[JavaApiBridge]:
    yield from _java_bridge_body()


@pytest.mark.integration
def test_java_api_attaches_to_running_instance(java_bridge: JavaApiBridge, test_project: IRPProject) -> None:
    app = java_bridge.attach()
    project = app.activeProject()
    assert project is not None
    assert str(project.getName()) == "TestProject"


@pytest.mark.integration
def test_java_api_reports_not_implemented_message(java_bridge: JavaApiBridge, test_project: IRPProject) -> None:
    app = java_bridge.attach()
    project = app.activeProject()
    assert project is not None
    package = project.addPackage(f"JavaApi_{uuid.uuid4().hex[:8]}")
    try:
        classifier = package.addClass("ChartOwner")
        chart = classifier.addStatechart()
        chart.createGraphics()
        with pytest.raises(Exception) as captured:
            chart.overrideInheritance()
        assert "Not implemented" in str(captured.value)
    finally:
        package.deleteFromProject()
