================================
rhapsody-cli demo model-elements
================================

Parent command: :doc:`demo`

Run the PDF sections 3-6 example against a throwaway project.

Usage
-----

.. code-block:: text

   rhapsody-cli demo model-elements [OPTIONS]

Options
-------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Option
     - Description
   * - ``--keep``
     - Keep the throwaway project under %TEMP%\rhapsody-cli-demo\model-elements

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

   rhapsody-cli demo model-elements

With a command option
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo model-elements --keep

JSON output
~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo model-elements --format json

CSV output
~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo model-elements --format csv

Verbose logging
~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli demo model-elements -v
