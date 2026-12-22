.. warning::

   Under Development

Implementation details
----------------------

Nomenclature
~~~~~~~~~~~~

+--------------------------------------------+-----------------------------------------------------------------------+
| Symbol                                     | Meaning                                                               |
+============================================+=======================================================================+
| :math:`\mu_{\theta}`                       | Mean value of ram heading distribution                                |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\mu_{y}`                            | Mean value of lateral distribution for a link-ship pair               |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\sigma_{\theta}`                    | Standard deviation of ram heading distribution                        |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\sigma_{y}`                         | Standard deviation of lateral distribution for a link-ship pair       |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\theta_{drift}`                     | The ship's drift heading                                              |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\theta_{wind}`                      | Wind heading                                                          |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\theta_{j,min}`                     | Lower boundary of the ram exposure heading for object :math:`j`       |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\theta_{j,max}`                     | Upper boundary of the ram exposure heading for object :math:`j`       |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\boldsymbol{e}_{\textrm{current}}`  | 2D unit vector of the current velocity in the area                    |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\boldsymbol{e}_{\textrm{drift}}`    | 2D unit vector of the ship's (drift) velocity                         |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`\boldsymbol{e}_{\textrm{wind}}`     | 2D unit vector of the wind velocity in the area                       |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`v_{\textrm{current}}`               | Current speed in the area                                             |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`v_{\textrm{drift}}`                 | Drift speed of the ship                                               |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`v_{\textrm{drag}}`                  | Wind speed in the area                                                |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`N_{ram}`                            | Ram exposure frequency                                                |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`P_{i}`                              | Lateral probability for sublink :math:`i`                             |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`P_{k}`                              | Heading probability for bin :math:`k`                                 |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`Q`                                  | Passing ships on a link per type and time unit                        |
+--------------------------------------------+-----------------------------------------------------------------------+
| :math:`S_{k}`                              | Projected length on the sublink of bin :math:`k`                      |
+--------------------------------------------+-----------------------------------------------------------------------+


Route Bound
~~~~~~~~~~~

To calculate exposure frequencies for route-bound traffic, the following steps are performed:

#.  **Axis-Aligned Bounding Box (AABB) Filter** Filters geometry using axis-aligned boundaries to simplify spatial analysis.

#.  **Polygon Filter** Refines geometry filtering by considering link orientation and ram course.

#.  **Lateral Bins** Analyzes and prepares the lateral sublinks for further spatial operations.

#.  **Boundaries** Analyzes and prepares the heading range for further spatial operations.

#.  **Exposures no Shielding** Calculates the exposure frequency based on the processed spatial data for each seperate object.

    #.  **Projections** Creates bins based on the calculated boundaries and performs projections that serve as input for exposure analysis.

    #.  **Elevation Filter** Identifies and excludes object/ship type combinations that cannot result in exposure due to elevation constraints.

    #.  **Exposures** Computes the exposure frequencies for unique link/object/ship type combinations.

#.  **Exposures with Shielding** Calculates the exposure frequency, taking into account shielding effects with all objects.

    #.  **Bins** Creates bins based on the calculated boundaries

    #.  **Elevation Filter** Filters out object/ship type combinations that are not exposed due to elevation constraints, and identifies relevant bins and objects for evaluation.

    #.  **Projections** Performs projections that serve as input for exposure analysis.

    #.  **Exposures** Computes the exposure frequencies for unique link/object/ship type combinations.

The following sections provide a more detailed explanation of each step.

AABB Filter
^^^^^^^^^^^^

An axis-aligned bounding box can be constructed to enclose a link. By applying an offset to this box, nearby objects within the
surrounding area can be filtered. This offset must be reasonably considered in the analysis, especially for ships that may deviate
from the link and potentially collide with these objects. This offset is set at :math:`2.0e+004m`. Objects whose vertices lie
entirely outside the AABB (:numref:`fig:ShipObjectRamAabb`) are filtered out and excluded from subsequent processing.

.. _fig:ShipObjectRamAabb:
.. figure::
    ./images/ship-object-exposures/ram_aabb.svg
    :alt: ship_object_ram_aabb
    :align: center

    Axis-Aligned Bounding Box (AABB) Filter

Polgon Filter
^^^^^^^^^^^^^

To further reduce the number of considered exposures, a second spatial filter is applied. It is reasonable to assume that
the ramming direction relative to the link heading falls within the range of −0.7587 rad to +0.7587 rad. This interval corresponds
to :math:`3\sigma` of the normal distribution.

Using these constraints, a polygonal region can be constructed with the radius from the AABB filter. Any object whose
vertices lie entirely outside this polygon (:numref:`fig:ShipObjectRamPolygon`) is excluded from further analysis.

.. _fig:ShipObjectRamPolygon:
.. figure::
    ./images/ship-object-exposures/ram_polygon.svg
    :alt: ship_object_ram_polygon
    :align: center

    Polygon Filter

Lateral Bins
^^^^^^^^^^^^^

The lateral distribution for each ship–link combination is provided as input, modeled using a normal distribution defined by parameters
:math:`\mu_{y}` and :math:`\sigma_{y}`. To discretize the lateral regions for further analysis, the minimum and maximum values across all ship
types, spanning :math:`\pm3\sigma_{y}`, are used to define a rectangular area. This area is then divided into equally sized bins
(denoted by index :math:`i` and see :numref:`fig:ShipObjectRamLatBin`) to enable structured evaluation of the exposure. The discretization
approach is consistently applied across
all objects under consideration.

.. _fig:ShipObjectRamLatBin:
.. figure::
    ./images/ship-object-exposures/ram_lat_bins.svg
    :alt: ship_object_ram_lat_bins
    :align: center

    Lateral bins of a link

