Pilot Assistance
~~~~~~~~~~~~~~~~

Pilot assistance can be activated within geographical regions.

The pilot assistance model consists of three datasets:

**Files:** ``zones.csv`` **and** ``pilotassistancezone.csv`` **and** ``pilotassistanceship.csv``

``zones.csv`` defines the geographical areas in which pilot assistance
may be available.

Example:

.. code-block:: text

   uid,num_vertex_uids,...,description
   Z01,4,400,401,402,403,Port Pilot Area

Where:

* ``uid`` uniquely identifies the zone.
* ``num_vertex_uids`` define the number of vertices of the corresponding polygon.
* ``...`` define the vertices (no standard CSV format).
* ``description`` is human-readable text used for administration only.

``pilotassistancezone.csv`` defines the probability that pilot
assistance is available within a zone.

Example:

.. code-block:: text

   zone_uid,probability
   Z01,0.30

Where:

* ``zone_uid`` refers to the corresponding zone in ``zones.csv``.
* ``probability`` is the probability that pilot assistance is available
  within the zone.

``pilotassistanceship.csv`` defines the probability that a ship category
uses pilot assistance.

Example:

.. code-block:: text

   ship_uid,probability
   Cargo,0.30
   Tanker,0.20

Where:

* ``ship_uid`` refers to the corresponding ship category in
  ``shipcategories.csv``.
* ``probability`` is the probability that the ship category employs a
  pilot.

The final probability that a pilot is present depends on both the
geographical location and the ship category.

.. note::
   This documentation is subject to change as pilot assistance is currently not fully implemented in SAMSON.