"""Tests for rhapsody_cli.models.com.telelogic.rhapsody.core.irp_deployment_diagram.IRPDeploymentDiagram."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_deployment_diagram import IRPDeploymentDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_diagram import IRPDiagram
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


def test_deployment_diagram_is_a_diagram() -> None:
    fake = make_fake_element("DeploymentDiagram", properties={"name": "DeploymentDiagram1"})
    diagram = IRPDeploymentDiagram(fake)

    assert isinstance(diagram, IRPDiagram)
    assert diagram.name == "DeploymentDiagram1"


def test_deployment_diagram_is_registered_for_meta_class_deployment_diagram() -> None:
    fake = make_fake_element("DeploymentDiagram", properties={"name": "DeploymentDiagram1"})

    wrapped = IRPModelElement.wrap(fake)

    assert isinstance(wrapped, IRPDeploymentDiagram)
