"""Integration tests for IRPSearchResult with live Rhapsody COM API.

No reliable live fixture exists: IRPSearchManager.search() returns an empty
collection for freshly created elements on this build (2026-11-30), so the
four accessor getters cannot be exercised against a real result. See the P0
blocker in index.md.
"""
