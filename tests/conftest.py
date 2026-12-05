"""Shared test configuration for integration and system tests.

This module owns the single Rhapsody process lifecycle. Both the integration
and system layers attach to the instance managed here; neither launches or
quits Rhapsody on its own.

Because every Rhapsody-using fixture (integration ``rhapsody_app``, system
``rhapsody_available``) depends on ``rhapsody_instance``, pytest sets it up
first and finalizes it LAST -- after all other teardown such as the
integration layer's project-by-project close. Quitting last avoids COM calls
against an already-terminated server, which previously surfaced as Windows
fatal exceptions (RPC_E_DISCONNECTED / RPC_S_SERVER_UNAVAILABLE) during
session teardown when the system layer's ``disconnect`` quit Rhapsody before
the integration layer's project closing ran.

Unit tests do not request ``rhapsody_instance``, so it is never created for
unit-only runs.
"""

import time
from typing import Generator, Optional

import pytest
from _pytest.config.argparsing import Parser
from pytest import Config, FixtureRequest

from rhapsody_cli import RhapsodyApplication


def pytest_addoption(parser: Parser) -> None:
    parser.addoption(
        "--rhapsody-hidden-ui",
        action="store_true",
        default=False,
        help="Deprecated: the UI is hidden by default; kept as a no-op for existing commands",
    )
    parser.addoption(
        "--rhapsody-visible-ui",
        action="store_true",
        default=False,
        help="Run integration/system cases with the Rhapsody UI visible (opt-in)",
    )


def ui_is_hidden(config: Config) -> bool:
    """Return whether live tests should keep Rhapsody headless.

    Hidden UI is the default because driving the visible GUI through COM can
    crash Rhapsody's BCGControlBar library with a fatal user-callback
    exception. Only an explicit ``--rhapsody-visible-ui`` opt-in restores the
    old behavior. ``--rhapsody-hidden-ui`` remains accepted as a no-op alias.
    """
    return not config.getoption("--rhapsody-visible-ui", default=False)


@pytest.fixture
def require_visible_ui(request: FixtureRequest) -> None:
    """Skip GUI-dependent live tests when Rhapsody is headless."""
    if ui_is_hidden(request.config):
        pytest.skip("requires visible Rhapsody UI (pass --rhapsody-visible-ui)")


@pytest.fixture(scope="session")
def rhapsody_instance(request: FixtureRequest) -> Generator[Optional[RhapsodyApplication], None, None]:
    """Single owner of the Rhapsody process lifecycle.

    Launches (or attaches to) one Rhapsody instance for the whole test session
    and quits it on teardown. The UI is hidden by default (``show_gui=False``
    plus an explicit ``set_hidden_ui(True)``); ``--rhapsody-visible-ui`` opts
    back into the visible GUI. Yields ``None`` when Rhapsody cannot be reached
    so dependent fixtures can skip gracefully.

    Finalized last because it is the root dependency of every Rhapsody fixture,
    so ``app.quit()`` runs only after all other teardown has finished.
    """
    hidden_ui = ui_is_hidden(request.config)
    try:
        app = RhapsodyApplication.connect(attach_only=False, show_gui=not hidden_ui)
        if hidden_ui:
            app.set_hidden_ui(True)
    except Exception:
        yield None
        return
    # Give the GUI time to initialize before any layer uses the instance.
    time.sleep(2)
    yield app
    try:
        # Save all projects before quitting: otherwise Rhapsody shows a modal
        # "Save changes to <project>?" dialog (e.g. for TestProject.rpyx) that
        # blocks the COM automation thread. saveAll is a pywin32-exposed method.
        try:
            app.save_all()
        except Exception:
            pass  # best-effort: instance may already be closed
        app.quit()
    except Exception:
        # Best-effort: the instance may have been closed externally. A COM fault
        # here would be a C-level crash (uncatchable), which is exactly why this
        # fixture must finalize LAST -- by then nothing else needs the server.
        pass
