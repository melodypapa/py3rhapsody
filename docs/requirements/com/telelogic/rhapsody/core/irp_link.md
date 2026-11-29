## SWR_ELEM_00370: IRPLink Wrapper

**ID:** SWR_ELEM_00370
**Title:** IRPLink wraps a Rhapsody link between two instances
**Status:** Implemented
**Priority:** Low
**Description:**
The JavaDoc `IRPLink` interface describes a link between two parts: its two end names and multiplicities, the source and target instances and model elements, the ports used on each side, the association the link instantiates, and the opposite link in a bidirectional pair. pywin32 exposes every accessor as a COM property (including the capital-prefixed `From`) and the only setter for `instantiates` as the `setInstantiates` method; the wrapper follows those exact shapes. Because `from` is a Python keyword, its property is named `from_`. The wrapper registers for the meta class `"Link"`.
**Implementation:** `src/rhapsody_cli/models/com/telelogic/rhapsody/core/irp_link.py:IRPLink` (canonical package; canonical module).
**Last Changed:** 2026-11-29
