.. _theory_traffic:

Traffic description
===================

Traffic is the primary input to the exposure models described in the
following chapters. SAMSON does not prescribe how traffic data is
obtained. Traffic can be derived from AIS observations, traffic
forecasts, expert judgement, or other external sources.

Link traffic represents ships that follow predefined routes and is
assigned to links.

Cell traffic represents ships that are not assigned to a specific route
and is assigned directly to spatial cells.

Nomenclature
------------

+-------------------+----------------------------------------------------------------------------------------+
| Symbol            | Meaning                                                                                |
+===================+========================================================================================+
| :math:`Q`         | Number of passages per unit time                                                       |
+-------------------+----------------------------------------------------------------------------------------+
| :math:`\mu`       | Mean value of the lateral distribution                                                 |
+-------------------+----------------------------------------------------------------------------------------+
| :math:`\sigma`    | Standard deviation of the lateral distribution                                         |
+-------------------+----------------------------------------------------------------------------------------+
| :math:`u`         | Speed over ground (:math:`u>0`)                                                        |
+-------------------+----------------------------------------------------------------------------------------+
| :math:`\rho`      | Traffic density                                                                        |
+-------------------+----------------------------------------------------------------------------------------+
| :math:`\theta`    | Traffic direction                                                                      |
+-------------------+----------------------------------------------------------------------------------------+

.. _theory_traffic_link:

Link traffic description
------------------------

Link traffic represents vessel movements assigned to a link in the
traffic network.

For each link :math:`i` and ship type :math:`j`, the following
properties are defined:

* :math:`Q` Number of passages per unit time [ships/s].
* :math:`\mu` Mean value of the lateral distribution [m].
* :math:`\sigma` Standard deviation of the lateral
  distribution [m].
* :math:`u` Representative speed on the link (optional) [m/s].

The lateral distribution describes how ships are distributed around the
link centre line. Looking in the direction of the link, positive lateral
offsets are located to the left of the centre line and negative lateral
offsets to the right.

If no representative speed is specified, the default speed defined for the ship type is used.

.. note::

   The SAMSON implementation permits multiple traffic descriptions
   for the same link and ship type. This functionality can be used
   to represent complex lateral distributions or speed distributions.

.. _theory_traffic_cell:

Cell traffic description
------------------------

Cell traffic represents vessel movements through a cell.

A distinction is made between directed and undirected traffic cells.

* In a directed traffic cell, vessels are assumed to travel in a
  predefined direction.

* In an undirected traffic cell, all sailing directions are assumed
  equally likely.

For each cell :math:`i` and ship type :math:`j`, the following
properties may be defined:

* :math:`\rho` Traffic density [:math:`s\,s^{-1}\,m^{-2}`].
* :math:`\theta` Representative traffic direction (optional) [rad].
* :math:`u` Representative speed (optional) [m/s].

Traffic density is defined as the presence ratio of a ship type in a
cell. It represents the amount of time spent in the cell per unit time
and unit area and is expressed in :math:`s\,s^{-1}\,m^{-2}`.

If no representative speed is specified, the default speed of the
corresponding ship type is used.

If no traffic direction is specified, the cell is treated as an
undirected traffic cell.

.. _theory_traffic_discretization:

Traffic discretization
----------------------

Several exposure models require a spatial discretization of traffic descriptions.
This discretization is generated automatically by SAMSON
and is used internally during exposure calculations. The discretization parameters are listed in :ref:`theory_model_parameters`.

* Link traffic is discretized into sublinks. The traffic area in a link is described by the minimum
  and maximum extent of all traffic distributions, where each traffic distribution is truncated
  at :math:`\mu \pm 3\sigma`. This traffic area is then discretized in parallel sublinks separated by the
  maximum sublink bin size.

* Cell traffic is discretized into a roughly uniform grid of subcells
  covering the cell area. Traffic is distributed over the subcells in
  proportion to the represented area.

The generated sublinks and subcells inherit the traffic properties of the
original traffic elements and are subsequently used by the relevant
exposure models.