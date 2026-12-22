.. _theory_exposures_shipobject:

Ship-Object
=====================

Introduction
------------

Ship-object exposure represents the amount of sailing distance from which an unintended course
deviation would result in contact with an object. The frequency of such deviations is accounted
for separately through the causation factor.
Multiplying exposure with the causation factor yields ship-object events.
The event frequency quantifies how often a ship has a unintended course deviation where it will hit the object
after a certain amount of time. Finally, the
collision frequency is obtained by applying measures, that define
under which conditions the vessel can avoid contact with the object.

Ship-object exposure is historically referred to as 'danger miles'.
Unlike ship-ship exposure, which is expressed as a frequency
(:math:`s^{-1}`), ship-object exposure has units of length per unit
time (:math:`m\,s^{-1}`). This unit should be interpreted as the number
of danger miles per second.
Two types of ship-object exposure are distinguished:

* Ram exposure
* Drift exposure

Ram exposure describes the frequency of collision opportunities caused by a **steering failure**. That is, ships that have an
unintended deviation from their intended sailing trajectory.

Drift exposure describes the frequency of collision opportunities caused by an **engine failure**.
That is, collisions by vessels that are not under control and drift under the influence of environmental conditions.

General methodology
-------------------

The ship-object exposure models are based on the same general
principle. At any point in time a vessel can deviate unintentionally
from its course. When this happens, it is assumed that the direction
of the vessel does not change. That is, the ship movement after the deviation
can be defined by a straight line. Exposure occurs when

#. A vessel deviates from its intended trajectory.
#. The resulting trajectory (straight line) intersects the object geometry.
#. The corresponding departure direction occurred with a non-zero probability.

For each object, the set of collision trajectories is determined from
the object geometry and the location of the traffic route. The
probability associated with these trajectories is subsequently used to
compute the corresponding exposure.

.. _theory_traffic_object_general:

Traffic-Object Interactions
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ship-object exposures are evaluated between traffic elements and objects.
Suppose that we have a traffic element (link or cell). For each combination
of traffic element and object, we can define an interval :math:`[\theta_0,\theta_1]`
with the property that for any direction :math:`\alpha \in [\theta_0,\theta_1]`,
there exists a probability that the ship hits the object when it starts moving
in direction :math:`\alpha`. The exposure frequency :math:`N_c` for a collision is

.. math::
    N_c = \int_{\theta_0}^{\theta_1} P_d(\theta)\, F_h(\theta)\, d\theta

Where

* :math:`P_d(\theta)` is the probability that a ship starts moving in direction :math:`\theta`
* :math:`F_h(\theta)` is the frequency with which a ship hits the object given direction :math:`\theta`

:math:`P_d` is model dependent: for ram exposure it models slight course deviations. This implies
that, :math:`P_d` depends on the orientation of the ship. For drift exposure it models the probability
that a ship starts drifting in a specified direction as result of an engine failure.

Because :math:`F_h` depends on the traffic element, two types of interactions are distinguished:

* Link-object interactions
* Cell-object interactions

Below, the approaches for both types of interactions is further detailed.

.. note::
    In contrast to previous SAMSON implementations, the interval of valid
    directions :math:`[\theta_0,\theta_1]` is constructed
    separately for each traffic element and object combination. This improves the
    representation of small exposure regions but causes the resulting
    discretization to depend on the underlying traffic element geometry.
    Most notably, if a link is split into two, the direction intervals change and
    may affect exposure. On top of that,the calculations are computationally more demanding.

.. _exposure_link_object:

Link-Object Interactions
^^^^^^^^^^^^^^^^^^^^^^^^

Link-object interactions represent exposures between link traffic and an object.
The position of a vessel on the link is described using the lateral
traffic distribution associated with the link. The sublink
discretization defined in :ref:`theory_traffic_discretization` is used to
evaluate exposure probabilities along the width of the traffic lane.
For each combination of sublink and object, the direction
interval :math:`B=[\theta_0,\theta_1]` defines a set of angles that result in a
collision. Suppose that :math:`B` is discretized with bins :math:`B_k=[\theta_{k,0},\theta_{k,1}]`.
The procedure is illustrated in :numref:`fig:ShipObjectLinkAngleBounds`.

