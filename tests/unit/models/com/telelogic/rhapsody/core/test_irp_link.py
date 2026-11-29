"""Unit tests for IRPLink."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_link import IRPLink
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_relation import IRPRelation
from tests.unit.models.fakes import make_fake_element


class TestIRPLink:
    def test_is_registered(self) -> None:
        fake = make_fake_element("Link", properties={"name": "link1"})

        assert isinstance(IRPModelElement.wrap(fake), IRPLink)

    def test_end1_multiplicity_reads_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end1Multiplicity": "1..*"})

        assert IRPLink(fake).end1_multiplicity == "1..*"
        fake.getEnd1Multiplicity.assert_not_called()

    def test_end1_multiplicity_writes_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end1Multiplicity": "1"})

        IRPLink(fake).end1_multiplicity = "0..1"

        assert fake.end1Multiplicity == "0..1"
        fake.setEnd1Multiplicity.assert_not_called()

    def test_end1_name_reads_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end1Name": "left"})

        assert IRPLink(fake).end1_name == "left"
        fake.getEnd1Name.assert_not_called()

    def test_end1_name_writes_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end1Name": "left"})

        IRPLink(fake).end1_name = "renamed"

        assert fake.end1Name == "renamed"
        fake.setEnd1Name.assert_not_called()

    def test_end2_multiplicity_reads_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end2Multiplicity": "0..1"})

        assert IRPLink(fake).end2_multiplicity == "0..1"
        fake.getEnd2Multiplicity.assert_not_called()

    def test_end2_multiplicity_writes_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end2Multiplicity": "1"})

        IRPLink(fake).end2_multiplicity = "*"

        assert fake.end2Multiplicity == "*"
        fake.setEnd2Multiplicity.assert_not_called()

    def test_end2_name_reads_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end2Name": "right"})

        assert IRPLink(fake).end2_name == "right"
        fake.getEnd2Name.assert_not_called()

    def test_end2_name_writes_com_property(self) -> None:
        fake = make_fake_element("Link", properties={"end2Name": "right"})

        IRPLink(fake).end2_name = "renamed"

        assert fake.end2Name == "renamed"
        fake.setEnd2Name.assert_not_called()

    def test_from_reads_capitalized_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.From = make_fake_element("Instance", properties={"name": "source"})

        wrapped = IRPLink(fake).from_

        assert wrapped.name == "source"
        fake.getFrom.assert_not_called()

    def test_from_element_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.fromElement = make_fake_element("Class", properties={"name": "SourceClass"})

        wrapped = IRPLink(fake).from_element

        assert wrapped.name == "SourceClass"
        fake.getFromElement.assert_not_called()

    def test_from_port_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.fromPort = make_fake_element("Port", properties={"name": "sourcePort"})

        assert IRPLink(fake).from_port.name == "sourcePort"
        fake.getFromPort.assert_not_called()

    def test_from_sys_ml_port_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.fromSysMLPort = make_fake_element("SysMLPort", properties={"name": "sourceSysMLPort"})

        assert IRPLink(fake).from_sys_ml_port.name == "sourceSysMLPort"
        fake.getFromSysMLPort.assert_not_called()

    def test_instantiates_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.instantiates = make_fake_element("Association", properties={"name": "assoc"})

        wrapped = IRPLink(fake).instantiates

        assert wrapped.name == "assoc"
        fake.getInstantiates.assert_not_called()

    def test_other_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.other = make_fake_element("Link", properties={"name": "otherLink"})

        assert IRPLink(fake).other.name == "otherLink"
        fake.getOther.assert_not_called()

    def test_to_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.to = make_fake_element("Instance", properties={"name": "target"})

        assert IRPLink(fake).to.name == "target"
        fake.getTo.assert_not_called()

    def test_to_element_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.toElement = make_fake_element("Class", properties={"name": "TargetClass"})

        assert IRPLink(fake).to_element.name == "TargetClass"
        fake.getToElement.assert_not_called()

    def test_to_port_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.toPort = make_fake_element("Port", properties={"name": "targetPort"})

        assert IRPLink(fake).to_port.name == "targetPort"
        fake.getToPort.assert_not_called()

    def test_to_sys_ml_port_reads_com_property(self) -> None:
        fake = make_fake_element("Link")
        fake.toSysMLPort = make_fake_element("SysMLPort", properties={"name": "targetSysMLPort"})

        assert IRPLink(fake).to_sys_ml_port.name == "targetSysMLPort"
        fake.getToSysMLPort.assert_not_called()

    def test_set_instantiates_passes_com_object(self) -> None:
        fake = make_fake_element("Link")
        relation = IRPRelation(make_fake_element("Association"))

        IRPLink(fake).set_instantiates(relation)

        fake.setInstantiates.assert_called_once_with(relation._com)
