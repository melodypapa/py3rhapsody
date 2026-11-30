"""Unit tests for IRPFileFragment."""

from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_file_fragment import IRPFileFragment
from tests.unit.models.fakes import make_fake_element


class TestIRPFileFragment:
    def test_fragment_element_binding(self) -> None:
        fake = make_fake_element("FileFragment", properties={"fragmentElement": make_fake_element("X")})
        assert IRPFileFragment(fake).fragment_element is not None

    def test_fragment_text_binding(self) -> None:
        fake = make_fake_element("FileFragment", properties={"fragmentText": "text"})
        assert IRPFileFragment(fake).fragment_text == "text"

    def test_fragment_text_setter_binding(self) -> None:
        fake = make_fake_element("FileFragment", properties={})
        IRPFileFragment(fake).fragment_text = "new"
        assert fake.fragmentText == "new"

    def test_fragment_type_binding(self) -> None:
        fake = make_fake_element("FileFragment", properties={"fragmentType": "specFragment"})
        assert IRPFileFragment(fake).fragment_type == "specFragment"

    def test_move_fragment_in_owner_binding(self) -> None:
        fake = make_fake_element("FileFragment")
        IRPFileFragment(fake).move_fragment_in_owner(1)
        fake.moveFragmentInOwner.assert_called_once_with(1)
