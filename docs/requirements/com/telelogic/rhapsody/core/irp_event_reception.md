## SWR_ELEM_00377: IRPEventReception Wrapper

**ID:** SWR_ELEM_00377
**Title:** IRPEventReception wraps an event reception
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPEventReception` interface represents an event reception declared on a classifier. pywin32 exposes both JavaDoc accessors (`getEvent`/`setEvent`) as COM methods, so the wrapper keeps `get_event` and `set_event` as methods. `get_event` wraps the returned COM object (or returns None) and `set_event` passes the wrapped event's COM object to `setEvent`. The wrapper registers for the meta class `"EventReception"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_event_reception.py:IRPEventReception` (canonical package; canonical module).
**Last Changed:** 2026-11-29
