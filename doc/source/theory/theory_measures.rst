.. _theory_measures:

Measures
========

By combining the exposures and the associated causation factors, the number of ship-ship, drift and ram events can be calculated.
Measures can be applied to reduce the number of predicted accidents. Measures are divided into ship-ship measures and ship-object
measures.

All probabilities in this chapter represent failure probabilities,
unless stated otherwise.

Measures are applied to each individual exposure contribution :math:`N_k` (see :ref:`theory_traffic_object_general`).
If :math:`C_f` is the causation factor and if the product of all active measure failure probabilities is :math:`P`,
then the contribution of :math:`N_k` to the total collision frequency is :math:`P\,C_f\,N_k`.


Ship-Ship Measures
------------------

Presently, no ship-ship measures are implemented in SAMSON.

Ship-Object Measures
--------------------

Drift
^^^^^

Measures can be taken to prevent a collision between ship and object during a drift event. These measures reduce the probability
of a collision. The following drift measures exist within SAMSON:

1.  Engine repair measure
2.  Deploy an anchor
3.  Deploy an ERTV
4.  Minimum passing distance

.. _measure_engine_repair:

Engine repair function
"""""""""""""""""""""""

A drift event starts due to an engine failure. Depending on several factors, the time needed to repair the engine differs.
The probability that the engine is not repaired after :math:`t` seconds is described by the engine repair function:

.. math:: 
    :nowrap:
    
    \[
    P_{en}(t) = \begin{cases}
                  \begin{split}
                                               1 &\text{, for } t<900s \\
                    \frac{3600}{1.5(t-900)+3600} &\text{, for } t\geq 900s
                  \end{split}
                \end{cases} 
    \]              
            
This formula is presented in :cite:`Tak_2004` and is based on data from the Dutch Coastguard
about drifting ships in the Dutch part of the North Sea.

The engine-repair probability depends on the time available before the
drifting vessel reaches the threatened object. The time-to-collision :math:`t` is obtained from the drift distance and the
effective drift velocity.
The drift velocity depends on the ship’s characteristics and environmental factors such as wind, waves, and (tidal) currents.
The derivation of the general drift velocity is detailed in :ref:`ship_object_drift_velocity`.
If tidal currents are modelled, the effective drift velocity becomes
time dependent due to the varying tidal contribution.

The effective drift velocity per timestep can be used to determine the available repair time
and therefore directly influences the engine-repair probability.

.. _measure_anchoring:

Anchor deployment
"""""""""""""""""
An anchor can be deployed to prevent the ship from drifting in the event of engine failure.

.. list-table:: Probability of anchor failure by Beaufort scale
   :header-rows: 1
   :widths: 10 10

   * - Beaufort Class
     - :math:`P_{an}`
   * - 0
     - 0.010
   * - 1
     - 0.010
   * - 2
     - 0.010
   * - 3
     - 0.010
   * - 4
     - 0.035
   * - 5
     - 0.070
   * - 6
     - 0.126
   * - 7
     - 0.210
   * - 8
     - 0.350
   * - 9
     - 0.490
   * - 10
     - 0.630
   * - 11
     - 0.700
   * - 12
     - 1.000


.. _measure_ertv:

Emergency Response Towing Vessel
""""""""""""""""""""""""""""""""

An Emergency Response Towing Vessel (ERTV) can be deployed to assist a drifting ship
and thereby reduce the probability of a drift collision
The model implemented in SAMSON is based on the concepts outlined in :cite:`Ertv_2024`.

Multiple ERTVs can be modelled within a study area. Each ERTV is characterized by the following attributes:

- The dispatch time: the time between the start of the drift incident and the departure of the ERTV (:math:`T_0`)
- The location of the ERTV
- The calm-water speed of the ERTV (:math:`v_0`)
- The Beaufort wind-force range in which the ERTV is operational

