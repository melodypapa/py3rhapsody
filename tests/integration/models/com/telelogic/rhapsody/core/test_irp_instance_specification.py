"""Integration coverage for IRPInstanceSpecification.

The two NotImplementedError stubs are asserted without COM dispatch. All live
behavior is blocked: no documented pywin32 API can create an
IRPInstanceSpecification (see the P0 blocker ledger for the 2026-11-29 probes).
"""

from unittest.mock import MagicMock

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance_specification import IRPInstanceSpecification


def test_add_instance_slot_stub() -> None:
    spec = IRPInstanceSpecification(MagicMock())
    with pytest.raises(NotImplementedError):
        spec.add_instance_slot("slot", MagicMock())


def test_is_root_instance_specification_stub() -> None:
    spec = IRPInstanceSpecification(MagicMock())
    with pytest.raises(NotImplementedError):
        spec.is_root_instance_specification()


@pytest.mark.skip(
    reason="Approved live blocker 2026-11-29: addInstanceSpecification is itself a pywin32 stub; changeTo('InstanceSpecification') faults 0x8004001A; no real IRPInstanceSpecification can be created."
)
def test_classifier_populated_live_blocked() -> None:
    """Populated classifier retrieval needs a real instance specification."""


@pytest.mark.skip(
    reason="Approved live blocker 2026-11-29: addInstanceSpecification is itself a pywin32 stub; changeTo('InstanceSpecification') faults 0x8004001A; no real IRPInstanceSpecification can be created."
)
def test_instance_slots_populated_live_blocked() -> None:
    """Populated instanceSlots retrieval needs a real instance specification."""


@pytest.mark.skip(reason="Approved live blocker 2026-11-29: populateSlots needs a real instance specification; no documented pywin32 API creates one.")
def test_populate_slots_live_blocked() -> None:
    """populateSlots live call needs a real instance specification."""
