.. _user_guide_creating_area:

Creating a SAMSON Area
======================

Introduction
------------

A SAMSON area describes the geographical environment, traffic,
environmental conditions, causation factors and mitigation measures
required for a risk assessment.

The input data are stored in a collection of CSV files that are linked
through unique identifiers. The same geographical area can therefore be
evaluated with multiple traffic scenarios, environmental conditions and
risk assumptions.

Coordinate and Unit Conventions
-------------------------------

SAMSON uses geographic coordinates (WGS84) to define locations and
geometries. All geographical coordinates are expressed in decimal degrees.

For directions, SAMSON uses the East-North-Up (ENU) convention. Angles
are expressed in radians and measured counterclockwise from East:

* :math:`0`: East
* :math:`\pi/2`: North
* :math:`\pi`: West
* :math:`3\pi/2`: South

All directions are specified as *going-to* directions.

Unless stated otherwise, SAMSON uses SI units for all input values.
For further details, see :ref:`theory_conventions`.

.. note::

    In the :ref:`theory` documentation, frequencies are expressed per
    second, following the SI unit convention described in
    :ref:`theory_conventions`.

    In practice, SAMSON does not prescribe a fixed time unit for traffic
    frequencies. Users may express passage frequencies per second,
    per year, or using another time unit.

    The selected time unit must be used consistently throughout the
    study. The resulting exposure, event and collision frequencies
    are expressed using the same time unit.

    In particular, the ship-ship causation factor must be consistent
    with the selected time basis.

Data Model Overview
-------------------

The relationship between the most important datasets is illustrated
below.

.. code-block:: text

   vertices
   │
   ├── waypoints
   │   └── links
   │       └── shiplinks
   │           └── shiplinkdata
   │
   ├── cells
   │   └── shipcells
   │       └── shipcelldata
   │
   ├── objects
   ├── weatherstations
   └── zones

   shipcategories
   ├── shiplinks
   ├── shipcells
   └── causationfactors

Case Structure
--------------

A SAMSON case typically contains the following folders:

.. code-block:: text

   Area/
   Traffic/
   ModelData/
   Causation/
   Measures/

* **Area** Contains the geographical definition of the study area.
* **Traffic** Contains ship categories and traffic assignments.
* **ModelData** Contains traffic characteristics associated with links and cells.
* **Causation** Contains causation factors.
* **Measures** Contains optional measure definitions such as ERTVs.

Identifiers
-----------

SAMSON uses unique identifiers (``uid``) to relate records stored in
different files.
Identifiers are case-sensitive and must be unique within a file.
For example:

* Waypoints reference vertices through ``vertex_uid``.
* Links reference waypoints through ``start`` and ``end``.
* Shiplinks reference links through ``link_uid``.
* Causation factors reference ship categories through ``ship_uid``.

Identifiers may contain both characters and numbers.

Core Area Model
---------------

Vertices
~~~~~~~~

Vertices form the foundation of the SAMSON geometry model.
All geometries in SAMSON are represented using geographic coordinates in WGS84.

.. code-block:: text

    EPSG:4326

All coordinates stored in the SAMSON vertex table therefore consist of latitude and longitude.
All geometries are represented through references to vertices stored in
the shared vertex table.

**File:** ``vertices.csv``

Example

.. code-block:: text

   uid,lat,lon
   0,52.970102,5.401205
   1,52.972015,5.408774
   2,52.975441,5.412835

Waypoints
~~~~~~~~~

Waypoints represent navigational nodes used to define the traffic
network.

Each waypoint references a vertex.

**File:** ``waypoints.csv``

Example:

.. code-block:: text

   uid,vertex_uid,description,radius
   WP01,0,North Entrance,1.0
   WP02,1,Channel Bend,1.0
   WP03,2,Harbour Entrance,1.0

* ``vertex_uid`` points to the respective ``uid`` in the vertices table.
* ``description`` is a general description of the waypoint - not explicitly used in SAMSON.
* ``radius`` defines the waypoint radius [m]. The field is currently not
  used by the SAMSON calculation engine but is reserved for future
  functionality.

