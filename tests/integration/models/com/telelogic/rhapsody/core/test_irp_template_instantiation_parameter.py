"""Integration tests for IRPTemplateInstantiationParameter with live Rhapsody COM API."""

import uuid
from typing import Tuple

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_instantiation_parameter import IRPTemplateInstantiationParameter


@pytest.mark.integration
class TestIRPTemplateInstantiationParameterIntegration:
    """Integration tests for IRPTemplateInstantiationParameter with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _create_parameter(test_project: IRPProject) -> Tuple[IRPTemplateInstantiationParameter, IRPPackage]:
        package = test_project.add_package(f"TIPPkg_{uuid.uuid4().hex[:8]}")
        template = package.add_class(f"TIPTemplate_{uuid.uuid4().hex[:8]}")
        # A template needs at least one parameter before it can be instantiated.
        template.add_new_aggr("TemplateParameter", f"T_{uuid.uuid4().hex[:8]}")
        instance = package.add_class(f"TIInstance_{uuid.uuid4().hex[:8]}")
        instance.become_template_instantiation_of(template)
        parameters = list(instance.ti.template_instantiation_parameters)
        assert len(parameters) == 1
        parameter = parameters[0]
        assert isinstance(parameter, IRPTemplateInstantiationParameter)
        return parameter, package

    def test_arg_value(self, test_project: IRPProject) -> None:
        """The getter returns the real classifier name assigned through its setter."""
        parameter, package = self._create_parameter(test_project)
        try:
            classifier = package.add_class(f"ArgCls_{uuid.uuid4().hex[:8]}")
            parameter.arg_value = classifier.name
            assert parameter.arg_value == classifier.name
        finally:
            package.delete_from_project()

    def test_type(self, test_project: IRPProject) -> None:
        """The getter returns the real classifier assigned through its setter."""
        parameter, package = self._create_parameter(test_project)
        try:
            classifier = package.add_class(f"TypeCls_{uuid.uuid4().hex[:8]}")
            parameter.type = classifier
            retrieved = parameter.type
            assert retrieved is not None and retrieved.name == classifier.name
        finally:
            package.delete_from_project()
