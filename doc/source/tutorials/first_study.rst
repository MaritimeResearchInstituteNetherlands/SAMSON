.. _tutorial_first_study:

Your First SAMSON Study
=======================

Introduction
------------

This tutorial demonstrates the complete SAMSON workflow using a
pre-configured example study.

After completing this tutorial you will be able to:

* Execute a SAMSON study.
* Inspect the generated results.
* Understand the relationship between inputs and outputs.
* Make small modifications to a study and observe their effect.

Prerequisites
-------------

Before starting, ensure that SAMSON is available from the command line. You can verify this by checking that the command

.. code-block:: console

    SamsonCli --help

executes successfully.
See :doc:`../user_guide/user_guide_getting_started`
for more information.

Study Overview
--------------

A SAMSON case has already been prepared for this tutorial.
This example case can be found in the release folder or in the source code under ``tutorials/Sample``

After extracting the archive, the study directory structure should look
similar to:

.. code-block:: text

   first_study/

   ├── config.yaml
   ├── actions.txt
   │
   ├── Area/
   ├── Traffic/
   ├── ModelData/
   ├── Causation/
   └── Measures/

The example study contains:

* A predefined study area.
* Link and cell traffic
* Environmental conditions.
* Configured mitigation measures.

For this tutorial, the focus is on executing the study and inspecting
the results rather than on the detailed contents of the individual
files.

Running the Study
-----------------

Open a command prompt and navigate to the extracted study directory.
Execute:

.. code-block:: console

   SamsonCli --config-yaml config.yaml --actions actions.txt

SAMSON will:

#. Load the study area.
#. Load the traffic model.
#. Load the environmental conditions.
#. Compute exposures.
#. Compute events.
#. Compute collisions.
#. Export the results.

Running SAMSON generates a logfile. Open ``samson.log``. A successful execution produces log messages similar to:

.. code-block:: text

    ACTION save TrafficDataBase results csv
    INFO saving results of TrafficDataBase as csv
    INFO Writing: .../Rotterdam/Results/link.csv
    INFO Writing: .../Rotterdam/Results/linklink.csv
    INFO Writing: .../Rotterdam/Results/linkcell.csv
    INFO Writing: .../Rotterdam/Results/linkobject.csv
    INFO Writing: .../Rotterdam/Results/cellobject.csv
    ACTION save TrafficDataBase results shapefile

The exact output depends on the selected log level and study contents.

Inspecting the Results
----------------------

After completion, the results can be found in:

.. code-block:: text

   Results/

Typical result files include:

* ``link.csv``
* ``cell.csv``
* ``linklink.csv``
* ``linkcell.csv``
* ``linkobject.csv``
* ``cellobject.csv``

These files contain the computed exposure, event and collision
frequencies.
Open one of the generated files, for example:

.. code-block:: text

   Results/link.csv

A typical record contains:

* References to the interacting traffic elements.
* Corresponding frequencies

The collision frequency is generally the primary quantity of interest in
a SAMSON study.
For a detailed explanation of all result files, see: :doc:`../user_guide/result_files`.

Understanding the Workflow
--------------------------

The SAMSON workflow can be summarized as:

.. code-block:: text

   Traffic
      │
      ▼

   Exposure
      │
      ├── Causation Factors
      ▼

   Events
      │
      ├── Measures
      ▼

   Collisions

Exposure frequencies represent potentially hazardous traffic situations.

Causation factors convert exposure frequencies into event frequencies.

Measures reduce event frequencies and produce the final collision
frequencies.

For additional background information see: :doc:`../theory/index`.

Exercise: Increase Link Traffic Frequency
-----------------------------------------

One of the simplest ways to explore the behaviour of SAMSON is to modify
the traffic intensity.
Open:

.. code-block:: text

   ModelData/shiplinkdata.csv

Locate one of the traffic frequencies and increase it.
For example:

.. code-block:: text

   frequency

   100

becomes:

.. code-block:: text

   frequency

   200

Save the file and re-run the study.

Compare the newly generated results with the previous results.

Observe how increasing traffic frequency affects:

* Ship-object frequencies
* Ship-ship frequencies

Similarly, you can increase the density of shipcells in ``ModelData/shipcelldata.csv``. Again observe how the increasing traffic density affects

* Ship-object frequencies
* Ship-ship frequencies

Can you explain the difference with increasing link traffic frequencies?

Exercise: Disable Measures
--------------------------

Measures may reduce the probability that an event results in a collision.
Open:

.. code-block:: text

   measure_config.yaml

Disable one of the configured measures. For example:

.. code-block:: yaml

   engineRepair: false

Save the file and re-run the study.

Compare the newly generated results with the original results.

Observe that:

* Exposure frequencies remain unchanged.
* Event frequencies remain unchanged.
* Collision frequencies may increase, depending on whether the disabled measure was effective in the original scenario.

This demonstrates that measures act after the event calculation stage.

Further Experimentation
-----------------------

As a next step, try modifying:

* Environmental data.
* Ship speeds.
* Causation factors.
* Measure configurations.

Re-run the study after each modification and compare the resulting
collision frequencies.

This exercise provides insight into the influence of the various SAMSON
model components.

Next Steps
----------

After completing this tutorial, continue with:

#. :doc:`../user_guide/creating_a_study_area`
#. :doc:`../user_guide/configuration_files`
#. :doc:`../user_guide/result_files`

The :doc:`../user_guide/index` explains how studies are constructed, configured and
interpreted.

The :doc:`../theory/index` section explains the underlying concepts and mathematical
models used by SAMSON.