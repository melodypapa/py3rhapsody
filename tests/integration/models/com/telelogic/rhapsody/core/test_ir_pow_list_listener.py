"""Integration tests for IRPowListListener with live Rhapsody COM API.

No live fixture exists: the only accessor is IRPowPaneMgr.getOWListListener(),
and IRPApplication.getOWPaneMgr() faults for every probed client ID (2026-11-30).
See the P0 blocker in index.md.
"""