.. _fig:ShipObjectLinkAngleBounds:
.. figure::
    ./images/ship-object-exposures/finding_the_angles.svg
    :alt: ship_object_link_angle_bounds
    :align: center

    Illustration of the procedure for deriving the direction interval for a combination of link and object.

For direction bin :math:`k` and sublink :math:`i`, let

* :math:`\alpha_k` denote the representative direction associated with the direction bin.
* :math:`P_d(\alpha_k)` denote the probability associated with the direction bin,
* :math:`S_k` denote the exposed length associated with the direction bin and sublink,
* :math:`Q` denote the passage frequency over the link.
* :math:`p_i` denote the probability of the sublink, such that :math:`p_i\,Q` is the passage frequency over the sublink.

We need to derive :math:`F_h(\alpha_k,i)`: the hit frequency for sublink :math:`i` given direction :math:`\alpha_k`.
In order to do this, we need to find the length :math:`S_k` of the link segment where direction
:math:`\alpha_k` results in hitting the object.

The procedure is illustrated in :numref:`fig:ShipObjectLinkSegments`.
The distances :math:`D_{0k}` and :math:`D_{1k}` between link segment and object
segment are used in :ref:`theory_measures` to reduce the hit frequency. They are
not relevant for calculating exposure, because exposure expresses the hit frequency
when no avoidance actions are undertaken.

.. _fig:ShipObjectLinkSegments:
.. figure::
    ./images/ship-object-exposures/link_object_rays.svg
    :alt: ship_object_link_segments
    :align: center

    Illustration of the procedure for deriving the length of segment :math:`S_k`
    given sublink, object and direction :math:`\alpha_k`.


The contribution of direction bin :math:`k` for sublink :math:`i` to the exposure equals

.. math::
   F_h(\alpha_k,i) = p_i Q S_k.

The total exposure frequency between link and object is obtained by summing over all direction
bins and all sublinks:

.. math::
   N_e = Q \sum_k\sum_i p_i P_d(\alpha_k) S_k.

The dimension of the ship-object exposure is

.. math::
   [N] = m\,s^{-1}.

.. _exposure_cell_object:

Cell-Object Interactions
^^^^^^^^^^^^^^^^^^^^^^^^

Cell-object interactions represent exposures between cell traffic and an object.

Unlike link traffic, cell traffic is uniformly distributed over the cell.
The point discretization defined in :ref:`theory_traffic_discretization` is used to
evaluate exposure frequencies.

Let :math:`i` be a subcell of cell :math:`C`.
Let the direction interval :math:`B=[\theta_{i0},\theta_{i1}]` define a set of angles that result in a
collision with the object from subcell :math:`i`.

For a subcell :math:`i`, let

* :math:`P_d(\theta)` denote the probability density function for the direction.
* :math:`\rho` denote the traffic density of the cell.
* :math:`u` denote the speed of the ship in the cell.
* :math:`A` denote the area of the cell.
* :math:`p_i` denote the fraction of the cell area represented by subcell :math:`i`. That is, :math:`p_i A` is the area of subcell :math:`i`

The distance :math:`S` travelled within the cell equals

.. math::

    S = \rho u p_i A .

This is the equivalent of :math:`S_k` in the link-object case. However,
as cells are discretized using points, each subcell has equal exposed
length. Therefore, the contribution of subcell :math:`i` to the exposure equals

.. math::
   N_k = \rho u p_i A \int_{\theta_{i0}}^{\theta_{i1}} P_d(\theta) \, d\theta.

The total exposure frequency is obtained by summing over all subcells:

.. math::
   N = \sum_i \rho u p_i A  \int_{\theta_{i0}}^{\theta_{i1}} P_d(\theta) \, d\theta
     =  \rho u A  \sum_i p_i \int_{\theta_{i0}}^{\theta_{i1}} P_d(\theta) \, d\theta

.. note::
    Presently, ship dimensions are not taken into account when calculating ship-object exposure. The calculated
    exposure frequencies belong to the centroid of the ship. In some cases, this results in an underestimation
    of the calculated exposure. In :ref:`guidance_ship_object_dimensions` is explained how exposure, event and collision
    frequencies including length/breadth of the ship can be obtained.