Boundaries
^^^^^^^^^^^^^

Assess whether the object (:math:`j`) intersects with the link (:math:`i`) by analyzing their geometric overlap. Identifying such intersections
is essential for subsequent geometry processing and ensures that relevant spatial interactions are correctly captured.

Hereafter the interaction boundaries for each lateral link (:math:`i`) with object (:math:`j`) are computed. These boundaries are computed
for each valid (:math:`ij`) pair.

The procedure can described as follows:

#.  Construct vectors from the start point of the link to each vertex of the object

#.  In case of no intersection between link and object:

    *  Construct vectors from the end point of the link to each vertex of the object

    *  Group the vectors originating from the start- and end point and calculate the lower and upper boundary angles
       (see :numref:`fig:ShipObjectRamObjBound`), incorporating clipping based on the :math:`\pm3\sigma` range of the heading distribution.

#.  In case of intersection between link and object:

    *  Group the vectors originating from the start point and calculate the lower and upper boundary angles, incorporating clipping based on
       the :math:`\pm3\sigma` range of the heading distribution.

.. _fig:ShipObjectRamObjBound:
.. figure::
    ./images/ship-object-exposures/ram_obj_bound.svg
    :alt: ship_object_ram_obj_bound
    :align: center

    Link object pair boundaries

Exposures no Shielding
~~~~~~~~~~~~~~~~~~~~~~

All ship types labeled as ‘unshielded’ must adhere to the procedures outlined in this section and are exempt from those described in the ‘Exposures with Shielding’ section.

Projections
^^^^^^^^^^^

The following steps are executed to compute the distance and projected segment on the link:

#.  Make an angle discretization (bins) within the saved boundaries. An equal bin size with a maximum bin size is applied.

#.  Compute for the centroids of the bins (k)

#.  Compute the rays from the object on the sublink

#.  Compute the projected length (:math:`S_{k}`) on the sublink

#.  Compute the weighed bare distance (:math:`D_{k}`) from sublink to object

#.  Store for each unique sublink/object/bin group: :math:`S_{k}`, :math:`D_{k}`

.. _fig:ShipObjectRamBin:
.. figure::
    ./images/ship-object-exposures/ram_bin.svg
    :alt: ship_object_ram_bin
    :align: center

    Bin computation

Elevation Filter
^^^^^^^^^^^^^^^^

Spatial elevation filtering involves restricting the analysis to ship objects pairs, where the object elevation is within the vertical range
of the ship type. This technique is particularly useful when assessing potential interactions between ships and surrounding objects, such as
bridges, overhead structures, or bathymetry. No exposure can occur if the object's elevation exceeds the ship type's height or falls below its
draft.

Exposures
^^^^^^^^^

The exposure frequency is determined for each unique set comprising a link, sublink, object, projection direction (bin) and ship type.

Each sublink represents a segment of the lateral area adjacent to the main link. Based on the link-ship parameters :math:`\mu_{y}` and :math:`\sigma_{y}`,
the probability of a ship type occupying a specific lateral position can be calculated using:

.. math::
    :label: eq_ram_prob_lateral

    P_{i}(y) = \int ^{+y_{i}} _{-y_{i}} g(y)dy

Here :math:`\pm y_{i}` defines the boundaries of the sublink bin's width.

Function :math:`f` is the ram heading distribution function. The probability is computed with the integral between the minimum and maximum
:math:`\theta` values of bin :math:`k`. The link heading serves as the value of :math:`mu_{\theta}`.

.. math::
    :label: eq_ram_prob_heading

    P_{k}(\theta) = \int ^{+\theta_{k}} _{-\theta_{k}} f(\theta)d\theta

The exposure frequency is computed as follows:

.. math::
    :label: eq_ram_exp

    N_{ram} = P_{i}P_{k}S_{k}Q

Where :math:`S_{k}` is the length of the projected geometry of object :math:`j` on sublink :math:`i` and :math:`Q` the frequency of a passing
ship type. Each bin :math:`k` contains a value pair consisting of the projected length :math:`S_{k}` and the corresponding ram distance
:math:`D_{k}`. Subsequently, the :math:`D_{k}` is paired with the ram exposure value. The ram distance is used in evaluating the effectiveness
of the mitigation measure, if enabled.

The dimension of the ram exposure variable is:

.. math::
    :label: eq_ram_exp_dim

    N_{ram} = \frac{m}{s}

Exposure refers to the number of meters traversed per second, assuming ships depart from a link following a specified heading distribution
and collide with an object if no mitigation measures are taken.
To account for the probability of a ship departing the link, a causation factor is applied. This results in the calculation of the event
frequency. When mitigation measures are enabled, the collision frequency will be reduced compared to the event frequency.

Exposures with Shielding
~~~~~~~~~~~~~~~~~~~~~~~~

All ship types labeled as ‘Shielded’ must adhere to the procedures outlined in this section.

Bins
^^^^

TBD

Elevation Filter
^^^^^^^^^^^^^^^^

TBD

Projections
^^^^^^^^^^^

TBD

Exposures
^^^^^^^^^

TBD

Non-route Bound
^^^^^^^^^^^^^^^

TBD

AABB Filter
~~~~~~~~~~~

TBD

Polygon Filter
~~~~~~~~~~~~~~

TBD

Process Geometry
~~~~~~~~~~~~~~~~

TBD

Elevation Filter
~~~~~~~~~~~~~~~~

TBD

Exposures no Shielding
~~~~~~~~~~~~~~~~~~~~~~

TBD

Exposures with Shielding
~~~~~~~~~~~~~~~~~~~~~~~~

TBD