Links
~~~~~

Links define traffic connections between waypoints.
Links are directed. Therefore, a reverse link needs to be included if
ships should also be modelled in the other direction.
Traffic is not stored directly on the link itself.

**File:** ``links.csv``

Example:

.. code-block:: text

   uid,start,end,description
   L01,WP01,WP02,North Route
   L02,WP02,WP03,Harbour Route

* ``start`` refers to the waypoint where the (directed) link starts.
* ``end`` refers to the waypoint where the (directed) link ends.
* ``description`` is a general description of the link - not explicitly used in SAMSON.

Cells
~~~~~

Cells represent traffic regions.
Cells are polygon geometries represented through ordered vertex lists.
The polygon geometry should be closed, that is, the first vertex_uid must be
equal to the last vertex_uid in the ordered vertex list.
The polygons should be defined in counter-clockwise order.

**File:** ``cells.csv``

Example:

.. code-block:: text

   uid,num_vertex_uids,vertex_uids,...,grid_uid,description
   C01,5,100,101,102,103,100,G01,Square cell
   C02,4,104,105,106,104,G01,Triangular cell

* ``num_vertex_uids`` refers to the number of vertices defining the cell boundary.
* ``vertex_uids,...`` represents an ordered list of vertex identifiers.
  SAMSON constructs the cell geometry by connecting the referenced
  vertices in sequence. The polygon must be closed, meaning that the
  first and last vertex identifier must be identical.
* ``grid_uid`` is an administrative identifier that can be used to group
  cells. It is currently only used during shapefile export.
* ``description`` is a general description of the cell - not explicitly used in SAMSON.

.. note::

    Cells should have a minimum length and width of ``Maximum sub-cell grid size`` (see :ref:`theory_model_parameters`)

Objects
~~~~~~~

Objects represent fixed infrastructure or obstacles.
Objects do not necessarily need to be closed.
Closed objects should be defined in counter-clockwise order.

Examples include:

* Platforms
* Wind farms
* Wind turbines

**File:** ``objects.csv``

Example:

.. code-block:: text

   uid,type,num_vertex_uids,vertex_uids,...,elevation,description
   P01,platform,5,200,201,202,203,204,25.0,Production Platform

* ``type`` describes the type of the object - not explicitly used in SAMSON
* ``num_vertex_uids`` refers to the number of vertices that define the object.
* ``vertex_uids,...`` represents an ordered list of vertex identifiers.
  SAMSON constructs the object geometry by connecting the referenced
  vertices in sequence.
* ``elevation`` is the elevation of the object [m]. A ship can only
  collide with the object when the object elevation lies between the
  ship's draft and air draft.
* ``description`` is a general description of the object - not explicitly used in SAMSON.

Traffic Model
-------------

Ship Categories
~~~~~~~~~~~~~~~

Ship categories define vessel dimensions and default operating
characteristics.

**File:** ``shipcategories.csv``

Example:

.. code-block:: text

   uid,type,length,width,height,draft,default_speed,description
   SC01,merchant,120,18,30,6,10,Cargo Vessel
   SC02,tanker,180,28,40,10,8,Tanker

* ``type`` is a general description of the type of the ship - not explicitly used in SAMSON.
* ``length`` is the overall length of the ship [m].
* ``width`` is the overall width of the ship [m].
* ``height`` is the overall height of the ship (the sum of draft and air draft) [m].
* ``draft`` is the draft of the ship [m].
* ``default_speed`` is the default speed of the ship [m/s].
* ``description`` is a general description of the ship - not explicitly used in SAMSON.

.. note::

    Ship speeds must be strictly positive. A speed of zero is not
    supported by the exposure models.

    This requirement applies to ``default_speed`` in
    ``shipcategories.csv`` and to ``speed`` in ``shiplinkdata.csv``
    and ``shipcelldata.csv``.

    If no speed is specified for link or cell traffic, the default
    speed of the corresponding ship category is used.

