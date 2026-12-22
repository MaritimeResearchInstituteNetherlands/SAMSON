.. _running_samson:

Running SAMSON
==============

Introduction
------------

SAMSON studies are executed through the SAMSON Command Line Interface
(CLI).

A typical workflow consists of:

.. code-block:: text

   Create Study Area
          │
          ▼

   Configure SAMSON
          │
          ▼

   Execute SAMSON
          │
          ▼

   Review Results

The study area and configuration files are described in
:doc:`creating_a_study_area` and
:doc:`configuration_files`.

Command Line Interface
----------------------

SAMSON is executed using ``SamsonCli``.

Display Help
~~~~~~~~~~~~

The available command line arguments can be displayed using:

.. code-block:: console

   SamsonCli --help

Typical output:

.. code-block:: text

   Available arguments:

   --config-yaml <value>
   --actions <value>
   --help

Execute a Study
~~~~~~~~~~~~~~~

A study requires:

* ``config.yaml``
* ``actions.txt``

The study can be executed using:

.. code-block:: console

   SamsonCli --config-yaml config.yaml --actions actions.txt

SAMSON will:

#. Load the configuration file.
#. Load the referenced datasets.
#. Execute the actions.
#. Write results to the configured output directory.

Example Folder Structure
~~~~~~~~~~~~~~~~~~~~~~~~

.. code-block:: text

   MyCase/
   │
   ├── config.yaml
   ├── measure_config.yaml
   ├── actions.txt
   │
   ├── Area/
   ├── Traffic/
   ├── ModelData/
   ├── Causation/
   ├── Measures/
   │
   ├── Results/
   └── Export/

Logging
---------

SAMSON reports progress and validation messages through its logging
system.

The log file location is configured in ``config.yaml``.

Example:

.. code-block:: yaml

   logger:
     fileName: samson.log
     logLevel: warning

The generated log file is written to the case directory.

Log Levels
~~~~~~~~~~

SAMSON supports the following log levels:

``debug``
   Detailed information intended primarily for software development and
   troubleshooting.

``info``
   General information regarding model setup and execution progress.

``warning``
   Potential problems that do not prevent the calculation from
   completing.

``error``
   Errors that may prevent successful execution or produce invalid
   results.

For normal production studies, ``warning`` is generally recommended.

For troubleshooting purposes, ``debug`` or ``info`` may provide
additional information.

Common Warnings
~~~~~~~~~~~~~~~

A configured file cannot be found
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Example:

.. code-block:: text

   WARNING failed to open Area/ertvs.csv

This warning indicates that a file specified in the configuration could
not be found.

Possible causes:

* The file does not exist.
* The filename is incorrect.
* The path is incorrect.

Verify that the file exists and that the path specified in
``config.yaml`` is correct.

A file is missing in the configuration
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Example:

.. code-block:: text

   WARNING Filename for ertvOperationData not found

This warning indicates that a file has not been included in the config.

If the missing file belongs to an optional model component that is not enabled,
the warning can generally be ignored. Otherwise, verify that the file is present and
correctly referenced in the configuration.

Geometry Validation
^^^^^^^^^^^^^^^^^^^

Example:

.. code-block:: text

   WARNING Object P0180 is clipping with a subLink of link L6.

   Proper handling of this case requires object shielding.
   Please move your object away from the link traffic.

This warning indicates that an object overlaps a traffic route.
Such configurations may produce unrealistic exposure calculations
because vessels effectively travel through the object geometry.
The recommended solution is to modify the area definition such that
objects and traffic elements do not overlap.

Unsupported link angles
~~~~~~~~~~~~~~~~~~~~~~~

Example:

.. code-block::

    WARNING No link-link crossing model found for angle 0.098418561 between L01 and L64
    WARNING No link-link crossing model found for angle 3.0411106 between L01 and L32

These messages occur when the encounter angles between two links are too small or too large.
The link-link crossing model is only evaluated for encounter angles between :math:`10^\circ` and :math:`170^\circ`.


Mismatch in cell discretisation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example:

.. code-block::

    ERROR Internal error: mismatch in cell discretisation of CellObject interaction with cell C28070. Polygon area = 2303.282 and total subCellArea = 4606.5641

SAMSON internally discretizes cells into subcells. The above log message is displayed if
discrepancies are observed.

Troubleshooting
---------------

SamsonCli Not Found
~~~~~~~~~~~~~~~~~~~

Example:

.. code-block:: text

   'SamsonCli' is not recognized as an internal or external command

Ensure that:

* ``SamsonCli.exe`` exists.
* The directory containing ``SamsonCli.exe`` is included in the
  ``PATH`` environment variable.

See :doc:`user_guide_getting_started`.

Configuration File Not Found
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Example:

.. code-block:: text

   Failed to open config.yaml

Verify:

* The file exists.
* The filename is correct.
* The command is executed from the expected working directory.

NaN-values in the result files
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

NaN value in result files such as ``link.csv`` may occur for two reasons:

* In ``actions.txt`` it was not configured that the values for the column should be calculated.
* There are unexpected numerical results requiring investigation.

Unexpected Results
~~~~~~~~~~~~~~~~~~

If the generated results differ from expectations:

#. Review all warnings.
#. Verify the input data.
#. Verify the causation factors.
#. Verify the enabled measures.
#. Inspect exposure frequencies before analyzing collision frequencies.

The exposure results are often the most useful starting point when
validating a study setup.

Further Reading
---------------

* :doc:`user_guide_getting_started`
* :doc:`configuration_files`
* :doc:`result_files`
* :doc:`../theory/index`
