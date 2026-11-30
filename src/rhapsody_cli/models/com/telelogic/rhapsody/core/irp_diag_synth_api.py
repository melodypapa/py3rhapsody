"""IRPDiagSynthAPI wrapper (canonical Java-interface module)."""

from __future__ import annotations

from typing import TYPE_CHECKING

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement


class IRPDiagSynthAPI(IRPModelElement):
    """Wraps ``IRPDiagSynthAPI``."""

    # IRPDiagSynthAPI method parity checklist:
    # [x] add_instance                  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] add_synth_sd_to_model2           [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] create_sd2                    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] receive_message               [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] remove_synth_sd_to_model2        [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] s_d_add_condition_mark           [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] send_message                  [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [x] get_interface_name             [x] impl (inherited from rp_model_element)
    # No deprecated IRPDiagSynthAPI methods.

    @property
    def interface_name(self) -> str:
        """Returns the interface name of this synthesis API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::getInterfaceName()
        """
        return str(self.get_com_property(self._com, "interfaceName"))

    def add_instance(self, added_to_s_d: int, instance_nav_exp: str) -> int:
        """Adds an instance to a sequence diagram.

        Args:
            added_to_s_d: The sequence diagram handle to add the instance to.
            instance_nav_exp: The navigation expression for the instance.

        Returns:
            int: The handle of the added instance.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::addInstance(long addedToSD, java.lang.String instanceNavExp)
        """
        return int(self.call_com(lambda: self._com.AddInstance(added_to_s_d, instance_nav_exp)))

    def add_synth_sd_to_model2(self, p_msc_orig: IRPSequenceDiagram, synth_s_d: int, open_s_d: int) -> int:
        """Adds a synthesized sequence diagram to the model.

        Args:
            p_msc_orig: The original sequence diagram.
            synth_s_d: The handle of the synthesized sequence diagram.
            open_s_d: Whether to open the sequence diagram after adding.

        Returns:
            int: Result code indicating success or failure.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::addSynthSDToModel2(com.telelogic.rhapsody.core.IRPSequenceDiagram pMscOrig, long synthSD, int openSD)
        """
        return int(self.call_com(lambda: self._com.AddSynthSDToModel2(p_msc_orig._com, synth_s_d, open_s_d)))

    def create_sd2(self, p_msc_orig: IRPSequenceDiagram, testedmscname: str) -> int:
        """Creates a sequence diagram.

        Args:
            p_msc_orig: The original sequence diagram.
            testedmscname: The name of the tested MSC.

        Returns:
            int: The handle of the created sequence diagram.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::createSD2(com.telelogic.rhapsody.core.IRPSequenceDiagram pMscOrig, java.lang.String testedmscname)
        """
        return int(self.call_com(lambda: self._com.CreateSD2(p_msc_orig._com, testedmscname)))

    def receive_message(self, p_tested_s_d: int, p_event_sent: int) -> None:
        """Receives a sequence diagram message.

        Args:
            p_tested_s_d: The handle of the tested sequence diagram.
            p_event_sent: The handle of the sent event.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::receiveMessage(long pTestedSD, long pEventSent)
        """
        self.call_com(lambda: self._com.ReceiveMessage(p_tested_s_d, p_event_sent))

    def remove_synth_sd_to_model2(self, p_msc_orig: IRPSequenceDiagram) -> int:
        """Removes a synthesized sequence diagram from the model.

        Args:
            p_msc_orig: The original sequence diagram whose synthesized diagram
                should be removed.

        Returns:
            int: Result code indicating success or failure.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::removeSynthSDToModel2(com.telelogic.rhapsody.core.IRPSequenceDiagram pMscOrig)
        """
        return int(self.call_com(lambda: self._com.RemoveSynthSDToModel2(p_msc_orig._com)))

    def s_d_add_condition_mark(self, p_tested_s_d: int, instance: str, text: str, type_: str) -> int:
        """Sends a condition mark to an instance in a sequence diagram.

        Args:
            p_tested_s_d: The handle of the tested sequence diagram.
            instance: The instance to add the condition mark to.
            text: The text of the condition mark.
            type_: The type of the condition mark.

        Returns:
            int: The handle of the created condition mark.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::sDAddConditionMark(long pTestedSD, java.lang.String instance, java.lang.String text, java.lang.String type)
        """
        return int(self.call_com(lambda: self._com.SDAddConditionMark(p_tested_s_d, instance, text, type_)))

    def send_message(self, p_tested_s_d: int, source: str, target: str, event: str, operation: str, type_: str) -> int:
        """Sends a sequence diagram message.

        Args:
            p_tested_s_d: The handle of the tested sequence diagram.
            source: The source instance of the message.
            target: The target instance of the message.
            event: The event associated with the message.
            operation: The operation associated with the message.
            type_: The type of the message.

        Returns:
            int: The handle of the sent message.

        Raises:
            RhapsodyRuntimeException: If an error occurs in the Rhapsody API.

        Reference:
            com.telelogic.rhapsody.core.IRPDiagSynthAPI::sendMessage(
                long pTestedSD, java.lang.String source,
                java.lang.String target, java.lang.String event,
                java.lang.String operation, java.lang.String type)
        """
        return int(self.call_com(lambda: self._com.SendMessage(p_tested_s_d, source, target, event, operation, type_)))


if TYPE_CHECKING:
    from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sequence_diagram import IRPSequenceDiagram
