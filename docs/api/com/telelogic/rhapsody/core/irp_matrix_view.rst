.. _rhapsody-java-interface-IRPMatrixView:

IRPMatrixView
=============

The ``IRPMatrixView`` interface describes a Rhapsody matrix view: its matrix
layout, "from" and "to" scopes, include-descendants settings, exported
content, and rendered images.

- **Java interface:** IRPMatrixView
- **Java package:** ``com.telelogic.rhapsody.core``
- **JavaDoc description:** The ``IRPMatrixView`` interface exposes the matrix layout, from/to scopes, content formats, image export, and include-descendants settings of a matrix view.
- **Python wrapper:** ``IRPMatrixView``
- **Python import:** ``from rhapsody_cli.models.com.telelogic.rhapsody.core import IRPMatrixView``
- **Canonical module:** ``rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view``

API reference
-------------

``IRPMatrixView`` extends ``IRPUnit`` and owns the nineteen accessors declared
by the Java interface. Inherited ``IRPUnit`` and ``IRPModelElement`` members are
documented on their own pages.

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.include_descendants_from_scope

.. autoproperty:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.include_descendants_to_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_cell_elements

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_cell_string

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_column_count

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_content

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_from_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_html_content

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_image_collection

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_its_matrix_layout

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_row_count

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.get_to_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.set_from_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.set_its_matrix_layout

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.set_to_scope

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.update_view_on_server

.. autofunction:: rhapsody_cli.models.com.telelogic.rhapsody.core.irp_matrix_view.IRPMatrixView.open
