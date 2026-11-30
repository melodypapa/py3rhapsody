"""Integration tests for IRPDiagSynthAPI with live Rhapsody COM API.

No live fixture exists: IRPApplication.getDiagSynthAPI(clientName) is documented
"for internal use" and faults for every client name probed (2026-11-30), so
there are no executable integration cases. See the P0 blocker in index.md.
"""