Link Traffic
~~~~~~~~~~~~~~~~~~~

Link traffic is assigned through two files:

**Files:** ``shiplinks.csv`` **and** ``shiplinkdata.csv``

``shiplinks.csv`` defines which ship categories sail on which links.

Example:

.. code-block:: text

   uid,ship_uid,link_uid,shiplinkdata_uid
   SL01,SC01,L01,SLD01
   SL02,SC02,L01,SLD02

* ``ship_uid`` refers to the ``uid`` of the ship modelled on the link.
* ``link_uid`` refers to the ``uid`` of the link on which the ship is modelled.
* ``shiplinkdata_uid`` refers to the ``uid`` of the row in shiplinkdata that describes the traffic.

``shiplinkdata.csv`` defines the traffic characteristics for a ship-link combination.


Example:

.. code-block:: text

   uid,frequency,speed,mu,sigma
   SLD01,5000,10,0,25
   SLD02,1000,8,0,35

Where:

* ``frequency`` is the passage frequency [ships/selected time unit].
* ``speed`` is the sailing speed [m/s].
* ``mu`` is the mean lateral position [m], negative offsets are to the right of the link direction.
* ``sigma`` is the standard deviation of the lateral distribution [m].

Cell Traffic
~~~~~~~~~~~~~~~~~~

Cell traffic is assigned through:

**Files:** ``shipcells.csv`` **and** ``shipcelldata.csv``

``shipcells.csv`` defines which ship categories sail in which cells.

Example:

.. code-block:: text

   uid,ship_uid,cell_uid,celldata_uid
   SCL01,SC01,C01,SCD01
   SCL02,SC02,C01,SCD02

* ``ship_uid`` refers to the ``uid`` of the ship modelled on the cell.
* ``cell_uid`` refers to the ``uid`` of the cell on which the ship is modelled.
* ``celldata_uid`` refers to the ``uid`` of the row in shipcelldata that describes the traffic.

``shipcelldata.csv`` defines traffic characteristics inside the cell.

Example:

.. code-block:: text

   uid,density,speed,direction
   SCD01,0.005,5,3.14
   SCD02,0.1,,

Where:

* ``density`` is the vessel occupancy time per unit area and per
  selected time unit [ship·s/(m²·selected time unit)].
  When the selected time unit is seconds, this corresponds to the
  average number of ships present per square metre.
* ``speed`` is the average sailing speed [m/s]. If not provided, the default speed of the ship is used as defined in ``shipcategories.csv``.
* ``direction`` is the modelled traffic direction [rad]. :math:`0` implies that the modelled traffic is headed to the east. If not provided, it is assumed that every direction is equally likely.

.. admonition:: Example: Calculating cell traffic density

    Suppose that 10 vessels are observed within a cell of
    :math:`1\,\mathrm{km}^2` during one year. Together, these vessels
    spend 400 hours inside the cell (for example, 40 hours per vessel).
    The density depends on the selected time unit.
    For frequencies expressed per second:

    .. math::

       \rho_{\mathrm{second}}
       &= \frac{400\cdot3600}
       {1000^2\cdot365\cdot24\cdot3600}\\
       &\approx 4.57\times10^{-8}.

    For frequencies expressed per year:

    .. math::

       \rho_{\mathrm{year}}
       &= \frac{400\cdot3600}{1000^2}\\
       &= 1.44.

    The first value represents the average number of vessels
    present per square metre. The second represents accumulated
    vessel occupancy time per square metre per year.

    The selected time unit must be used consistently throughout
    the SAMSON study, including correct calibration of the ship-ship causation factors.

Environmental Model
-------------------

The environmental model describes the weather, current and tidal
conditions that apply within a study area. Environmental conditions are
defined using a collection of lookup tables that are referenced by one
or more weather stations.

A weather station links a geographical location to a set of
environmental statistics.

Overview
~~~~~~~~

The relationships between the environmental tables are shown below.