.. note::
    In practice, some objects might not be reachable from a certain traffic element, due to e.g. bathymetry.
    These shielding effects are currently not implemented, but SAMSON is designed such that this functionality
    can be added in the future.

Ram exposure
------------

Ram exposure describes the frequency of collision opportunities caused by a steering failure.
That is, ships that have an unintended deviation from their intended sailing trajectory.
Small steering failures are more likely than larger steering failures.
Therefore, it is natural to describe the probability of a deviation using a
normal distribution. The choice for parameters of this distribution are derived
from the previous SAMSON implementation, which considered a discrete probability distribution
for heading deviations. The fitted normal distribution, implemented in SAMSON, is shown in :numref:`fig:ShipObjectRamDis`.

.. _fig:ShipObjectRamDis:
.. figure::
    ./images/ship-object-exposures/ram_distribution.svg
    :alt: ship_object_ram_dis
    :align: center

    Normal distribution fit from legacy ram heading data

For each traffic element and object combination, the direction
discretization defined above determines the angular bins that
result in a collision. The steering failure function determines the
probability of each angular bin.

Drift exposure
--------------

Drift exposure describes the frequency of collision opportunities caused
by engine failures. That is, collisions by vessels that are no longer
under propulsion and drift under the influence of environmental
conditions.

Similar to ram exposure, the ship-object methodology requires a
probability distribution over the direction discretization defined for
each traffic element and object combination. For drift events, this
distribution cannot be specified directly. Instead, it must be derived
from a model that describes the drift behaviour of a disabled vessel
under the prevailing environmental conditions.

SAMSON currently implements a single drift model, referred to as the
SAMSON drift model. The model combines the effects of wind, waves,
currents and tide to determine both the drift direction and the drift
velocity. The resulting drift-direction probabilities are subsequently
used to evaluate the probability associated with each direction bin.

The following sections describe the SAMSON drift model and the
derivation of drift-direction probabilities.


SAMSON drift model
~~~~~~~~~~~~~~~~~~~
The SAMSON drift model combines three velocity contributions:

* Wind- and wave-induced drift velocity (:math:`v_{drag}`)
* Current velocity (:math:`v_{current}`)
* Tide-induced velocity (:math:`v_{tide}`)

The first two components determine the drift direction. The tidal
velocity subsequently modifies the drift speed along this direction.

The SAMSON drift calculation therefore proceeds in three steps:

#. Calculate the wind- and wave-induced drift velocity
   :math:`v_{drag}`.
#. Combine :math:`v_{drag}` and :math:`v_{current}` to determine the
   drift direction.
#. Project the tidal velocity onto the drift direction and add this
   contribution to obtain the effective drift velocity.

The resulting drift velocity can be written as

.. math::

   v_d   =   v_{drag}   +   v_{current}   +   v_{tide,\parallel}

where :math:`v_{tide,\parallel}` denotes the component of the tidal
velocity aligned with the drift direction.

The sections below describe how the individual velocity components are
determined.

.. note::

    In reality, tidal currents generally have a component perpendicular
    to the drift direction. As a result, a drifting vessel does not
    follow a perfectly straight trajectory and the drift direction
    gradually changes over time.

    Explicitly modelling this curved drift path would require the drift
    direction to be recalculated continuously throughout the drift,
    substantially increasing the complexity of the model.

    SAMSON therefore determines the drift direction from
    :math:`v_{drag}` and :math:`v_{current}` only, and subsequently adds
    the component of :math:`v_{tide}` aligned with that direction.
    This preserves the effect of tide on the drift speed while retaining
    a straight-line drift trajectory.

    Although this simplification may affect individual drift trajectories,
    its influence on the total collision frequency is expected to be relatively small.
    A curved trajectory may cause a vessel to reach an object from a starting position
    that would not result in a collision under the straight-line approximation. Conversely,
    other starting positions that would result in a collision under the approximation may
    no longer lead to a collision. When exposure is integrated over many possible starting
    positions, these differences may partly compensate, limiting their influence on the
    total collision frequency.


.. _ship_object_drift_velocity:


Wind and Wave Drift
^^^^^^^^^^^^^^^^^^^^^^

