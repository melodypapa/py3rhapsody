"""Unit tests for IRPConditionMark."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPConditionMark
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_interactions import IRPMessage
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_element


class TestIRPConditionMark:
    def test_is_registered(self) -> None:
        fake = make_fake_element("ConditionMark", properties={"name": "cm1"})

        wrapped = IRPModelElement.wrap(fake)

        assert isinstance(wrapped, IRPConditionMark)

    def test_is_message(self) -> None:
        fake = make_fake_element("ConditionMark", properties={"name": "cm1"})

        condition_mark = IRPConditionMark(fake)

        assert isinstance(condition_mark, IRPMessage)
