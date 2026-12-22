.. _configuration_files:

Configuration Files
===================

Introduction
------------

A SAMSON study is controlled through a collection of configuration
files.
These files define:

* Which datasets belong to the study.
* Which calculations are performed.
* Which mitigation measures are enabled.
* Where results are written.
* How execution is logged.

The study data itself is stored in CSV files as described in
:ref:`user_guide_creating_area`. The configuration files tell SAMSON how
those datasets should be used.

Configuration Overview
----------------------

A typical study uses three configuration files:

.. code-block:: text

   config.yaml
   │
   └── measure_config.yaml

   actions.txt

Where:

* ``config.yaml`` defines the study configuration.
* ``measure_config.yaml`` configures mitigation measures.
* ``actions.txt`` defines the operations performed by SAMSON.

For information on executing a study, see :doc:`running_samson`.

config.yaml
-----------

The file ``config.yaml`` is the primary study configuration.

It references the datasets required by the study and controls how
SAMSON performs its calculations.

Configuration Structure
~~~~~~~~~~~~~~~~~~~~~~~

The file consists of five main sections:

.. code-block:: text

   config.yaml

   ├── General Settings
   ├── Area Model
   ├── Traffic Model
   ├── Interaction Model
   └── Logger

General Settings
~~~~~~~~~~~~~~~~

The general settings control study-wide behaviour.
Typical settings include:

* Configuration version.
* Input location.
* Output location.
* Export location.
* Parallel execution.

The ``inputLocation`` acts as the root directory for all referenced
datasets.

For example:

.. code-block:: yaml

   inputLocation: \

   areaModel:
     links: Area\links.csv

will load:

.. code-block:: text

   \Area\links.csv

Area Model
~~~~~~~~~~

The ``areaModel`` section references the datasets that define the
physical study area.
These datasets include:

* Network geometry.
* Traffic regions.
* Objects.
* Environmental conditions.

The referenced files correspond directly to the area model described in
:ref:`user_guide_creating_area`.

Traffic Model
~~~~~~~~~~~~~

The ``trafficModel`` section references the datasets describing vessel
traffic within the study area.
These datasets define:

* Ship categories.
* Traffic on links.
* Traffic in cells.

Together they determine where vessels operate and how often they
appear within the study.

Interaction Model
~~~~~~~~~~~~~~~~~

The ``interactionModel`` section defines the datasets required to
convert traffic into exposures, events and collisions.
The interaction model references:

* Traffic characteristics.
* Causation factors.
* Measures.

These datasets form the connection between the study inputs and the risk
calculations described in the theory documentation.

Logger
~~~~~~

The ``logger`` section controls the logging output produced during
execution.

Example:

.. code-block:: yaml

   logger:
     fileName: samson.log
     logLevel: warning

Supported log levels are:

* ``debug``
* ``info``
* ``warning``
* ``error``

Further information is provided in :doc:`running_samson`.

Example
~~~~~~~

A simplified example configuration is shown below:

.. code-block:: yaml

   apiVersion: 0.0.2

   inputLocation: \
   outputLocation: \Results\
   exportLocation: \Export\

   areaModel:
     vertices: Area\vertices.csv
     links: Area\links.csv
     objects: Area\objects.csv

   trafficModel:
     shipCategories: Traffic\shipcategories.csv
     shipsOnLinks: Traffic\shiplinks.csv

.. _measure_config_yaml:

measure_config.yaml
-------------------

The file ``measure_config.yaml`` controls which mitigation measures are
active during a study.

Measures influence the transition from events to collisions. Individual
measures can be enabled or disabled to evaluate their effect on the
predicted accident frequencies.

For a detailed description of the underlying models and assumptions, see
:ref:`theory_measures`.

Drift Measures
~~~~~~~~~~~~~~

Drift measures reduce the probability that a drifting vessel collides with an object.
The following drift measures are available:

* ``engineRepair`` (Enables the :ref:`measure_engine_repair`).

* ``anchoring`` (Enables :ref:`measure_anchoring`).

* ``passingDistance`` (Enables the :ref:`measure_passing_distance`).

* ``ertv`` (Enables the :ref:`measure_ertv`).

.. note::

    If the ``ertv`` is enabled, the required input files should be configured (see :ref:`user_guide_ertv`).
    The other measures do not require additional configuration.
    They are part of the SAMSON standard model.

Ram Measures
~~~~~~~~~~~~

Ram measures reduce the probability that a ramming vessel collides with an object.
The following ram measures are available:

* ``avoidance``  (Enables the :ref:`measure_avoidance`).

* ``passingDistance`` (Enables the :ref:`measure_passing_distance`).

Example
~~~~~~~

.. code-block:: yaml

   apiVersion: 0.0.1

   driftMeasures:
     engineRepair: true
     anchoring: true
     passingDistance: false
     ertv: false

   ramMeasures:
     avoidance: true

In this configuration the engine repair and anchoring measures are
applied to drift events. For ram events,
the avoidance model is enabled.

actions.txt
-----------

The file ``actions.txt`` defines the operations that SAMSON performs.
Actions are executed sequentially.

Supported Actions
~~~~~~~~~~~~~~~~~

Common actions are:

* ``load``
* ``compute``
* ``save``

Example
~~~~~~~

.. code-block:: text

   load TrafficDataBase
   save TrafficDataBase area shapefile

   compute TrafficDataBase exposure
   compute TrafficDataBase event
   compute TrafficDataBase collision

   save TrafficDataBase results csv

This workflow:

#. Loads the study.
#. Exports the defined area to shapefiles.
#. Computes exposures.
#. Computes events.
#. Computes collisions.
#. Exports the results.

Case Structure
--------------

A typical SAMSON case contains:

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

And a config.yaml file for a complete SAMSON study looks like this:

.. code-block:: yaml

    apiVersion: 0.0.2
    inputLocation: \
    outputLocation: \Results\
    exportLocation: \Export\
    parallel: true
    areaModel:
      vertices: Area\vertices.csv
      waypoints: Area\waypoints.csv
      links: Area\links.csv
      cells: Area\cells.csv
      objects: Area\objects.csv
      weatherstations: Area\weatherstations.csv
      windstrength: Area\windstrength.csv
      winddirection: Area\winddirection.csv
      current: Area\current.csv
      tide: Area\tide.csv
    trafficModel:
      shipCategories: Traffic\shipcategories.csv
      shipsOnLinks: Traffic\shiplinks.csv
      shipsOnCells: Traffic\shipcells.csv
    interactionModel:
      model: sem
      measuresConfig: measure_config.yaml
      shipLinkData: ModelData\shiplinkdata.csv
      shipCellData: ModelData\shipcelldata.csv
      causationFactors: Causation\causationfactors.csv
    logger:
      fileName: samson.log
      logLevel: warning