.. code-block:: text

   Weather Station
   │
   ├── Wind Strength Table
   │     └── Wind Direction Table
   │
   ├── Current Table
   │
   └── Tide Table

Multiple weather stations may reference different environmental tables.
This allows environmental conditions to vary throughout the study area.

Environmental Tables
~~~~~~~~~~~~~~~~~~~~

Several CSV files contain multiple logical tables. Individual tables are
distinguished using the ``table_uid`` column.

For example, ``windstrength.csv`` may contain multiple wind strength
tables:

.. code-block:: text

   uid,table_uid,scale,probability,...
   W01,WIND01,4,0.25,...
   W02,WIND01,5,0.75,...

   W03,WIND02,3,0.40,...
   W04,WIND02,4,0.60,...

In this example, ``WIND01`` and ``WIND02`` represent two different wind
strength distributions.

Probability Normalization
~~~~~~~~~~~~~~~~~~~~~~~~~

Whenever a table contains a ``probability`` column, the probabilities
must be normalized within each individual ``table_uid``.
In other words, the sum of all probabilities belonging to the same
``table_uid`` shall equal one.
Mathematically:

.. math::

   \sum_i P_i = 1

for every unique value of ``table_uid``.

Example:

.. code-block:: text

   table_uid,probability
   WIND01,0.25
   WIND01,0.75

is valid because:

.. math::

   0.25 + 0.75 = 1.0

while:

.. code-block:: text

   table_uid,probability
   WIND01,0.25
   WIND01,0.50

is invalid because:

.. math::

   0.25 + 0.50 = 0.75

The normalization requirement applies to:

* Wind strength tables.
* Wind direction tables.
* Current tables.

Tide tables do not contain probabilities and are therefore exempt from
this requirement.

Weather Stations
~~~~~~~~~~~~~~~~

A weather station references the following environmental tables.

.. code-block:: text

   Weather Station
   │
   ├── Wind Strength Table
   │     └── Wind Direction Table
   │
   ├── Current Table
   │
   └── Tide Table

Weather stations connect geographical locations with environmental
conditions.

**File:** ``weatherstations.csv``


Example:

.. code-block:: text

   uid,vertex_uid,description,windstrength_table_uid,current_table_uid,tide_table_uid,tide_angle
   WS01,300,North Sea Station,WIND01,CUR01,TIDE01,1.57

Where:

* ``vertex_uid`` is the ``uid`` of the vertex corresponding to the
  location of the weather station.
* ``description`` is human-readable text used for administration only.
  This field does not influence calculations.
* ``windstrength_table_uid`` is the ``uid`` of the corresponding wind
  strength table.
* ``current_table_uid`` is the ``uid`` of the corresponding current
  table.
* ``tide_table_uid`` is the ``uid`` of the corresponding tide table.
* ``tide_angle`` is the direction of the tidal flow [rad]. :math:`0` implies that the tide direction is going to the east.

Wind Strength
~~~~~~~~~~~~~

Defines the probability distribution of wind strength.

The file may contain multiple wind strength tables, distinguished by the
``table_uid`` column. Each weather station references a single wind
strength table through ``windstrength_table_uid``.

Every wind strength class may reference its own wind direction
distribution.

**File:** ``windstrength.csv``

Example:

.. code-block:: text

   uid,table_uid,scale,probability,wave_height,winddirection_table_uid
   W01,WIND01,4,0.25,1.0,WD01
   W02,WIND01,5,0.15,1.8,WD02
   W03,WIND01,6,0.60,2.5,WD03

Where:

* ``table_uid`` identifies the wind strength table.
* ``scale`` is the Beaufort wind force.
* ``probability`` is the probability of occurrence of the combination
  of ``scale`` and ``table_uid``.
* ``wave_height`` is the corresponding significant wave height [m].
* ``winddirection_table_uid`` is the ``uid`` of the wind direction table
  associated with this wind strength class.

.. note::

   For every unique ``table_uid``, the probabilities must sum to one.

