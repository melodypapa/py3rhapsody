"""Values model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, Optional, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_literal_specification import IRPLiteralSpecification


class IRPInstanceSlot(IRPModelElement):
    """Wraps ``IRPInstanceSlot``."""

    # IRPInstanceSlot method parity checklist:
    # [x] add_element_value              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] add_string_value               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_slot_property              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_values                    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] set_slot_property              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # No deprecated IRPInstanceSlot methods.

    def add_element_value(self, val: "IRPModelElement") -> "IRPInstanceValue":
        """Adds an element value to this instance slot.

        Args:
            val: The model element value to add.

        Returns:
            The ``IRPInstanceValue`` that was created for the element value.

        Raises:
            RhapsodyRuntimeException: If the value cannot be added.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceSlot::addElementValue(com.telelogic.rhapsody.core.IRPModelElement val)
        """
        return cast("IRPInstanceValue", self.wrap(self.call_com(lambda: self._com.addElementValue(val._com))))

    def add_string_value(self, val: str) -> "IRPLiteralSpecification":
        """Adds a string value to this instance slot.

        Args:
            val: The string value to add.

        Returns:
            The ``IRPLiteralSpecification`` that was created for the string value.

        Raises:
            RhapsodyRuntimeException: If the value cannot be added.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceSlot::addStringValue(java.lang.String val)
        """
        return cast("IRPLiteralSpecification", self.wrap(self.call_com(lambda: self._com.addStringValue(val))))

    def get_slot_property(self) -> Optional["IRPModelElement"]:
        """Returns the slot property of this instance slot.

        Returns:
            The slot property of this instance slot, or None if not set.

        Raises:
            RhapsodyRuntimeException: If the property cannot be retrieved.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceSlot::getSlotProperty()
        """
        return self.wrap(self.call_com(lambda: self._com.getSlotProperty()))

    def get_values(self) -> "IRPCollection":
        """Returns the values of this instance slot.

        Returns:
            A ``IRPCollection`` of the values of this instance slot.

        Raises:
            RhapsodyRuntimeException: If the values cannot be retrieved.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceSlot::getValues()
        """
        return IRPCollection(self.call_com(lambda: self._com.getValues()))

    def set_slot_property(self, slot_property: "IRPModelElement") -> None:
        """Sets the slot property of this instance slot.

        Args:
            slot_property: The slot property to set.

        Raises:
            RhapsodyRuntimeException: If the property cannot be set.

        Reference:
            com.telelogic.rhapsody.core.IRPInstanceSlot::setSlotProperty(com.telelogic.rhapsody.core.IRPModelElement slotProperty)
        """
        self.call_com(lambda: self._com.setSlotProperty(slot_property._com))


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


IRPModelElement.register_wrapper("InstanceSlot", IRPInstanceSlot)
IRPModelElement.register_wrapper("ValueSpecification", IRPValueSpecification)
IRPModelElement.register_wrapper("InstanceValue", IRPInstanceValue)
