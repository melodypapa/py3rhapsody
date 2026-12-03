"""Integration tests for IRPowPaneMgr with live Rhapsody COM API.

No live fixture exists: IRPApplication.getOWPaneMgr(clientID) is documented
"For internal use only" and faults for every probed client ID (2026-11-30),
so there are no executable integration cases. See the P0 blocker in index.md.
"""
