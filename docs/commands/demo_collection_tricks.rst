===================================
rhapsody-cli demo collection-tricks
===================================

Parent command: :doc:`demo`

Run the PDF CollectionHandler example against a throwaway project.

Usage
-----

.. code-block:: text

   rhapsody-cli demo collection-tricks [OPTIONS]

Options
-------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Option
     - Description
   * - ``--keep``
     - Keep the throwaway project files

Inherited global options
------------------------

Every command and subcommand accepts these options, either before or after the command:

* ``--format {table,json,csv}`` — select the output format (default ``table``).
* ``-v``, ``--verbose`` — enable debug logging.

Examples
--------

Default (table) output
~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo collection-tricks

With a command option
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo collection-tricks --keep

JSON output
~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo collection-tricks --format json

CSV output
~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo collection-tricks --format csv

Verbose logging
~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo collection-tricks -v
