.. _user_guide_getting_started:

Getting Started
===============

Introduction
------------

SAMSON is distributed as a collection of executable files and supporting
resources.
No installation procedure is required. Simply place the supplied files
in a suitable location on your system and verify that the SAMSON Command
Line Interface (CLI) can be executed.
This chapter describes the minimum setup required to run a SAMSON case.

Making SamsonCli Available
--------------------------

The SAMSON executable may be stored in any directory.

For example:

.. code-block:: text

   D:\Software\Samson\

To make the executable available from any command prompt, add the
directory containing ``SamsonCli.exe`` to the system ``PATH`` variable.

For the current command prompt session, this can be done using:

.. code-block:: console

   SET PATH=%PATH%;D:\Software\Samson\marin_SAMSON-v2026.0\bin\Release


Verifying the Setup
-------------------

Open a command prompt and execute:

.. code-block:: console

   SamsonCli --help

If the setup is successful, SAMSON displays the available command line
arguments.

.. figure:: ./images/cmd_help.png
   :alt: cmd_help
   :align: center

   Displaying the SAMSON command line help.

The currently supported command line arguments are:

* ``--config-yaml`` Path to a configuration file.
* ``--actions`` Path to an actions file.
* ``--help`` Display the help message.

Once the CLI is functioning correctly, continue with:

* :doc:`creating_a_study_area`
* :doc:`configuration_files`
* :doc:`running_samson`
* :doc:`result_files`
* :doc:`../tutorials/index`