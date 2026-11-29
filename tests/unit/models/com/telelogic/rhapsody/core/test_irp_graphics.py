"""Tests for graphics package — IRPTableLayout (Task 15)."""

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPTableLayout
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement
from tests.unit.models.fakes import make_fake_collection, make_fake_element


class TestRPTableLayoutTask15:
    def test_is_registered(self) -> None:
        fake = make_fake_element("TableLayout", properties={"name": "tl1"})
        wrapped = IRPModelElement.wrap(fake)
        assert isinstance(wrapped, IRPTableLayout)

    def test_get_collapse_first_column_returns_int(self) -> None:
        # Pattern G
        fake = make_fake_element("TableLayout")
        fake.getCollapseFirstColumn.return_value = 1
        tl = IRPTableLayout(fake)
        assert tl.get_collapse_first_column() == 1

    def test_get_column_name_parameterized(self) -> None:
        # Parameterized getter — must use call_com
        fake = make_fake_element("TableLayout")
        fake.getColumnName.return_value = "Col1"
        tl = IRPTableLayout(fake)
        assert tl.get_column_name(0) == "Col1"
        fake.getColumnName.assert_called_once_with(0)

    def test_add_column_delegates(self) -> None:
        # Pattern F — multi-arg void
        fake = make_fake_element("TableLayout")
        fake.addColumn.return_value = None
        tl = IRPTableLayout(fake)
        tl.add_column("GENERAL_ATTRIBUTE", "NAME", "Name")
        fake.addColumn.assert_called_once_with("GENERAL_ATTRIBUTE", "NAME", "Name")

    def test_get_element_types_returns_collection(self) -> None:
        # Pattern C
        fake = make_fake_element("TableLayout")
        fake.getElementTypes.return_value = make_fake_collection([])
        tl = IRPTableLayout(fake)
        result = tl.get_element_types()
        assert isinstance(result, IRPCollection)

    def test_get_relation_table_returns_int(self) -> None:
        # Pattern G
        fake = make_fake_element("TableLayout")
        fake.getRelationTable.return_value = 1
        tl = IRPTableLayout(fake)
        assert tl.get_relation_table() == 1