Model description
'''''''''''''''''

Consider a vessel that starts drifting towards an object :math:`O` under a wind force of :math:`B` Beaufort. Let :math:`T_{drift}` denote the time required for the vessel to drift from its current position to object :math:`O`.

The ERTV is assumed to prevent the drift collision by establishing a towing connection before the drifting vessel reaches object :math:`O`.

For each potential drift collision, the model selects the available ERTV with the shortest distance to the threatened object :math:`O`. Let :math:`D_{ertv}` denote the distance between the selected ERTV and object :math:`O`.

The operational transit speed of the ERTV is assumed to decrease with increasing wind force. The speed at Beaufort scale :math:`B` is approximated by

.. math::

   v(B)=v_0\,f_{red}(B)

where :math:`v_0` is the calm-water speed of the ERTV and :math:`f_{red}(B)` is a wind-dependent speed reduction factor.

The reduction factor is defined as

.. math::

   f_{red}(B)=
   \begin{cases}
   1, & B < 5, \\
   1 - 0.01171875(B-4)^2, &  5 \leq B \leq 12.
   \end{cases}

The resulting values are shown below.

.. list-table:: Wind reduction factor by Beaufort scale
   :header-rows: 1
   :widths: 20 20

   * - Beaufort scale
     - Speed reduction factor (:math:`f_{red}`)
   * - 0–4
     - 1.00
   * - 5
     - 0.99
   * - 6
     - 0.95
   * - 7
     - 0.89
   * - 8
     - 0.81
   * - 9
     - 0.71
   * - 10
     - 0.58
   * - 11
     - 0.43
   * - 12
     - 0.25

Assuming that the ERTV can travel directly to object :math:`O`, the response time of the selected ERTV is given by

.. math::

   T_{ertv}
   =
   T_0 +
   \frac{D_{ertv}}
        {v_0\,f_{red}(B)}

where the first term represents the dispatch delay and the second term represents the travel time to the threatened object.

Probability of successful intervention
''''''''''''''''''''''''''''''''''''''''

The probability that the ERTV successfully prevents the drift collision is computed as

.. math::

   P_{ERTV}
   =
   \begin{cases}
   P_{conn}(B), & T_{ertv} < T_{drift}, \\
   0, & T_{ertv} \geq T_{drift}.
   \end{cases}

The connection probability :math:`P_{conn}(B)` represents the probability that the ERTV
successfully establishes a towing connection under wind force :math:`B`. These probabilities
can be based on expert judgement or historical data.

Model assumptions
''''''''''''''''''

The current implementation relies on the following simplifying assumptions:

- The ERTV travels in a straight line to the threatened object.
- The ERTV departs immediately after the dispatch time :math:`T_0`.
- Weather conditions remain constant during the intervention.
- Only a single ERTV is deployed for a given drift incident.
- A successful intervention requires the ERTV to arrive before the drifting vessel reaches object :math:`O`.
- The distance to the threatened object is used as a proxy for the intervention distance. The model does not explicitly simulate interception of the drifting vessel.

Ram
^^^

.. _measure_avoidance:

Avoidance function
""""""""""""""""""

A ram event occurs due to a navigational error. Not all navigational errors result in a collision. In most cases
the error is detected and acted upon. Nevertheless, a collision may still
occur when the available time and distance are insufficient to avoid the
object.

To account for this effect, SAMSON can apply an avoidance function.  The
probability that a ram event results in a collision decreases with
increasing ramming distance and depends on the ship length.

.. math::

    P_{av} = e^{-0.1\frac{d}{L}},

where:

* :math:`d` is the ramming distance [m];
* :math:`L` is the ship length [m].

When the distance between ship and object increases, the probability that the
object can be successfully avoided increases.

.. note::
    It can be observed that the avoidance function does not depend on the speed of the vessel. As a consequence,
    the ram collision frequency for ships that sail at a lower speed can be relatively high compared to ships
    sailing at a higher speed under otherwise identical conditions.

    Further research is required to develop and validate an avoidance
    model that incorporates both vessel manoeuvrability and speed.

.. _measure_passing_distance:

Minimum Passing Distance
^^^^^^^^^^^^^^^^^^^^^^^^

The engine repair function and the avoidance function require the distance
between drift/ram startpoint and the object to evaluate their effect.
It can happen that this distance is very small. In this case, the minimum passing distance measure can be used to
clip this distance to a minimum value (see :ref:`theory_model_parameters`).