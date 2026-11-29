## SWR_ELEM_00375: IRPEvent Wrapper

**ID:** SWR_ELEM_00375
**Title:** IRPEvent wraps an event and its derivation links
**Status:** Implemented
**Priority:** Medium
**Description:**
The JavaDoc `IRPEvent` interface represents an event in a Rhapsody model. pywin32 exposes the JavaDoc `getBaseEvent`/`setBaseEvent` and `getSuperEvent`/`setSuperEvent` accessor pairs as the COM properties `baseEvent` and `superEvent`, so the wrapper exposes `base_event` and `super_event` as read/write Python properties. The wrapper registers for the meta class `"Event"` and inherits the classifier, interface-item, and model-element APIs.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_event.py:IRPEvent` (canonical package; canonical module).
**Last Changed:** 2026-11-29
