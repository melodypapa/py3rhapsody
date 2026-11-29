"""Values model-element wrappers (auto-generated stubs)."""

from typing import Optional

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPValueSpecification(IRPModelElement):
    """Wraps ``IRPValueSpecification``: represents the UML concept of "value specification".

    Serves as the base interface for IRPContextSpecification,
    IRPInstanceValue, and IRPLiteralSpecification.
    """

    # IRPValueSpecification method parity checklist:
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPValueSpecification methods.

    pass


class IRPInstanceValue(IRPValueSpecification):
    """Wraps ``IRPInstanceValue``: used in contexts where a single model element must be stored."""

    # IRPInstanceValue method parity checklist:
    # [x] get_value                     [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_value                     [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_value_specification methods (covered by rp_value_specification checklist)
    # No deprecated IRPInstanceValue methods.

    def get_value(self) -> Optional["IRPModelElement"]:
        """Returns the stored value.

        Returns:
            The stored model element value, or None if not set.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceValue::getValue()
        """
        return self.wrap(self.call_com(lambda: self._com.getValue()))

    def set_value(self, value: "IRPModelElement") -> None:
        """Sets the value to store.

        Args:
            value: The model element to store as the value.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceValue::setValue(com.telelogic.rhapsody.core.IRPModelElement value)
        """
        self.call_com(lambda: self._com.setValue(value._com))


IRPModelElement.register_wrapper("ValueSpecification", IRPValueSpecification)
IRPModelElement.register_wrapper("InstanceValue", IRPInstanceValue)
