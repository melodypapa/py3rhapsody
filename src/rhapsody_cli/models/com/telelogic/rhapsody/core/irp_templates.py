"""Templates model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, Optional, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPVariable
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_classifier import IRPClassifier


class IRPTemplateInstantiationParameter(IRPModelElement):
    """Wraps ``IRPTemplateInstantiationParameter``."""

    # IRPTemplateInstantiationParameter method parity checklist:
    # [x] get_arg_value                  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_type                      [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_arg_value                  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_type                      [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPTemplateInstantiationParameter methods.

    def get_arg_value(self) -> str:
        """Returns the argument value of this template instantiation parameter.

        Returns:
            The argument value as a string.

        Raises:
            RhapsodyRuntimeException: If the property cannot be retrieved.

        Reference:
            com.telelogic.rhapsody.core.IRPTemplateInstantiationParameter::getArgValue()
        """
        return str(self._get_method_or_property(self._com, "getArgValue", "argValue"))

    def get_type(self) -> "IRPClassifier":
        """Returns the type of this template instantiation parameter.

        Returns:
            The type of this template instantiation parameter.

        Raises:
            RhapsodyRuntimeException: If the property cannot be retrieved.

        Reference:
            com.telelogic.rhapsody.core.IRPTemplateInstantiationParameter::getType()
        """
        return cast("IRPClassifier", self.wrap(self._get_method_or_property(self._com, "getType", "type")))

    def set_arg_value(self, arg_value: str) -> None:
        """Sets the argument value of this template instantiation parameter.

        Args:
            arg_value: The argument value to set.

        Raises:
            RhapsodyRuntimeException: If the property cannot be set.

        Reference:
            com.telelogic.rhapsody.core.IRPTemplateInstantiationParameter::setArgValue(java.lang.String argValue)
        """
        self._set_method_or_property(self._com, "setArgValue", "argValue", arg_value)

    def set_type(self, type_: "IRPClassifier") -> None:
        """Sets the type of this template instantiation parameter.

        Args:
            type_: The type to set.

        Raises:
            RhapsodyRuntimeException: If the property cannot be set.

        Reference:
            com.telelogic.rhapsody.core.IRPTemplateInstantiationParameter::setType(com.telelogic.rhapsody.core.IRPClassifier type)
        """
        self._set_method_or_property(self._com, "setType", "type", type_._com)


IRPModelElement.register_wrapper("TemplateInstantiationParameter", IRPTemplateInstantiationParameter)
