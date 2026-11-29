"""Graphics model-element wrappers (auto-generated stubs)."""

from typing import TYPE_CHECKING, cast

from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPUnit
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_collection import IRPCollection
from rhapsody_cli.models.com.telelogic.rhapsody.core.irp_model_element import IRPModelElement

if TYPE_CHECKING:
    pass


class IRPTableLayout(IRPUnit):
    """Wraps ``IRPTableLayout``."""

    # IRPTableLayout method parity checklist:
    # [x] add_column                    [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [ ] add_column_ex                  [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] get_collapse_first_column       [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [ ] get_column_context             [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_default_width        [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_allow_new [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_allow_select [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_cell_type [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_display_property [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_getter_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_imports [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_picker_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_implementation_setter_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] get_column_name                [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [ ] get_column_property            [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_type                [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_columns                   [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] get_element_types              [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [ ] get_from_element_types          [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_from_element_types_query_to_use [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_from_element_types_use_query_or_elements_list [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [x] get_relation_table             [x] impl  [x] docstring  [x] unit test  [ ] integration test
    # [ ] get_result_list                [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_to_element_types            [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_to_element_types_query_to_use  [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_to_element_types_use_query_or_elements_list [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] remove_column                 [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_collapse_first_column       [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_context             [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_default_width        [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_allow_new [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_allow_select [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_cell_type [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_display_property [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_getter_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_imports [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_picker_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_implementation_setter_code [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_name                [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_property            [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_column_type                [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_element_types              [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_from_element_types          [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_from_element_types_query_to_use [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_from_element_types_use_query_or_elements_list [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_relation_table             [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_to_element_types            [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_to_element_types_query_to_use  [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] set_to_element_types_use_query_or_elements_list [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [ ] get_column_count               [x] impl  [x] docstring  [ ] unit test  [ ] integration test
    # [inherited] irp_model_element methods (covered by rp_model_element checklist)
    # [inherited] irp_unit methods (covered by rp_unit checklist)
    # No deprecated IRPTableLayout methods.

    def add_column(self, type_: str, property: str, column_name: str) -> None:
        """Adds a new column to the table layout.

        Args:
            type_: The column type (equivalent to the Type field in the UI). Valid values are
                the constants defined in the class IRPTableLayout.Column, for example
                IRPTableLayout.Column.ANNOTATION_ATTRIBUTE.
            property: The column property (equivalent to the Property field in the UI). Valid
                values are the constants defined in the classes nested beneath
                IRPTableLayout.Column; the nested class used depends on the value of ``type_``.
            column_name: The text to use as the heading for the column.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::addColumn(java.lang.String type, java.lang.String Property, java.lang.String ColumnName)
        """
        self.call_com(lambda: self._com.addColumn(type_, property, column_name))

    def add_column_ex(self, type_: str, property: str, column_name: str, context: str) -> int:
        """Adds a new column to the table layout and returns its index.

        Differs from addColumn in that it also allows specifying a label from a context
        pattern and returns the index of the newly added column.

        Args:
            type_: The column type (one of the constants defined in IRPTableLayout.Column,
                for example IRPTableLayout.Column.GENERAL_ATTRIBUTE).
            property: The column property. Valid values are the constants defined in the classes
                nested under IRPTableLayout.Column and must match the column type.
            column_name: The text to use as the heading for the column.
            context: A label from the defined context pattern. Use an empty string if no
                context pattern label should be specified.

        Returns:
            The index of the newly created column (the index of the first column is 0).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::addColumnEx(java.lang.String type, java.lang.String Property, java.lang.String ColumnName, java.lang.String Context)
        """
        return int(self.call_com(lambda: self._com.addColumnEx(type_, property, column_name, context)))

    def get_collapse_first_column(self) -> int:
        """Checks whether the first column includes controls for collapsing and expanding rows.

        Returns:
            ``1`` if the first column includes collapse/expand controls, ``0`` otherwise.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getCollapseFirstColumn()
        """
        return int(self._get_method_or_property(self._com, "getCollapseFirstColumn", "collapseFirstColumn"))

    def get_column_context(self, index: int) -> str:
        """Returns the context pattern label specified for the column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The context pattern label that was specified for the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnContext(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnContext(index)))

    def get_column_default_width(self, index: int) -> int:
        """Returns the default width defined for the specified column.

        Args:
            index: The index of the column whose default width should be returned
                (the index of the first column is 0).

        Returns:
            The default width defined for the specified column, in pixels.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnDefaultWidth(int Index)
        """
        return int(self.call_com(lambda: self._com.getColumnDefaultWidth(index)))

    def get_column_implementation_allow_new(self, index: int) -> int:
        """Checks whether the user-defined picker for the column includes the New option.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            ``1`` if the picker includes the New option, ``0`` if it does not.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationAllowNew(int Index)
        """
        return int(self.call_com(lambda: self._com.getColumnImplementationAllowNew(index)))

    def get_column_implementation_allow_select(self, index: int) -> int:
        """Checks whether the user-defined picker for the column includes the Select option.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            ``1`` if the picker includes the Select option, ``0`` if it does not.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationAllowSelect(int Index)
        """
        return int(self.call_com(lambda: self._com.getColumnImplementationAllowSelect(index)))

    def get_column_implementation_cell_type(self, index: int) -> str:
        """Returns the type of information displayed in the column's cells.

        The returned value is one of the constants defined in
        IRPTableLayout.Column.ImplementationCellType (string, model element, or list of
        model elements).

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The type of information displayed in the column's cells (one of the constants
            defined in IRPTableLayout.Column.ImplementationCellType, for example
            IRPTableLayout.Column.ImplementationCellType.MODEL_ELEMENT).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationCellType(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationCellType(index)))

    def get_column_implementation_display_property(self, index: int) -> str:
        """Returns the element information displayed when the cell value type is model element or list.

        The returned value is one of the constants defined in
        IRPTableLayout.Column.GeneralAttribute.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The type of element information displayed when the cell value type is set to model
            element or list of model elements (one of the constants in
            IRPTableLayout.Column.GeneralAttribute, for example
            IRPTableLayout.Column.GeneralAttribute.NAME).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationDisplayProperty(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationDisplayProperty(index)))

    def get_column_implementation_getter_code(self, index: int) -> str:
        """Returns the Java code for the getter of the cells in the specified column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The Java code for the getter of the cells in the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationGetterCode(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationGetterCode(index)))

    def get_column_implementation_imports(self, index: int) -> str:
        """Returns the list of imports specified for a column with customized cell behavior.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            A comma-separated list of the imports specified for the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationImports(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationImports(index)))

    def get_column_implementation_picker_code(self, index: int) -> str:
        """Returns the Java code for the picker of the cells in the specified column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The Java code for the picker of the cells in the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationPickerCode(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationPickerCode(index)))

    def get_column_implementation_setter_code(self, index: int) -> str:
        """Returns the Java code for the setter of the cells in the specified column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The Java code for the setter of the cells in the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnImplementationSetterCode(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnImplementationSetterCode(index)))

    def get_column_name(self, index: int) -> str:
        """Returns the name of the specified column.

        Args:
            index: The index of the column whose name should be returned
                (the index of the first column is 0).

        Returns:
            The name of the specified column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnName(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnName(index)))

    def get_column_property(self, index: int) -> str:
        """Returns the property of the specified column.

        Corresponds to the Property field on the Columns tab for table layouts. The returned
        value is one of the constants defined in the classes nested under IRPTableLayout.Column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The property of the specified column (one of the constants defined in the classes
            nested under IRPTableLayout.Column, for example
            IRPTableLayout.Column.GeneralAttribute.NAME).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnProperty(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnProperty(index)))

    def get_column_type(self, index: int) -> str:
        """Returns the type of the specified table column.

        The returned value is one of the constants defined in IRPTableLayout.Column.

        Args:
            index: The index of the column (the index of the first column is 0).

        Returns:
            The type of the table column (one of the constants defined in
            IRPTableLayout.Column, for example IRPTableLayout.Column.ANNOTATION_ATTRIBUTE).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnType(int Index)
        """
        return str(self.call_com(lambda: self._com.getColumnType(index)))

    def get_columns(self) -> IRPCollection:
        """Returns a collection of the columns in this table layout.

        Returns:
            An IRPCollection of the columns in this table layout.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumns()
        """
        return IRPCollection(self.call_com(lambda: self._com.getColumns()))

    def get_element_types(self) -> IRPCollection:
        """Returns a collection of the element types displayed in the table.

        The collection consists of strings (from the list of types displayed on the
        ElementTypes tab of the Features window for table layouts).

        Returns:
            An IRPCollection of the element types that were specified to be displayed in the table.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getElementTypes()
        """
        return IRPCollection(self.call_com(lambda: self._com.getElementTypes()))

    def get_from_element_types(self) -> IRPCollection:
        """Returns the "from" element types for "relation tables".

        Returns a collection of the element types specified as the "from" element types. The
        collection consists of strings (from the From Element Types tab of the Features window).

        Returns:
            An IRPCollection of the types specified as the "from" element types for the table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getFromElementTypes()
        """
        return IRPCollection(self.call_com(lambda: self._com.getFromElementTypes()))

    def get_from_element_types_query_to_use(self) -> "IRPTableLayout":
        """Returns the query used to determine the "from" element types for "relation tables".

        Returns:
            The query (an IRPTableLayout) that was specified to determine the "from" element
            types for the table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getFromElementTypesQueryToUse()
        """
        return cast("IRPTableLayout", self.wrap(self.call_com(lambda: self._com.getFromElementTypesQueryToUse())))

    def get_from_element_types_use_query_or_elements_list(self) -> int:
        """Checks whether a query or element-types collection specifies the "from" element types.

        For "relation tables", checks whether a query or collection of element types was used
        to specify the "from" element types.

        Returns:
            One of the constants in IRPTableLayout.QueryOrElementsList: QUERY if a query was
            used, ELEMENTS_LIST if a collection of element types was used.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getFromElementTypesUseQueryOrElementsList()
        """
        return int(self.call_com(lambda: self._com.getFromElementTypesUseQueryOrElementsList()))

    def get_relation_table(self) -> int:
        """Checks whether the table was defined as a "relation table".

        Returns:
            ``1`` if the table was defined as a "relation table", ``0`` otherwise.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getRelationTable()
        """
        return int(self._get_method_or_property(self._com, "getRelationTable", "relationTable"))

    def get_result_list(self, scope: "IRPModelElement") -> IRPCollection:
        """Returns the result list for the given scope.

        Args:
            scope: The scope (an IRPModelElement) for which to compute the result list.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getResultList(com.telelogic.rhapsody.core.IRPModelElement scope)
        """
        return IRPCollection(self.call_com(lambda: self._com.getResultList(scope._com)))

    def get_to_element_types(self) -> IRPCollection:
        """Returns the "to" element types for "relation tables".

        Returns a collection of the element types specified as the "to" element types. The
        collection consists of strings (from the To Element Types tab of the Features window).

        Returns:
            An IRPCollection of the types specified as the "to" element types for the table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getToElementTypes()
        """
        return IRPCollection(self.call_com(lambda: self._com.getToElementTypes()))

    def get_to_element_types_query_to_use(self) -> "IRPTableLayout":
        """Returns the query used to determine the "to" element types for "relation tables".

        Returns:
            The query (an IRPTableLayout) that was specified to determine the "to" element
            types for the table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getToElementTypesQueryToUse()
        """
        return cast("IRPTableLayout", self.wrap(self.call_com(lambda: self._com.getToElementTypesQueryToUse())))

    def get_to_element_types_use_query_or_elements_list(self) -> int:
        """Checks whether a query or element-types collection specifies the "to" element types.

        For "relation tables", checks whether a query or collection of element types was used
        to specify the "to" element types.

        Returns:
            One of the constants in IRPTableLayout.QueryOrElementsList: QUERY if a query was
            used, ELEMENTS_LIST if a collection of element types was used.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getToElementTypesUseQueryOrElementsList()
        """
        return int(self.call_com(lambda: self._com.getToElementTypesUseQueryOrElementsList()))

    def remove_column(self, index: int) -> None:
        """Removes the specified column from the table layout.

        Args:
            index: The index representing the position of the column in the table. The index
                for the first column in the table is 0.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::removeColumn(int Index)
        """
        self.call_com(lambda: self._com.removeColumn(index))

    def set_collapse_first_column(self, collapse: int) -> None:
        """Specifies whether the first column includes collapse/expand controls.

        Args:
            collapse: Use ``1`` if the first column should include collapse/expand controls,
                ``0`` otherwise.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setCollapseFirstColumn(int collapse)
        """
        self._set_method_or_property(self._com, "setCollapseFirstColumn", "collapseFirstColumn", collapse)

    def set_column_context(self, index: int, context: str) -> None:
        """Specifies a context pattern label for the specified column.

        If a context pattern has been defined, this method specifies a label from that pattern
        for the column.

        Args:
            index: The index of the column (the index of the first column is 0).
            context: A label from the defined context pattern.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnContext(int Index, java.lang.String Context)
        """
        self.call_com(lambda: self._com.setColumnContext(index, context))

    def set_column_default_width(self, index: int, width: int) -> None:
        """Sets the default width of the specified column.

        If a user double-clicks the column border after manually changing the width, the width
        returns to this value.

        Args:
            index: The index of the column whose default width should be set
                (the index of the first column is 0).
            width: The default width to use for the column, in pixels.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnDefaultWidth(int Index, int width)
        """
        self.call_com(lambda: self._com.setColumnDefaultWidth(index, width))

    def set_column_implementation_allow_new(self, index: int, value: int) -> None:
        """Includes the New option in the picker for a column with customized cell behavior.

        For columns that use customized cell behavior, this method can include the New option
        in the list provided by the picker.

        Args:
            index: The index of the column (the index of the first column is 0).
            value: Use ``1`` if the New option should be included in the list, ``0`` if it
                should not.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationAllowNew(int Index, int value)
        """
        self.call_com(lambda: self._com.setColumnImplementationAllowNew(index, value))

    def set_column_implementation_allow_select(self, index: int, value: int) -> None:
        """Includes the Select option in the picker for a column with customized cell behavior.

        For columns that use customized cell behavior, this method can include the Select option
        in the list provided by the picker.

        Args:
            index: The index of the column (the index of the first column is 0).
            value: Use ``1`` if the Select option should be included in the list, ``0`` if it
                should not.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationAllowSelect(int Index, int value)
        """
        self.call_com(lambda: self._com.setColumnImplementationAllowSelect(index, value))

    def set_column_implementation_cell_type(self, index: int, cell_type: str) -> None:
        """Specifies the cell information type for a column with customized cell behavior.

        For columns that use customized cell behavior, this method specifies the type of
        information displayed in the column's cells (string, model element, or list of model
        elements).

        Args:
            index: The index of the column (the index of the first column is 0).
            cell_type: The type of information displayed in the column's cells. Valid values
                are the constants defined in IRPTableLayout.Column.ImplementationCellType,
                for example IRPTableLayout.Column.ImplementationCellType.MODEL_ELEMENT.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationCellType(int Index, java.lang.String cellType)
        """
        self.call_com(lambda: self._com.setColumnImplementationCellType(index, cell_type))

    def set_column_implementation_display_property(self, index: int, property_to_display: str) -> None:
        """Specifies the displayed element information for a column with customized cell behavior.

        For columns that use customized cell behavior, this method specifies the type of element
        information displayed when the cell value type is model element or list of model elements
        (for example, the name or value of the element).

        Args:
            index: The index of the column (the index of the first column is 0).
            property_to_display: The type of element information to display for the element or
                elements in the cell. Valid values are the constants defined in
                IRPTableLayout.Column.GeneralAttribute, such as
                IRPTableLayout.Column.GeneralAttribute.NAME.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationDisplayProperty(int Index, java.lang.String propertyToDisplay)
        """
        self.call_com(lambda: self._com.setColumnImplementationDisplayProperty(index, property_to_display))

    def set_column_implementation_getter_code(self, index: int, code: str) -> None:
        """Specifies the getter Java code for a column with customized cell behavior.

        Args:
            index: The index of the column (the index of the first column is 0).
            code: The Java code to use for the getter.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationGetterCode(int Index, java.lang.String code)
        """
        self.call_com(lambda: self._com.setColumnImplementationGetterCode(index, code))

    def set_column_implementation_imports(self, index: int, imports: str) -> None:
        """Specifies the imports for a column with customized cell behavior.

        For columns that use customized cell behavior, this method specifies the classes required
        by the code. Corresponds to the Imports field in the User Defined Implementation dialog.
        The list of imports should be comma-separated.

        Args:
            index: The index of the column (the index of the first column is 0).
            imports: A comma-separated list of classes to import.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationImports(int Index, java.lang.String imports)
        """
        self.call_com(lambda: self._com.setColumnImplementationImports(index, imports))

    def set_column_implementation_picker_code(self, index: int, code: str) -> None:
        """Specifies the picker Java code for a column with customized cell behavior.

        Args:
            index: The index of the column (the index of the first column is 0).
            code: The Java code to use for the picker.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationPickerCode(int Index, java.lang.String code)
        """
        self.call_com(lambda: self._com.setColumnImplementationPickerCode(index, code))

    def set_column_implementation_setter_code(self, index: int, code: str) -> None:
        """Specifies the setter Java code for a column with customized cell behavior.

        Args:
            index: The index of the column (the index of the first column is 0).
            code: The Java code to use for the setter.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnImplementationSetterCode(int Index, java.lang.String code)
        """
        self.call_com(lambda: self._com.setColumnImplementationSetterCode(index, code))

    def set_column_name(self, index: int, name: str) -> None:
        """Sets the name of the specified column.

        Args:
            index: The index of the column whose name should be set
                (the index of the first column is 0).
            name: The name to use for the column.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnName(int Index, java.lang.String name)
        """
        self.call_com(lambda: self._com.setColumnName(index, name))

    def set_column_property(self, index: int, property: str) -> None:
        """Sets the property of the specified column.

        Corresponds to the Property field on the Columns tab for table layouts. The value must
        match the column type.

        Args:
            index: The index of the column (the index of the first column is 0).
            property: The property to use for the specified column. Valid values are the
                constants defined in the classes nested under IRPTableLayout.Column, for example
                IRPTableLayout.Column.GeneralAttribute.NAME.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnProperty(int Index, java.lang.String Property)
        """
        self.call_com(lambda: self._com.setColumnProperty(index, property))

    def set_column_type(self, index: int, type_: str) -> None:
        """Sets the type of the specified table column.

        The type must be one of the constants defined in IRPTableLayout.Column.

        Args:
            index: The index of the column (the index of the first column is 0).
            type_: The type to use for the column (one of the constants defined in
                IRPTableLayout.Column, for example IRPTableLayout.Column.GENERAL_ATTRIBUTE).

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setColumnType(int Index, java.lang.String type)
        """
        self.call_com(lambda: self._com.setColumnType(index, type_))

    def set_element_types(self, elements: IRPCollection) -> None:
        """Specifies the element types displayed in the table.

        The parameter must be a collection of strings (from the list of types displayed on the
        ElementTypes tab of the Features window for table layouts).

        Args:
            elements: The element types that should be displayed in the table.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setElementTypes(com.telelogic.rhapsody.core.IRPCollection elements)
        """
        self.call_com(lambda: self._com.setElementTypes(elements._com))

    def set_from_element_types(self, elements: IRPCollection) -> None:
        """Specifies the "from" element types for "relation tables".

        For "relation tables", specifies the list of element types to use as the "from" element
        types. The parameter must be a collection of strings (from the From Element Types tab).

        Args:
            elements: Collection of element types to use as the "from" element types for the
                table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setFromElementTypes(com.telelogic.rhapsody.core.IRPCollection elements)
        """
        self.call_com(lambda: self._com.setFromElementTypes(elements._com))

    def set_from_element_types_query_to_use(self, query: "IRPTableLayout") -> None:
        """Specifies the query used to determine the "from" element types for "relation tables".

        Args:
            query: The query to use to determine the "from" element types for the table layout.
                Use ``None`` to clear a previous query.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setFromElementTypesQueryToUse(com.telelogic.rhapsody.core.IRPTableLayout query)
        """
        self.call_com(lambda: self._com.setFromElementTypesQueryToUse(query._com if query is not None else None))

    def set_from_element_types_use_query_or_elements_list(self, query_or_elements_list: int) -> None:
        """Specifies whether a query or element-types collection determines the "from" element types.

        For "relation tables", specifies whether a query or collection of element types should be
        used to determine the "from" element types.

        Args:
            query_or_elements_list: One of the constants in IRPTableLayout.QueryOrElementsList:
                QUERY if a query should be used, ELEMENTS_LIST if a collection of element types
                should be used.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setFromElementTypesUseQueryOrElementsList(int queryOrElementsList)
        """
        self.call_com(lambda: self._com.setFromElementTypesUseQueryOrElementsList(query_or_elements_list))

    def set_relation_table(self, relation: int) -> None:
        """Specifies whether the table is defined as a "relation table".

        Args:
            relation: Use ``1`` if the table should be defined as a "relation table", ``0``
                otherwise.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setRelationTable(int relation)
        """
        self._set_method_or_property(self._com, "setRelationTable", "relationTable", relation)

    def set_to_element_types(self, elements: IRPCollection) -> None:
        """Specifies the "to" element types for "relation tables".

        For "relation tables", specifies the list of element types to use as the "to" element
        types. The parameter must be a collection of strings (from the To Element Types tab).

        Args:
            elements: Collection of element types to use as the "to" element types for the
                table layout.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setToElementTypes(com.telelogic.rhapsody.core.IRPCollection elements)
        """
        self.call_com(lambda: self._com.setToElementTypes(elements._com))

    def set_to_element_types_query_to_use(self, query: "IRPTableLayout") -> None:
        """Specifies the query used to determine the "to" element types for "relation tables".

        Args:
            query: The query to use to determine the "to" element types for the table layout.
                Use ``None`` to clear a previous query.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setToElementTypesQueryToUse(com.telelogic.rhapsody.core.IRPTableLayout query)
        """
        self.call_com(lambda: self._com.setToElementTypesQueryToUse(query._com if query is not None else None))

    def set_to_element_types_use_query_or_elements_list(self, query_or_elements_list: int) -> None:
        """Specifies whether a query or element-types collection determines the "to" element types.

        For "relation tables", specifies whether a query or collection of element types should be
        used to determine the "to" element types.

        Args:
            query_or_elements_list: One of the constants in IRPTableLayout.QueryOrElementsList:
                QUERY if a query should be used, ELEMENTS_LIST if a collection of element types
                should be used.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::setToElementTypesUseQueryOrElementsList(int queryOrElementsList)
        """
        self.call_com(lambda: self._com.setToElementTypesUseQueryOrElementsList(query_or_elements_list))

    def get_column_count(self) -> int:
        """Returns the number of columns in the table layout.

        Returns:
            The number of columns in the table layout.

        Raises:
            RhapsodyRuntimeException: If the operation fails.

        Reference:
            com.telelogic.rhapsody.core.IRPTableLayout::getColumnCount()
        """
        return int(self._get_method_or_property(self._com, "getColumnCount", "columnCount"))


IRPModelElement.register_wrapper("TableLayout", IRPTableLayout)
