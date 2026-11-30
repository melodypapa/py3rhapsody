"""Integration tests for IRPExternalIDERegistry with live Rhapsody COM API.

No live fixture exists: IRPApplication.getExternalIDERegistry(clientID) returns
a wrapper with a null COM object for every probed client ID (2026-11-30), so
there are no executable integration cases. See the P0 blocker in index.md.
"""