Wind Direction
~~~~~~~~~~~~~~

Defines directional wind statistics.

The file may contain multiple wind direction tables, distinguished by
``table_uid``. These tables are referenced by
``winddirection_table_uid`` in ``windstrength.csv``.

The wind direction distribution may vary for different wind strength
classes.

**File:** ``winddirection.csv``

Example:


.. code-block:: text

   uid,table_uid,angle,probability
   WD01,WD01,0,0.10
   WD02,WD01,0.78,0.20
   WD03,WD01,1.57,0.25
   WD04,WD01,3.14,0.45

Where:

* ``table_uid`` identifies the wind direction table.
* ``angle`` is the going-to wind direction [rad]. :math:`0` implies that the wind is blowing to the east.
* ``probability`` is the probability associated with the direction.


.. note::

   For every unique ``table_uid``, the probabilities must sum to one.

Current
~~~~~~~

Defines current conditions.

A current table describes the probability distribution of current
velocity and current direction at a weather station location. Each row
represents a possible current state together with its probability of
occurrence.

The file may contain multiple current tables, distinguished by
``table_uid``. Weather stations reference a current table through
``current_table_uid``.

**File:** ``current.csv``

Example:


.. code-block:: text

   uid,table_uid,velocity,angle,probability
   C01,CUR01,0.5,0.78,0.50
   C02,CUR01,1.0,3.14,0.50

Where:

* ``table_uid`` identifies the current table.
* ``velocity`` is the current velocity [m/s].
* ``angle`` is the current direction [rad]. :math:`0` implies that the current is directed to the east.
* ``probability`` is the probability of occurrence of the current
  condition.


.. note::

   For every unique ``table_uid``, the probabilities must sum to one.

Tide
~~~~

Defines the tidal velocity variation as a sum of harmonic tidal velocity constituents.

The tidal velocity :math:`v_{tide}` is reconstructed from the amplitudes,
angular frequencies and phases stored in the tide table.

The file may contain multiple tide tables, distinguished by
``table_uid``. Weather stations reference a tide table through
``tide_table_uid``.

**File:** ``tide.csv``

Example:


.. code-block:: text

   uid,table_uid,amplitude,angular_frequency,phase
   T01,TIDE01,1.20,0.000141,0.0
   T02,TIDE01,0.35,0.000282,1.57

Where:

* ``table_uid`` identifies the tide table.
* ``amplitude`` is the velocity amplitude of the tidal constituent [m/s].
* ``angular_frequency`` is the angular frequency of the constituent
  [rad/s].
* ``phase`` is the phase shift of the constituent [rad].

The instantaneous tidal velocity is computed as:

.. math::

   v_{tide}(t)=\sum_i A_i \cos(\omega_i t + \phi_i)

where:

* :math:`A_i` is the constituent velocity amplitude.
* :math:`\omega_i` is the constituent angular frequency.
* :math:`\phi_i` is the constituent phase.
* :math:`t` is time.

:math:`v_{tide}` is the signed velocity component along the tidal axis.
The direction of tidal flow is specified separately using
``tide_angle`` in ``weatherstations.csv``.


Causation Factors
-----------------

Each ship category requires causation factors.

These convert exposure frequencies into event frequencies.

**File:** ``causationfactors.csv``


Example:

.. code-block:: text

   ship_uid,ship_ship_factor,drift_factor,ram_factor
   SC01,1.0e-5,5.0e-6,2.0e-6
   SC02,8.0e-6,3.0e-6,1.0e-6

Where:

* ``ship_uid`` refers to the ``uid`` of the ship.
* ``ship_ship_factor`` is the causation factor for ship-ship exposure. It is dimensionless, but depends on the selected time period.
* ``drift_factor`` is the causation factor for drift exposure. It is the probability of an engine failure per sailed :math:`m` [1/m].
* ``ram_factor`` is the causation factor for ram exposure. It is the probability of a steering failure per sailed :math:`m` [1/m].

