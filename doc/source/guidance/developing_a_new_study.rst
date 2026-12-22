.. warning::

    Under development

.. _developing_a_new_study:

Developing a New Study
======================

Introduction
------------

Developing a SAMSON study is typically an iterative process.

Although it is tempting to immediately construct a complete study with
traffic, environmental conditions and mitigation measures, it is
generally more efficient to build and validate the study step by step.

The recommended workflow is shown below.

.. code-block:: text

   Build Area
       │
       ▼

   Create Traffic Database
       │
       ▼

   Review Traffic Database
       │
       ▼

   Run SAMSON
       │
       ▼

   Review Results

In practice, this workflow is not linear, as the choices in the area definition depend on the traffic and vice versa.

Step 1 - Define the Study Area
------------------------------

The first step is to define the geographical area.

A study area typically contains:

* Route network.
* Cell structure.
* Objects.
* Weather stations.

The required datasets are described in :doc:`../user_guide/creating_a_study_area`

Step 2 - Create the Traffic Database
------------------------------------------

The traffic database is often filled using AIS data. The different ships in the dataset
should be categorized in ship categories. Then, for each vessel movement needs to be determined
how it should be represented in the traffic database. SAMSON supports ``link traffic`` and ``cell traffic``.
Generally, route-bound traffic should be modelled on links, whereas other activities can be modelled on cells.
For guidance, see: :doc:`links_vs_cells`

When the traffic representation is finished, it should be verified that the result is a good representation of
the traffic in the area.

Step 3 - Review the Results
---------------------------

Inspect the generated result files.

Typical checks include:

* Do the highest collision frequencies occur in the expected locations?
* Do crossing routes generate crossing collisions?
* Do environmental conditions influence drift collisions?
* Do mitigation measures reduce collision frequencies?

For details regarding result interpretation, see :doc:`../user_guide/result_files`

Further Reading
---------------

* :doc:`../user_guide/creating_a_study_area`
* :doc:`../user_guide/configuration_files`
* :doc:`../user_guide/running_samson`
* :doc:`../user_guide/result_files`
* :doc:`links_vs_cells`
* :doc:`../theory/index`