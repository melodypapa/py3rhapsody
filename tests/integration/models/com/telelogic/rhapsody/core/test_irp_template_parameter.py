"""Integration tests for IRPTemplateParameter with live Rhapsody COM API."""

import uuid
from typing import Tuple

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_parameter import IRPTemplateParameter


@pytest.mark.integration
class TestIRPTemplateParameterIntegration:
    """Integration tests for IRPTemplateParameter with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _create_parameter(test_project: IRPProject) -> Tuple[IRPTemplateParameter, IRPPackage]:
        package = test_project.add_package(f"TPPkg_{uuid.uuid4().hex[:8]}")
        template = package.add_class(f"TPTemplate_{uuid.uuid4().hex[:8]}")
        # addNewAggr returns an IRPModelElement-typed dispatch; the wrapper
        # casts it to IRPTemplateParameter so the COM properties resolve.
        parameter = template.add_new_aggr("TemplateParameter", f"TP_{uuid.uuid4().hex[:8]}")
        assert isinstance(parameter, IRPTemplateParameter)
        return parameter, package

    def test_parameter_kind(self, test_project: IRPProject) -> None:
        """The getter returns the kind produced by the documented setClassType operation."""
        parameter, package = self._create_parameter(test_project)
        try:
            parameter.set_class_type()
            assert parameter.parameter_kind == "class"
        finally:
            package.delete_from_project()

    def test_representative(self, test_project: IRPProject) -> None:
        """The getter returns the real model element assigned through its setter."""
        parameter, package = self._create_parameter(test_project)
        try:
            representative = package.add_class(f"TPRep_{uuid.uuid4().hex[:8]}")
            parameter.representative = representative
            retrieved = parameter.representative
            assert retrieved is not None and retrieved.name == representative.name
        finally:
            package.delete_from_project()

    def test_set_class_type(self, test_project: IRPProject) -> None:
        """setClassType() sets the parameter kind to "class" on a real template parameter."""
        parameter, package = self._create_parameter(test_project)
        try:
            parameter.set_class_type()
            assert parameter.parameter_kind == "class"
        finally:
            package.delete_from_project()