.. note::

    The ship-ship causation factor is dimensionless, but its
    numerical value depends on the selected time unit.

    In SAMSON, ship-ship exposure depends on the product of two
    traffic quantities. Consequently, converting both traffic
    quantities from a per-second to a per-year basis increases
    the calculated exposure by the square of the conversion
    factor.

    Causation factors must therefore be calibrated consistently
    with the selected time unit and the corresponding observed
    event frequencies.

Measures
--------

Measures can be configured with the measure configuration (see :ref:`measure_config_yaml`).

.. _user_guide_ertv:

Emergency Response Towing Vessel
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

An Emergency Response Towing Vessel (ERTV) is a mitigation measure that can
reduce drift collision frequencies by
intervening before a drifting vessel reaches a hazard (see :ref:`measure_ertv`).

The ERTV model is defined through the following files:

* ``ertvs.csv``
* ``ertvoperationdata.csv``
* ``ertvconnectiontables.csv``
* ``ertvobjectblacklist.csv`` (optional)

Data Model
^^^^^^^^^^

The relationship between the ERTV datasets is illustrated below.

.. code-block:: text

   ertvs
   │
   └── ertvoperationdata
          │
          └── ertvconnectiontables

ERTV Definitions
^^^^^^^^^^^^^^^^

ERTVs are represented as point locations.

Each ERTV references an operation-data record describing its response
behaviour.

**File:** ``ertvs.csv``

Example:

.. code-block:: text

   uid,vertex_uid,description,default_speed,operationData_uid
   E01,500,Western ERTV,10,EOD01
   E02,501,Northern ERTV,15,EOD02

Where:

* ``vertex_uid`` refers to the respective ``uid`` in ``vertices.csv``.
* ``description`` is a human-readable description.
* ``default_speed`` is the calm water speed of the ERTV [m/s].
* ``operationData_uid`` references a row in ``ertvoperationdata.csv``.

Operation Data
^^^^^^^^^^^^^^

Operation data define the operational response characteristics of an
ERTV.

**File:** ``ertvoperationdata.csv``

Example:

.. code-block:: text

   uid,dispatch_time,lowest_scale,highest_scale,connection_table_uid
   EOD01,3200,0,12,EST0
   EOD02,3200,0,12,EST0

Where:

* ``dispatch_time`` is the response delay between the start of the drift
  event and ERTV deployment [s].
* ``lowest_scale`` is the minimum Beaufort scale for which the ERTV
  is considered operational.
* ``highest_scale`` is the maximum Beaufort scale for which the ERTV
  is considered operational.
* ``connection_table_uid`` references an ERTV connection probability
  table.

Connection Probability Tables
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The probability of successfully establishing a towing connection may
depend on the environmental conditions.

Connection probabilities are defined as a function of Beaufort wind
force.

**File:** ``ertvconnectiontables.csv``

Example:

.. code-block:: text

    uid,table_uid,scale,probability
    01,EST0,0,1.0
    02,EST0,1,1.0
    03,EST0,2,1.0
    04,EST0,3,1.0
    05,EST0,4,1.0
    06,EST0,5,1.0
    07,EST0,6,0.7
    08,EST0,7,0.5
    09,EST0,8,0.3
    10,EST0,9,0.2
    11,EST0,10,0.1
    12,EST0,11,0.05
    13,EST0,12,0.01

Where:

* ``table_uid`` identifies the connection probability table.
* ``scale`` is the Beaufort wind force.
* ``probability`` is the probability that the ERTV successfully
  establishes a towing connection under the specified wind conditions.

Multiple ERTVs may reference the same connection probability table.

Object Blacklist
^^^^^^^^^^^^^^^^

Not every object in a study area must necessarily be protected by ERTV
operations.

Objects can be excluded from ERTV mitigation calculations through the
optional blacklist file.

**File:** ``ertvobjectblacklist.csv``

Example:

.. code-block:: text

   uid,object_uid
   1,P01
   2,P02

Where:

* ``object_uid`` refers to an object defined in ``objects.csv``.
