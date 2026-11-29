"""ConnectAction — split from session_action.py."""

import argparse
import logging
import os
from datetime import datetime
from typing import Optional

from rhapsody_cli.actions.abstract_action import RootCommandAction
from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.config import load_config, resolve_timeout
from rhapsody_cli.exceptions import CliExecutionError, RhapsodyConnectionError
from rhapsody_cli.session import Session, SessionManager

logger = logging.getLogger(__name__)


class ConnectAction(RootCommandAction):
    """Action for `rhapsody-cli connect` — connect to Rhapsody.

    Creates a session file if connection succeeds. Informs user if already connected.
    """

    def __init__(self) -> None:
        super().__init__(command_id="connect")

    def init_arguments(self, sub_parser: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
        """Register the 'connect' subcommand and its arguments."""
        parser = sub_parser.add_parser(self.command_id, help="Connect to Rhapsody")
        parser.add_argument("--timeout", type=int, help="Session timeout in minutes (default: 5, 0=no timeout)")
        parser.add_argument("--attach-only", action="store_true", help="Only attach to existing instance (same as --as attach)")
        parser.add_argument("--as", dest="connect_as", choices=["attach", "launch"], default=None, help="Explicit connection intent; 'attach' never launches, 'launch' never attaches")
        parser.add_argument("--no-gui", action="store_true", help="Keep GUI hidden when launching new instance")

    def execute(self, args: argparse.Namespace) -> None:
        """Connect to Rhapsody and create session."""
        session_manager = SessionManager()

        # Check if already connected
        existing_session = session_manager.load()
        if existing_session and session_manager.is_valid(existing_session):
            logger.info("Already connected to Rhapsody (instance type: %s)", existing_session["instance_type"])
            return

        # Get timeout from args, config, env, or default
        timeout = self._get_timeout(args)

        # Connect to Rhapsody. Config defaults (config.json) apply where the
        # corresponding CLI flag is unset; flags win.
        connect_config = load_config(SessionManager.SESSION_DIR)
        effective_attach_only = bool(args.attach_only or connect_config.get("attach_only", False))
        connect_as = getattr(args, "connect_as", None)
        if connect_as == "attach":
            effective_attach_only = True
        launch_only = connect_as == "launch"
        effective_no_gui = bool(args.no_gui or connect_config.get("hidden_ui", False))
        try:
            show_gui = not effective_no_gui
            app = RhapsodyApplication.connect(attach_only=effective_attach_only, show_gui=show_gui, launch_only=launch_only)

            # Determine instance type
            # If attach_only succeeded, we attached; otherwise we launched
            instance_type = "attached" if effective_attach_only else "launched"

            # If not attach_only, we need to check if we actually attached or launched
            # by checking if a session already existed before connect
            if not effective_attach_only and existing_session is None:
                # First connection attempt - connect() tries attach first, then launches
                # We can't easily distinguish, but this is a reasonable heuristic
                instance_type = "launched"  # Assume launched if first connect

            # Record the connection string for diagnostics (best-effort;
            # older builds may not expose it).
            connection_string: Optional[str] = None
            try:
                resolved = app.get_application_connection_string()
                if isinstance(resolved, str) and resolved:
                    connection_string = resolved
            except Exception:
                connection_string = None

            # Create session
            now = datetime.now()
            session: Session = {
                "connected": True,
                "instance_type": instance_type,
                "connected_at": now.isoformat(),
                "last_activity": now.isoformat(),
                "timeout_minutes": timeout,
                "connection_string": connection_string,
            }
            session_manager.save(session)

            logger.info("Connected to Rhapsody (instance type: %s, timeout: %d minutes)", instance_type, timeout)

        except RhapsodyConnectionError as e:
            raise CliExecutionError(f"Failed to connect to Rhapsody: {e}") from e

    def _get_timeout(self, args: argparse.Namespace) -> int:
        """Get timeout from args, config file, env var, or default.

        Priority: CLI flag > config file > env var > default (5).
        Delegates to ``rhapsody_cli.config.resolve_timeout`` — the chain
        extracted verbatim from this method (agent-UX Task 5).

        Args:
            args: Parsed command-line arguments.

        Returns:
            Timeout in minutes (0 = no timeout).
        """
        config = load_config(SessionManager.SESSION_DIR)
        env_value = os.environ.get("RHAPSODY_CLI_TIMEOUT")
        return resolve_timeout(args.timeout, config, env_value)
