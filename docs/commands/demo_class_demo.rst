============================
rhapsody-cli demo class-demo
============================

Parent command: :doc:`demo`

Run the PDF ClassDemo example against a throwaway project.

Usage
-----

.. code-block:: text

   rhapsody-cli demo class-demo [OPTIONS]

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

   rhapsody-cli demo class-demo

With a command option
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo class-demo --keep

JSON output
~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo class-demo --format json

CSV output
~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo class-demo --format csv

Verbose logging
~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo class-demo -v
