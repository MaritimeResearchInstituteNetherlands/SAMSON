.. _guidance_causation:

Calibration of Causation Factors
================================

Causation factors convert calculated exposure into event frequencies.
Their calibration requires historical accident or failure statistics
that are representative of the traffic and operating conditions
considered in the study.

The usual calibration approach differs between ship-ship and ship-object
interactions. Ship-ship causation factors are calibrated by comparing
modelled exposure with observed collision frequencies. For ship-object
interactions, drift causation factors can be estimated from observed
engine failures. Ram causation factors are more difficult to quantify,
as historical data on steering failures is limited. Therefore, an approach
is presented inferring the steering failure rate from historical ship-object
collisions.

The theoretical definitions of causation factors are described in
:ref:`theory_causation`.

Ship-Ship Causation Factors
---------------------------

The calibration of ship-ship causation factors requires a traffic
database representing an area for which historical ship-ship accident
statistics are available.
The traffic database should represent the traffic situation during
the observation period as closely as possible. This includes traffic
intensities, vessel categories, sailing speeds, lateral distributions
and the allocation of traffic to links and cells.

Using this traffic database, SAMSON calculates ship-ship exposure
frequencies for the reference situation.
The causation factors are subsequently determined by comparing the
calculated exposure with the observed collision frequencies.
For an aggregated group of interactions, the causation factor is

.. math::

    F_x = \frac{C_x}{N_x},

where:

* :math:`F_x` is the causation factor for group :math:`x` (e.g. all cargo vessels);
* :math:`C_x` is the observed collision frequency for that group;
* :math:`N_x` is the corresponding modelled exposure frequency.

The observed collision frequency and modelled exposure
must refer to the same traffic population, geographical area and
observation period.

Aggregation by Ship Type
~~~~~~~~~~~~~~~~~~~~~~~~

Ideally, causation factors would be calibrated separately for different
vessel categories, encounter types and operating conditions.

In practice, historical collision statistics are often too limited
to support such detailed calibration.

The current SAMSON implementation therefore uses causation factors
defined per struck ship category. The calculated exposure is aggregated
according to this classification, and the observed collision statistics
must be attributed consistently.

For ship category :math:`i`, the causation factor becomes

.. math::

    F(i) = \frac{C(i)}{N(i)},

where :math:`C(i)` is the observed frequency of collisions in which
a vessel of category :math:`i` is struck, and :math:`N(i)` is the
corresponding exposure frequency.

Historical accident databases do not always contain sufficient
information to identify the striking and struck vessels. In such
cases, additional assumptions may be required to allocate observed
collisions to the relevant vessel categories.
Care must be taken to avoid double-counting collisions when
aggregating accident statistics.

Ship-Object Causation Factors
-----------------------------

SAMSON distinguishes between drift and ram models in ship-object
exposure calculations.

Both causation factors represent the occurrence rate of an initiating
failure per unit travelled distance.

Drift Causation Factors
~~~~~~~~~~~~~~~~~~~~~~~

Drift events are initiated by failures that cause vessels to lose
propulsion or otherwise become unable to maintain their intended
course and start drifting due to environmental forces.

The drift causation factor can be estimated by relating the number
of relevant drifting incidents to the total distance travelled by
the corresponding vessel population.

.. math::

    F_{\mathrm{drift},i}
    =
    \frac{n_{\mathrm{drift},i}}{D_i},

where:

* :math:`F_{\mathrm{drift},i}` is the drift causation factor for
  ship category :math:`i` [1/m];
* :math:`n_{\mathrm{drift},i}` is the number of observed drifting
  incidents for that category;
* :math:`D_i` is the total distance travelled by vessels of that
  category during the observation period [m].

An initiating failure does not
necessarily lead to a collision, since the vessel may recover
propulsion or drift away from nearby objects.
The causation factor describes the occurrence of the initiating
failure. The subsequent probability of reaching an object is
accounted for by the ship-object exposure model, while the effects
of configured mitigation measures are considered separately.

Depending on the number of available observations, drift
causation factors can be estimated for individual ship categories
or groups of ship categories.

Ram Causation Factors
~~~~~~~~~~~~~~~~~~~~~

Ram events are associated with failures that cause vessels to
deviate unintentionally from their intended course.

Data describing the occurrence of relevant steering
failures is difficult to obtain compared to engine failures. An alternative approach is
therefore to calibrate ram causation factors against observed
ship-object collision frequencies.

This approach requires a representative historical traffic database,
a corresponding definition of the objects within the study area,
and historical statistics of ship-object collisions.
In order to achieve this, the ram causation factors should be set to :math:`1`.
Given calibrated drift causation factors,
the number of drift collisions :math:`C_{drift}` can be determined.
If the total number of
ship-object collisions in the study area and observation period is :math:`C_{tot}`, the number of
ram collisions can be estimated as

.. math::

    C_{\mathrm{ram,target}}
    =
    C_{\mathrm{tot}}
    -
    C_{\mathrm{drift}}.

The ram causation factors can subsequently be adjusted to reproduce
this target frequency.

This approach assumes that the observed collisions can be
represented by the drift and ram models of SAMSON.

Representativeness and Uncertainty
----------------------------------

Causation factors derived from historical observations are subject
to uncertainty.
Important sources of uncertainty include:

* Limited numbers of observed accidents or failures.
* Incomplete or inconsistent incident reporting.
* Differences between historical and modelled traffic situations.
* Uncertainty in the calculated exposure frequencies.
* Changes of causation factors over time.

Consequently, calibrated causation factors should be handled with care.

The modeller should assess whether the calibrated causation factors are
representative of the study conditions and consider the associated uncertainty
when interpreting the calculated collision frequencies.

Generally, causation factors are calibrated once for a reference situation.
It is often implicitly assumed that the same causation factors are applicable to
other traffic scenarios. However, each time it should be assessed if the causation factors
remain sufficiently representative to this newly modelled situation.

Although uncertainty in causation factors affects absolute collision frequencies, relative
differences between scenarios are less sensitive to this uncertainty, when the same causation
factors are reused. This is particularly true when the relative contributions of the different
exposure categories remain similar between scenarios.