The wind and wave induced drift velocity concept is derived from :cite:`Remery_1973`.
During a drift event no propulsion forces act on the ship. The drag velocity is a result
of the equilibrium of the environmental forces acting on a ship
body. These forces originate from wind loads on the superstructure and wave drift
forces. It is assumed that

*   Wind and waves act in the same direction;
*   The drifting ship moves purely in the lateral direction exerted by wind and waves (one degree of freedom);
*   The wind direction and velocity are kept constant during the drift event;
*   A state of equilibrium of forces that work on the ship, ignoring mass effects.

Using these assumptions, we have the following equilibrium:

.. math::
    :label: eq_sso_sum_forces

    F_{w} + F_{s} - F_{drag} = 0

With:

.. math::
    :label: eq_sso_wind_force

    F_{w}=\frac{1}{2}\rho_{air}A_{l}C_{w}v_{w}^2


.. math::
    :label: eq_sso_wind_lat

    A_{l}=\left(H-T\right)L

.. math::
    :label: eq_sso_drift_force

    F_{s}=\frac{1}{16}\rho_{water}g{\zeta}^2LR^2

.. math::
    :label: eq_sso_current_force

    F_{drag}=\frac{1}{2}\rho_{water}TLC_{d}v_{d}^2

Solving for the drag velocity yields

.. math::
    :label: eq_sso_drift_vel

    v_{drag}=\sqrt{\frac{\rho_{air}}{\rho_{water}}\frac{A_{l}}{TL}\frac{C_{w}}{C_{d}}v_{w}^2+\frac{1}{8}\frac{{\zeta}^2g}{T}\frac{R^2}{C_{d}}}

The wave drift coefficient (:math:`R`) is based on empirical coefficients :cite:`Remery_1973` and applied for all ship types and classes.

.. math::
    :label: eq_sso_drift_R

    R = \begin{cases}
          \begin{split}
            -1.4736(kT)^3+2.4765(kT)^2-0.0315(kT) &\text{, for } kT\leq1 \\
                                                 1 &\text{, for } kT>1 \\
          \end{split}
        \end{cases}

For deep water the wave number (:math:`k`) is:

.. math::
    :label: eq_sso_wave_num

    k=\frac{(2\pi)^2}{T_{p}^2g}


The Remery model provides the magnitude of the wind-induced drift
velocity. To determine drift-direction probabilities, the resulting
velocity must be combined with the current contributions.

For a given drift direction, the corresponding environmental
conditions can be reconstructed using the vector model described
below. This ultimately determines the probability of each angular bin.

Current contribution
^^^^^^^^^^^^^^^^^^^^^^

The ambient current velocity is obtained directly from the hydrodynamic
input data. Both magnitude and direction are retained during the drift
calculation and are combined with the wind- and wave-induced drift
velocity to determine the drift direction.


Tidal contribution
^^^^^^^^^^^^^^^^^^^^^^

Tidal currents are represented as a sum of harmonic tidal velocity
constituents. The instantaneous tidal velocity is computed as

.. math::

   v_{tide}(t)   =   \sum_i   A_i   \cos(   \omega_i t+\phi_i   )

where

* :math:`A_i` is the velocity amplitude of the tidal constituent [m/s],
* :math:`\omega_i` is the constituent angular frequency [rad/s],
* :math:`\phi_i` is the constituent phase.

The tidal current direction is assumed fixed. For a drift direction :math:`\theta_d`
and tidal-current direction :math:`\theta_t`,
only the component acting in the drift direction contributes to the
effective drift velocity.

This projected tidal contribution is given by

.. math::

   v_{tide,\parallel}   =   v_{tide}(t)\cos(\theta_d-\theta_t).

The resulting effective drift speed becomes

.. math::

   v_d   =   |\mathbf{v}_{drag} + \mathbf{v}_{current}|   +   v_{tide,\parallel}.


SAMSON evaluates this expression numerically over a 24-hour simulation
period for multiple starting positions within the dominant tidal cycle.
The dominant tidal cycle is determined from the beat period of the two
largest tidal constituents.

.. note::
    Different drift incidents may occur at different phases of the tidal
    cycle. SAMSON therefore evaluates multiple starting positions within the
    dominant tidal cycle to account for this variability.