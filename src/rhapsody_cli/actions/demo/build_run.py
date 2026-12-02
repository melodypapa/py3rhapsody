"""``rhapsody-cli demo build-run`` — PDF sections 14-19.

Generates, builds, and runs the HelloWorld model. Explicitly targets Java
because new projects can default to C++; skips cleanly when no JDK is available.
"""

import argparse
from typing import cast

from rhapsody_cli.actions.abstract_action import SessionAwareAction
from rhapsody_cli.actions.demo.support import DemoRunner, DemoSummary, cleanup_demo_project, find_java_toolchain, open_demo_project, print_summary
from rhapsody_cli.application import RhapsodyApplication
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_class import IRPClass
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_component import IRPComponent
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_configuration import IRPConfiguration
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_operation import IRPOperation
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage


def run(app: RhapsodyApplication, keep: bool = False) -> DemoSummary:
    """Run the PDF build/run example and return the summary."""
    previous_language = app.language
    runner = DemoRunner("build-run")
    runner.expect_steps(16)
    try:
        runner.step("Set application language to Java", lambda: setattr(app, "language", "Java"))
        project = open_demo_project(app, runner, "build-run")
    except Exception:
        app.language = previous_language
        raise
    try:
        if find_java_toolchain() is None:
            runner.skip("Build and run", "no JDK found (set RHAPSODY_DEMO_JDK)")
            return runner.summary()

        hello = cast(IRPPackage, runner.step("Add package HelloWorld", lambda: project.add_package("HelloWorld")))
        writer = cast(IRPClass, runner.step("Add class Writer", lambda: hello.add_class("Writer")))

        def _add_operation() -> IRPOperation:
            operation = writer.add_operation("displayText")
            operation.body = 'System.out.println("Hello World from Rational Rhapsody");'
            return operation

        runner.step("Add displayText operation with a print body", _add_operation)
        configuration = cast(IRPConfiguration, runner.step("Get active configuration", lambda: project.active_configuration))
        runner.step("addInitialInstance(Writer) (PDF: activeCfg.addInitialInstance)", lambda: configuration.add_initial_instance(writer))
        runner.step("setInitializationCode p_Writer.displayText()", lambda: setattr(configuration, "initialization_code", "p_Writer.displayText();"))
        component = cast(IRPComponent, runner.step("Get active component", lambda: project.active_component))
        runner.step("setBuildType executable (PDF: IRPComponent.setBuildType)", lambda: setattr(component, "build_type", "executable"))
        runner.step("setBuildSet debug (PDF: IRPConfiguration.setBuildSet)", lambda: setattr(configuration, "build_set", "debug"))
        runner.step("Save project and subunits before generation", lambda: project.save())
        runner.step("generate()", lambda: app.generate())
        runner.step("build()", lambda: app.build())
        runner.step("runApplication()", lambda: app.run_application())
        runner.step("terminateApplication()", lambda: app.terminate_application())
        runner.record("ran", True)
        return runner.summary()
    finally:
        try:
            cleanup_demo_project(app, project, runner, keep)
        finally:
            app.language = previous_language


class BuildRunDemoAction(SessionAwareAction):
    """Run the PDF build/run example against a throwaway project."""

    def __init__(self) -> None:
        """Name the subcommand ``build-run``."""
        super().__init__("build-run")

    def init_arguments(self, sub_parser: "argparse._SubParsersAction[argparse.ArgumentParser]") -> None:
        """Register the subcommand and its ``--keep`` flag."""
        parser = sub_parser.add_parser("build-run", help="PDF section 14: generate, build, run the application")
        parser.add_argument("--keep", action="store_true", help="Keep the throwaway project and build output")

    def execute(self, args: argparse.Namespace) -> None:
        """Check the session, connect, run the example, and print its summary."""
        self.validate_session()
        app = RhapsodyApplication.connect()
        print_summary(run(app, keep=args.keep))
