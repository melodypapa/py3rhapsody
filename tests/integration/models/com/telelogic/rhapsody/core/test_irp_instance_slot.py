"""Integration coverage for IRPInstanceSlot.

All live cases are blocked: no documented pywin32 API creates an instance slot
(`IRPInstanceSpecification.addInstanceSlot` is itself a stub). See the P0
blocker ledger for the 2026-11-29 probes and user approval.
"""

import pytest


@pytest.mark.skip(reason="Approved live blocker 2026-11-29: no pywin32 API creates an instance slot; addInstanceSpecification and addInstanceSlot are both stubs.")
def test_slot_property_populated_live_blocked() -> None:
    """Populated slotProperty retrieval needs a real instance slot."""


@pytest.mark.skip(reason="Approved live blocker 2026-11-29: no pywin32 API creates an instance slot; addInstanceSpecification and addInstanceSlot are both stubs.")
def test_values_populated_live_blocked() -> None:
    """Populated values retrieval needs a real instance slot."""


@pytest.mark.skip(reason="Approved live blocker 2026-11-29: addElementValue needs a real instance slot; no documented pywin32 API creates one.")
def test_add_element_value_live_blocked() -> None:
    """addElementValue live call needs a real instance slot."""


@pytest.mark.skip(reason="Approved live blocker 2026-11-29: addStringValue needs a real instance slot; no documented pywin32 API creates one.")
def test_add_string_value_live_blocked() -> None:
    """addStringValue live call needs a real instance slot."""
