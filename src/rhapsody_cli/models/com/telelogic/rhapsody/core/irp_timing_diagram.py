"""Wrapper for the Java interface ``com.telelogic.rhapsody.core.IRPTimingDiagram``."""

from __future__ import annotations

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram


class IRPTimingDiagram(IRPSequenceDiagram):
    """Wraps ``IRPTimingDiagram``: represents timing diagrams in a Rhapsody model."""

    # IRPTimingDiagram method parity checklist:
    # [x] is_elaborated                  [x] impl  [x] docstring  [x] unit test  [x] integration test
    # [inherited] irp_diagram methods (covered by irp_diagram checklist)
    # [inherited] irp_model_element methods (covered by irp_model_element checklist)
    # [inherited] irp_sequence_diagram methods (covered by irp_sequence_diagram checklist)
    # [inherited] irp_unit methods (covered by irp_unit checklist)
    # No deprecated IRPTimingDiagram methods.

    @property
    def is_elaborated(self) -> int:
        """Checks whether the timing diagram is an elaborated timing diagram.

        Returns:
            Indication of whether the diagram is an elaborated timing diagram.
            1 means that the diagram is an elaborated timing diagram, 0 means
            that the diagram is a compact timing diagram.

        Reference:
            com.telelogic.rhapsody.core.IRPTimingDiagram::getIsElaborated()
        """
        return int(self.get_com_property(self._com, "isElaborated"))

    @is_elaborated.setter
    def is_elaborated(self, is_elaborated: int) -> None:
        """Specifies whether the diagram should be an elaborated or compact timing diagram.

        Args:
            is_elaborated: Use 1 to indicate that the diagram should be an
                elaborated timing diagram, 0 to indicate that the diagram should
                be a compact timing diagram. Note that the type of the timing
                diagram should not be changed after you have already added
                elements to the diagram.

        Reference:
            com.telelogic.rhapsody.core.IRPTimingDiagram::setIsElaborated(int isElaborated)
        """
        self.set_com_property(self._com, "isElaborated", is_elaborated)


IRPModelElement.register_wrapper("TimingDiagram", IRPTimingDiagram)
