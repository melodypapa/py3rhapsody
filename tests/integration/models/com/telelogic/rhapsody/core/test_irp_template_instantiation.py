"""Integration tests for IRPTemplateInstantiation with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_template_instantiation import IRPTemplateInstantiation


@pytest.mark.integration
class TestIRPTemplateInstantiationIntegration:
    """Integration tests for IRPTemplateInstantiation with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str) -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def test_get_template_instantiation_parameters(self, test_project: IRPProject) -> None:
        """The getter returns the instantiation parameters created by instantiating a template class."""
        package = test_project.add_package(self._unique("TIPkg"))
        template = package.add_class(self._unique("TITemplate"))
        parameter_name = self._unique("TParam")
        # A Rhapsody template needs at least one template parameter; without it
        # becomeTemplateInstantiationOf faults (E_FAIL).
        template.add_new_aggr("TemplateParameter", parameter_name)
        instance = package.add_class(self._unique("TIInstance"))
        try:
            instance.become_template_instantiation_of(template)
            instantiation = instance.ti
            assert isinstance(instantiation, IRPTemplateInstantiation)

            parameters = list(instantiation.template_instantiation_parameters)
            assert all(parameter.meta_class == "TemplateInstantiationParameter" for parameter in parameters)
            # The real parameter created above must be among the returned items.
            assert parameter_name in [parameter.name for parameter in parameters]
        finally:
            package.delete_from_project()
