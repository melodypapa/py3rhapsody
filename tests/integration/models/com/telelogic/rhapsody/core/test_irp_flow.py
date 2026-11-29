"""Integration tests for IRPFlow with live Rhapsody COM API."""

import uuid

import pytest

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_flow import IRPFlow
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_instance import IRPInstance
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_package import IRPPackage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_port import IRPPort
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_project import IRPProject
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_sysml_port import IRPSysMLPort


@pytest.mark.integration
class TestIRPFlowIntegration:
    """Integration tests for IRPFlow with real Rhapsody COM API."""

    @staticmethod
    def _unique(prefix: str = "Test") -> str:
        return f"{prefix}_{uuid.uuid4().hex[:8]}"

    @staticmethod
    def _flow(pkg: IRPPackage) -> IRPFlow:
        flow = pkg.add_flows(f"Flow_{uuid.uuid4().hex[:8]}")
        assert isinstance(flow, IRPFlow)
        return flow

    def test_conveyed(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("ConveyedPkg"))
        try:
            flow = self._flow(pkg)
            element = pkg.add_class(self._unique("ConveyedClass"))
            flow.add_conveyed(element)
            assert any(conveyed.name == element.name for conveyed in list(flow.conveyed))
        finally:
            pkg.delete_from_project()

    def test_direction(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("DirectionPkg"))
        try:
            flow = self._flow(pkg)
            flow.direction = "toEnd2"
            assert flow.direction == "toEnd2"
        finally:
            pkg.delete_from_project()

    def test_end1(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End1Pkg"))
        try:
            flow = self._flow(pkg)
            end = pkg.add_class(self._unique("End1Class"))
            flow.end1 = end
            result = flow.end1
            assert result is not None
            assert result.binary_id == end.binary_id
        finally:
            pkg.delete_from_project()

    def test_end1_port(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End1PortPkg"))
        try:
            flow = self._flow(pkg)
            owner = pkg.add_class(self._unique("End1PortCls"))
            instance = pkg.add_global_object(self._unique("End1Instance"), owner.name, pkg.name)
            port = owner.add_new_aggr("Port", self._unique("End1Port"))
            assert isinstance(instance, IRPInstance)
            assert isinstance(port, IRPPort)
            flow.set_end1_via_port(instance, port)
            assert flow.end1_port.name == port.name
        finally:
            pkg.delete_from_project()

    def test_end1_sys_ml_port(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End1SysMLPkg"))
        try:
            flow = self._flow(pkg)
            owner = pkg.add_class(self._unique("End1SysMLCls"))
            instance = pkg.add_global_object(self._unique("End1SysMLInstance"), owner.name, pkg.name)
            port = owner.add_new_aggr("SysMLPort", self._unique("End1SysMLPort"))
            assert isinstance(instance, IRPInstance)
            assert isinstance(port, IRPSysMLPort)
            flow.set_end1_via_sys_ml_port(instance, port)
            assert flow.end1_sys_ml_port.name == port.name
        finally:
            pkg.delete_from_project()

    def test_end2(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End2Pkg"))
        try:
            flow = self._flow(pkg)
            end = pkg.add_class(self._unique("End2Class"))
            flow.end2 = end
            result = flow.end2
            assert result is not None
            assert result.binary_id == end.binary_id
        finally:
            pkg.delete_from_project()

    def test_end2_port(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End2PortPkg"))
        try:
            flow = self._flow(pkg)
            owner = pkg.add_class(self._unique("End2PortCls"))
            instance = pkg.add_global_object(self._unique("End2Instance"), owner.name, pkg.name)
            port = owner.add_new_aggr("Port", self._unique("End2Port"))
            assert isinstance(instance, IRPInstance)
            assert isinstance(port, IRPPort)
            flow.set_end2_via_port(instance, port)
            assert flow.end2_port.name == port.name
        finally:
            pkg.delete_from_project()

    def test_end2_sys_ml_port(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("End2SysMLPkg"))
        try:
            flow = self._flow(pkg)
            owner = pkg.add_class(self._unique("End2SysMLCls"))
            instance = pkg.add_global_object(self._unique("End2SysMLInstance"), owner.name, pkg.name)
            port = owner.add_new_aggr("SysMLPort", self._unique("End2SysMLPort"))
            assert isinstance(instance, IRPInstance)
            assert isinstance(port, IRPSysMLPort)
            flow.set_end2_via_sys_ml_port(instance, port)
            assert flow.end2_sys_ml_port.name == port.name
        finally:
            pkg.delete_from_project()

    def test_remove_conveyed(self, test_project: IRPProject) -> None:
        pkg = test_project.add_package(self._unique("RemoveConveyedPkg"))
        try:
            flow = self._flow(pkg)
            element = pkg.add_class(self._unique("RemoveConveyedClass"))
            flow.add_conveyed(element)
            flow.remove_conveyed(element)
            assert all(conveyed.name != element.name for conveyed in list(flow.conveyed))
        finally:
            pkg.delete_from_project()
