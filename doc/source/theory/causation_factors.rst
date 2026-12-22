.. _theory_causation:

Causation Factors
=================

Exposure models quantify the frequency of collision opportunities. Not every exposure develops into an accident.
A causation factor represents the probability that an exposure results in an accident event.

Causation factors convert exposure into event frequencies. In theory, causation factors can depend on
parameters such as vessel characteristics, vessel behaviour, encounter type and environmental conditions.
Presently, causation factors are only a function of vessel type.

The calibration of causation factors is discussed in :ref:`guidance_causation`.

Ship-Ship Causation Factors
---------------------------

The ship-ship exposure models presented in the previous sections yield exposure: the number of times per unit time that
the physical bodies of two ships overlap if they would not take evasive action.
In reality, navigators continuously adjust the course and speed of their
vessels to avoid collisions. Consequently, only a fraction of the
computed exposures result in an actual accident. This reduction is
represented by the causation factor, which links the exposure frequency
to the expected accident frequency.

Suppose that the number of collision events in the area per unit time is known.
In the most general formulation, the causation factor (:math:`F`) is defined as

.. math::
    :label: eq_CF_1

    F_a^b(i\to j)    =    \frac{E_a^b(i \to j)}         {N_a^b(i \to j)}

where:

*   :math:`i` is the striking ship type,
*   :math:`j` is the struck ship type,
*   :math:`a` is the type of traffic interaction (link-link, link-cell, cell-cell, cell-link)
*   :math:`b` is the type of encounter (overtaking, crossing or head-on)
*   :math:`N_a^b(i\to j)` is the exposure for ship :math:`i` striking ship :math:`j` with interaction type :math:`a` and encounter type :math:`b`,
*   :math:`E_a^b(i \to j)` is the number of collision events.

Given exposure and causation factors, the corresponding event frequency can be calculated as

.. math::
    :label: eq_CF_2

    E_a^b(i\to j)    =    F_a^b(i\to j) N_a^b(i\to j)

A dimensional analysis of the causation factor yields:

.. math::

    \frac{
        \frac{\text{events}}{\text{time}}
    }{
        \frac{\text{exposures}}{\text{time}}
    }

which simplifies to:

.. math::

    \frac{\text{events}}
         {\text{exposures}}

The causation factor may therefore be interpreted as the probability that an exposure develops into an accident event.

Aggregated Causation Factors
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In practice, accident statistics are often insufficient to determine causation factors for every individual combination of encounter category, encounter type and ship type.

Let :math:`G` denote the set of all exposure categories and let this set be partitioned into :math:`X` disjoint groups:

.. math::
    :label: eq_CF_3

    G
    =
    \bigcup_{x=1}^{X} G_x

The exposure frequency of group :math:`x` is defined as:

.. math::
    :label: eq_CF_4

    N_x
    =
    \sum_{(a,b,i\to j)\in G_x}
    N_a^b(i\to j)

The causation factor for group :math:`x` is then:

.. math::
    :label: eq_CF_5

    F_x
    =
    \frac{E_x}{N_x}

where :math:`E_x` is the observed event frequency for the group.

The corresponding event frequency is obtained through:

.. math::
    :label: eq_CF_6

    E_x
    =
    F_x N_x

This formulation allows causation factors to be derived for aggregated groups when detailed accident statistics are unavailable.


Current SAMSON Implementation
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The aggregation framework described above allows causation factors to be defined at different levels
of detail. The current SAMSON implementation adopts a ship-type specific aggregation: For each struck
ship type :math:`j`, a single causation factor is defined:

.. math::

    F(j)

It follows that we the event frequency for ship type :math:`j` is

.. math::
    E(j) = F(j)N(j)

This formulation is a special case of the general causation framework, where it is assumed that the causation factor
does not depend on striking ship or encounter type.

Ship-Object Causation Factors
-----------------------------

Ship-object exposure describes the frequency of collision opportunities with an object caused by
an unintentional course deviation. Unlike ship-ship exposure, ship-object exposure has units of length
per unit time. The causation factor quantifies the occurrence rate that an unintended course deviation occurs
per :math:`m`. Consequently, the ship-object event frequency is

.. math::
    :label: eq_CF_7

    E_o    =    F_o N_o

where:

* :math:`N_o` is the ship-object exposure;
* :math:`F_o` is the ship-object causation factor.

Not every ship-object event may result in a collision, as a collision may be prevented by the application
of mitigating measures (see :ref:`theory_measures`).

The ship-object causation factor has dimensions:

.. math::

    \frac{\text{events}}
         {\text{distance travelled}}

and is interpreted as the occurrence rate of a drift or ram event per :math:`m`.