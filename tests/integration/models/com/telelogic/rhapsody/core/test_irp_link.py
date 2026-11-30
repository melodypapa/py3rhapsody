"""Integration tests for IRPLink with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance import IRPInstance
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link import IRPLink
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_relation import IRPRelation


@pytest.mark.integration
class TestIRPLinkIntegration:
    """Integration tests for IRPLink with real Rhapsody COM API.

    No documented COM member creates a link directly, so each fixture builds
    two classes, an association, and two global objects, then calls the
    documented ``package.addLink`` association form (``None`` ports).
    """

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    def _link(self, project: IRPProject, prefix: str) -> tuple[IRPPackage, IRPLink, IRPInstance, IRPInstance, IRPRelation]:
        package = project.add_package(self._unique(f"{prefix}Pkg"))
        from_class = package.add_class(self._unique(f"{prefix}FromClass"))
        to_class = package.add_class(self._unique(f"{prefix}ToClass"))
        association = from_class.add_relation_to(
            to_class,
            self._unique(f"{prefix}FromRole"),
            "Association",
            "1",
            self._unique(f"{prefix}ToRole"),
            "Association",
            "1",
            "",
        )
        from_object = package.add_global_object(self._unique(f"{prefix}FromObject"), from_class.name, package.name)
        to_object = package.add_global_object(self._unique(f"{prefix}ToObject"), to_class.name, package.name)
        from_part = IRPInstance(from_object._com)
        to_part = IRPInstance(to_object._com)

        link = package.add_link(from_part, to_part, association, None, None)

        assert isinstance(link, IRPLink)
        return package, link, from_part, to_part, association

    def test_from_(self, test_project: IRPProject) -> None:
        package, link, from_part, _to_part, _association = self._link(test_project, "LinkFrom")
        try:
            assert link.from_ == from_part
        finally:
            package.delete_from_project()

    def test_from_element(self, test_project: IRPProject) -> None:
        package, link, from_part, _to_part, _association = self._link(test_project, "LinkFromElement")
        try:
            assert link.from_element.name == from_part.name
        finally:
            package.delete_from_project()

    def test_from_port(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkFromPort")
        try:
            assert link.from_port is None
        finally:
            package.delete_from_project()

    def test_from_sys_ml_port(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkFromSysMLPort")
        try:
            assert link.from_sys_ml_port is None
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: the end1Multiplicity setter faults with COM E_FAIL "
            "on an authentic link fixture; the Java API probe reproduces. Exact catalog "
            "binding retained; issue #202."
        )
    )
    def test_end1_multiplicity(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkEnd1Multiplicity")
        try:
            link.end1_multiplicity = "0..1"

            assert link.end1_multiplicity == "0..1"
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: the end1Name setter faults with COM E_FAIL "
            "on an authentic link fixture; the Java API probe reproduces. Exact catalog "
            "binding retained; issue #202."
        )
    )
    def test_end1_name(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkEnd1Name")
        try:
            name = self._unique("End1")

            link.end1_name = name

            assert link.end1_name == name
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: the end2Multiplicity setter faults with COM E_FAIL "
            "on an authentic link fixture; the Java API probe reproduces. Exact catalog "
            "binding retained; issue #202."
        )
    )
    def test_end2_multiplicity(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkEnd2Multiplicity")
        try:
            link.end2_multiplicity = "*"

            assert link.end2_multiplicity == "*"
        finally:
            package.delete_from_project()

    @pytest.mark.skip(
        reason=(
            "2026-11-30 live blocker: the end2Name setter faults with COM E_FAIL "
            "on an authentic link fixture; the Java API probe reproduces. Exact catalog "
            "binding retained; issue #202."
        )
    )
    def test_end2_name(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkEnd2Name")
        try:
            name = self._unique("End2")

            link.end2_name = name

            assert link.end2_name == name
        finally:
            package.delete_from_project()

    def test_instantiates(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, association = self._link(test_project, "LinkInstantiates")
        try:
            assert link.instantiates == association
        finally:
            package.delete_from_project()

    def test_other(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkOther")
        try:
            assert link.other is None
        finally:
            package.delete_from_project()

    def test_to(self, test_project: IRPProject) -> None:
        package, link, _from_part, to_part, _association = self._link(test_project, "LinkTo")
        try:
            assert link.to == to_part
        finally:
            package.delete_from_project()

    def test_to_element(self, test_project: IRPProject) -> None:
        package, link, _from_part, to_part, _association = self._link(test_project, "LinkToElement")
        try:
            assert link.to_element.name == to_part.name
        finally:
            package.delete_from_project()

    def test_to_port(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkToPort")
        try:
            assert link.to_port is None
        finally:
            package.delete_from_project()

    def test_to_sys_ml_port(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, _association = self._link(test_project, "LinkToSysMLPort")
        try:
            assert link.to_sys_ml_port is None
        finally:
            package.delete_from_project()

    def test_set_instantiates(self, test_project: IRPProject) -> None:
        package, link, _from_part, _to_part, association = self._link(test_project, "LinkSetInstantiates")
        try:
            link.set_instantiates(association)

            assert link.instantiates == association
        finally:
            package.delete_from_project()
