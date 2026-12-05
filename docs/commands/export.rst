===================
rhapsody-cli export
===================

Action for the root ``export`` command — exports a package to a YAML file.

Usage
-----

.. code-block:: text

   rhapsody-cli export --file <FILE> [OPTIONS]

Options
-------

.. list-table::
   :header-rows: 1
   :widths: 35 65

   * - Option
     - Description
   * - ``--path``
     - Path to package (defaults to root)
   * - ``--file`` **(required)**
     - Output YAML file path (use '-' for stdout)
   * - ``--force``
     - Overwrite an existing file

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

   rhapsody-cli export --file <FILE>

With a command option
~~~~~~~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli export --file <FILE> --path Sensors

JSON output
~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli export --file <FILE> --format json

CSV output
~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli export --file <FILE> --format csv

Verbose logging
~~~~~~~~~~~~~~~

.. code-block:: bash

   rhapsody-cli export --file <FILE> -v
