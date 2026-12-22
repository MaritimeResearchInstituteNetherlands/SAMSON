.. _theory_exposures_shipship:

Ship-Ship
===================

A ship-ship exposure represents the expected frequency of collisions between
two ships under the assumption that neither vessel
undertakes evasive action.

In SAMSON, ships are represented by rectangular
geometries with representative lengths, beams, speeds and headings.
The vessel dimensions are assumed constant during an encounter and the
vessels are assumed to move at constant speed along straight trajectories.

An exposure occurs when the geometries of two ships overlap. Rather
than simulating individual ship trajectories, SAMSON determines the
expected frequency of such overlaps from aggregated traffic
characteristics such as traffic intensities, traffic densities,
lateral traffic distributions, vessel dimensions and representative
speeds.

The resulting exposure represents the expected number of
potential collisions per unit time. Multiplying the exposure
by the observation period yields the expected exposure count during that period.

The SAMSON ship-ship model is based on the method proposed by Pedersen in :cite:`Pedersen_1995`.


Nomenclature
------------

The subscripts :math:`i` and :math:`j` refer to the two ships involved
in the interaction. The notation :math:`\vec{u_i}` is used for velocity vectors,
:math:`u_i` is used to denote the magnitude of the velocity vector.

.. list-table:: Symbols used in the exposure model
   :header-rows: 1
   :widths: 15 60 25

   * - Symbol
     - Meaning
     - Unit

   * - :math:`b`
     - Ship beam
     - :math:`\mathrm{m}`

   * - :math:`l`
     - Ship length
     - :math:`\mathrm{m}`

   * - :math:`u`
     - Ship speed
     - :math:`\mathrm{m\,s^{-1}}`

   * - :math:`Q`
     - Traffic flow rate over the link
     - :math:`\mathrm{ships\,s^{-1}}`

   * - :math:`A`
     - Area of the cell
     - :math:`\mathrm{m^2}`

   * - :math:`L`
     - Length of the link
     - :math:`\mathrm{m}`

   * - :math:`\rho`
     - Average traffic density within the cell
     - :math:`\mathrm{ships\,m^{-2}}`

   * - :math:`\mu`
     - Mean lateral position of ships on the link
     - :math:`\mathrm{m}`

   * - :math:`\sigma`
     - Standard deviation of the lateral position distribution
     - :math:`\mathrm{m}`

   * - :math:`\theta`
     - Smallest angular separation between :math:`u_i` and :math:`u_j`
     - :math:`\mathrm{rad}`

   * - :math:`b_{ij}`
     - Average beam of ships :math:`i` and :math:`j`
     - :math:`\mathrm{m}`

   * - :math:`u_{ij}`
     - Magnitude of the relative velocity of ships :math:`i` and :math:`j`
     - :math:`\mathrm{m\,s^{-1}}`

   * - :math:`D_{ij}`
     - Effective collision width of ships :math:`i` and :math:`j`
     - :math:`\mathrm{m}`

   * - :math:`P_{ij}`
     - Probability that ships :math:`i` and :math:`j` overlap laterally
     - :math:`-`

   * - :math:`N_{ij}`
     - Exposure per unit time
     - :math:`\mathrm{s^{-1}}`

Fundamentals
------------

All ship-ship exposure models implemented in SAMSON are based on a
relative-motion formulation. Rather than considering the motion of two
ships simultaneously, the encounter is analysed in a reference frame
moving with one of the vessels. In this reference frame, one ship is
stationary while the second ship moves with a relative velocity
:math:`u_{ij}`. Let :math:`\theta` denote the smallest angular separation (:math:`\theta in [0,\pi]`) between the
headings of the velocity vectors :math:`u_i` and :math:`u_j` of
ships :math:`i` and :math:`j`. Then the relative velocity can be written as

.. math::
    u_{ij} = \sqrt{u_i^2 + u_j^2 - 2u_i u_j \cos(\theta) }

A collision occurs whenever the centre point of the
moving ship passes through a collision region surrounding the stationary
ship. The collision region forms a collision cross section around the
stationary ship. The width of this cross section measured
perpendicular to the relative velocity vector is referred to as the
effective collision width :math:`D_{ij}`.

Consequently, ship-ship exposure depends primarily on two quantities:

* the relative velocity :math:`u_{ij}`;
* the effective collision width :math:`D_{ij}`.

The product

.. math::

    u_{ij} D_{ij}

represents the area swept by the collision cross section per unit time.
Consequently, it can be interpreted as the rate at which a single ship
sweeps out potential collision opportunities. All ship-ship exposure models
implemented in SAMSON can be interpreted as combinations of traffic densities
and the swept collision area :math:`u_{ij}D_{ij}`.

.. note::

    The representative ship speeds :math:`u_i` and :math:`u_j` must
    be strictly positive:

    .. math::

        u_i > 0, \qquad u_j > 0.

    Zero speeds are not supported by the ship-ship exposure models.

Effective collision width
~~~~~~~~~~~~~~~~~~~~~~~~~

The effective collision width can be interpreted as the apparent width
of both vessels when viewed perpendicular to the relative velocity
vector. It is obtained by projecting the ship geometries onto a direction
perpendicular to their relative motion.

.. figure:: ./images/ship-ship-exposures/striking_struck_case2.svg
   :name: fig:StrikingStruckCaseEC
   :align: center

   Construction of the effective collision width for a crossing
   encounter. The effective collision width is measured
   perpendicular to the relative velocity vector.

As illustrated in the figure, the effective collision width consists
of contributions resulting from the projected ship lengths and ship
beams. The total effective collision width can be determined as

.. math::

    D_{ij}
    =
    l_j \frac{u_i \sin\theta}{u_{ij}}
    +
    b_j \sqrt{
        1 -
        \left(
            \frac{u_i \sin\theta}{u_{ij}}
        \right)^2
    }
    +
    l_i \frac{u_j \sin\theta}{u_{ij}}
    +
    b_i \sqrt{
        1 -
        \left(
            \frac{u_j \sin\theta}{u_{ij}}
        \right)^2
    },

with :math:`\theta \in [0,\pi]`.
A more detailed derivation of :math:`D_{ij}` can be found in :ref:`detailed_collision_width`.
For overtaking and head-on situations
(:math:`\theta = 0` or :math:`\theta=\pi`), the projected length
contributions vanish and the effective collision width reduces to

.. math::

    D_{ij}=b_i+b_j.

For crossing encounters, projected ship lengths contribute to the
effective collision width, causing :math:`D_{ij}` to depend on the
encounter angle.

.. note::

    The expression for :math:`D_{ij}` assumes a
    nonzero relative velocity. The case when both vessels have identical
    velocity vectors, is handled separately in SAMSON. In this case,
    no collision are created due to relative motion.

.. note::

    The quantity :math:`D_{ij}` is referred to as the *effective
    collision width*. It represents the width of the collision cross
    section measured perpendicular to the relative velocity vector.
    In the original methodology of Pedersen :cite:`Pedersen_1995`,
    this quantity is commonly referred to as the *apparent collision
    diameter*. The term *effective collision width* is used in SAMSON
    because the quantity does not represent a physical ship diameter,
    but rather an encounter-dependent collision cross section.

.. _theory_striking_struck:

Striking-vessel attribution
~~~~~~~~~~~~~~~~~~~~~~~~~~~

The effective collision width :math:`D_{ij}` determines the total
ship-ship exposure, but does not distinguish which vessel acts as
the striking vessel and which vessel is struck. This information can
be relevant for determining consequences of a collision.

In SAMSON, a geometric attribution
method is introduced that can be applied consistently across
crossing, head-on and overtaking encounters.

The effective collision width is decomposed into two contributions:

.. math::

    \displaystyle
    D_{ij} = D_{i\to j} + D_{j\to i},

where, :math:`D_{i\to j}` represents the width associated with ship :math:`i`
striking ship :math:`j` and similarly for :math:`D_{j\to i}` (see :numref:`fig:StrikingStruckCaseEC`).
The corresponding conditional probabilities are

.. math::

    P(i \rightarrow j)  &=  \frac{D_{i\to j}}{D_{ij}},\\
    P(j \rightarrow i)  &=  \frac{D_{j\to i}}{D_{ij}}.

The attribution is based on which vessel's beam first comes into contact with the other vessel.
Four geometric cases are
distinguished, depending on the relative motion of the vessels.
The detailed geometric derivation and attribution rules are
presented in :ref:`striking_vessel_details`.

Ship-ship models in SAMSON
--------------------------

SAMSON selects the ship-ship exposure model based on the interacting
traffic elements.
Various ship-ship exposure models are implemented in SAMSON based on
the interaction between the different traffic elements, see :numref:`tab:exposure_types`.

.. _tab:exposure_types:

.. table:: Ship-ship interactions modelled in SAMSON.

    +----------------------+-----------------------------------------+
    | Interaction          | Model                                   |
    +======================+=========================================+
    | Link                 | :ref:`Overtaking <overtaking_exposure>` |
    +----------------------+-----------------------------------------+
    | Link - Link opposite | :ref:`Head-On <headon_exposure>`        |
    +----------------------+-----------------------------------------+
    | Link - Link crossing | :ref:`Crossing <crossing_exposure>`     |
    +----------------------+-----------------------------------------+
    | Cell - Cell          | :ref:`Cell <cell_exposure>`             |
    +----------------------+-----------------------------------------+
    | Link - Cell          | :ref:`Link-Cell <linkcell_exposure>`    |
    +----------------------+-----------------------------------------+

.. note::
    One of the core assumptions in the ship-ship exposure models is that modelled traffic
    streams are independent of each other and that vessel passages are independent of each other.
    For merchant vessels in open waters, this assumption is generally true. However, in situations
    where traffic is strongly concentrated in particular time intervals, the exposure models cannot
    represent temporal correlations between traffic streams.


Link-Based Exposure Models
--------------------------

The link-based model considers interactions between ships :math:`i` and :math:`j` sailing on two directed links.
A directed link is defined by a start waypoint and an end waypoint.
Three interaction types are distinguished:

* Overtaking interactions
* Head-on interactions
* Crossing interactions

An overtaking interaction may occur when both ships sail on the same link.
A crossing interaction may occur when two ships sail on links that share the same end waypoint.
A head-on interaction may occur when two ships sail on links that share the same pair of
waypoints but have opposite directions.

.. note::
    If you would define two links, :math:`L_1\,,L_2`, both defined from waypoint :math:`A` to waypoint :math:`B`, then
    a ship sailing on :math:`L_1` and a ship sailing on :math:`L_2` will not generate overtaking exposure, because
    they are not sailing on the same link.

.. _overtaking_exposure:

Overtaking Exposure Model
~~~~~~~~~~~~~~~~~~~~~~~~~

The overtaking model considers interactions between ships sailing
on the same link. The model is conceptually composed of two parts:

#. The encounter frequency, which determines how often one ship
   overtakes another.

#. The overlap probability, which determines how often an encounter
   results in an exposure.

The exposure is obtained by multiplying both terms.

Consider ship types :math:`i` and :math:`j` with passage frequencies
:math:`Q_i` and :math:`Q_j`, representative speeds :math:`u_i` and
:math:`u_j`, and widths :math:`b_i` and :math:`b_j`.

Encounter frequency
^^^^^^^^^^^^^^^^^^^
In overtaking situations, the encounter angle between both ships is :math:`\theta=0`.
Substituting this angle into the general formula, the relative velocity between both ships
reduces to

.. math::
    u_{ij} = |u_i-u_j|.

For a traffic intensity :math:`Q_i`, the expected number of ships of
type :math:`i` present per unit length equals

.. math::
    \frac{Q_i}{u_i}

Likewise, the expected number of ships of type :math:`j` present per
unit length equals

.. math::
    \frac{Q_j}{u_j}

The expected overtaking rate per unit length of link is obtained from
the relative velocity and the expected ship densities:

.. math::
    \frac{Q_i Q_j}{u_i u_j}u_{ij}

For a link of length :math:`L`, the overtaking frequency becomes

.. math::
    L \frac{Q_i Q_j}{u_i u_j}u_{ij}

.. _overtaking_overlap_probability:

Overlap probability
^^^^^^^^^^^^^^^^^^^

An encounter does not necessarily result in an exposure. An exposure is
only counted when the lateral separation between the ship centre lines is
sufficiently small for the ship geometries to overlap.

Define

.. math::
    b_{ij} = \frac{b_i+b_j}{2}

The quantity :math:`b_{ij}` represents the maximum lateral separation
between the ship centre lines for which the rectangular ship
geometries overlap.

The overlap probability :math:`P_{ij}` is the probability that the
lateral separation between both ships is smaller than
:math:`b_{ij}`.

Let :math:`f_i` and :math:`f_j` denote the lateral positions of
ships :math:`i` and :math:`j`, respectively. The lateral separation is
then given by

.. math::

    d = f_i - f_j.

:math:`f_i` and :math:`f_j` are normally distributed with parameters :math:`(\mu_i,\sigma_i)` and
:math:`(\mu_j,\sigma_j)`. Since the sum of two independent normally distributed random variables
is itself normally distributed, :math:`d=f_i + (-f_j)` is also normally distributed with parameters

.. math::
    \mu_{ij} = \mu_i - \mu_j,  \sigma_{ij}    =    \sqrt{\sigma_i^2+\sigma_j^2}.

The overlap probability is therefore

.. math::
    P_{ij}=\Theta(b_{ij},\mu_{ij},\sigma_{ij})-\Theta(-b_{ij},\mu_{ij},\sigma_{ij}),

where :math:`\Theta` denotes the cumulative normal distribution function of a normal distribution
with parameters :math:`(\mu_{ij},\sigma_{ij})`.

Exposure
^^^^^^^^^^^^^^^^^^
Finally, the overtaking exposure for ships :math:`i` and :math:`j` equals

.. math::
    N_{ij} = L P_{ij} \frac{Q_i Q_j}{u_i u_j}u_{ij}.

The exposure is proportional to the density of both ship types
and to their relative velocity. A higher traffic density increases the
number of opportunities for overtaking, whereas a higher relative
velocity increases the frequency at which those opportunities occur.

The dimensions of the exposure are

.. math::
    [L][Q]^2[u]^{-1}=s^{-1}

which corresponds to an expected number of encounters per unit time.

In overtaking situations, the struck ship is the vessel with the
lowest speed. All exposure is assigned to this ship, adhering
to the definition in :ref:`theory_striking_struck`.

.. note::

    In SAMSON, overtaking exposure is only calculated for ships sailing on the same link.
    Therefore, it is internally categorized as a link model. For head-on and crossing exposure,
    two links are involved. So these models are categorized as link-link models.

.. _headon_exposure:

Head-on Exposure Model
~~~~~~~~~~~~~~~~~~~~~~

The derivation of the head-on exposure is similar to the overtaking
exposure. There are only slight differences to the relative velocity and the
computation of the overlap probability, due to the fact that the encounter angle
:math:`\theta=\pi` instead of :math:`0`.
In this case, the relative velocity between both ships becomes

.. math::
    u_{ij} = u_i + u_j

Unlike the overtaking model, the ships are sailing on oppositely directed
links. According to the sign convention of the lateral coordinate
system, positive offsets are located on the left-hand side of a link.
Consequently, opposite directions on the same physical link have
opposite lateral axes.

Following the methodology described in :ref:`overtaking_exposure`, the lateral
separation between both ships equals

.. math::

    d = f_i + f_j.

Therefore, the mean of the corresponding normal distribution becomes

.. math::

    \mu_{ij} = \mu_i + \mu_j,

while the standard deviation remains unchanged:

.. math::

    \sigma_{ij} = \sqrt{\sigma_i^2 + \sigma_j^2}.

The overlap probability :math:`P_{ij}` is then computed according to the
procedure described in :ref:`overtaking_overlap_probability`.
The resulting head-on exposure becomes

.. math::
    N_{ij}    =    L P_{ij}    \frac{Q_iQ_j}{u_i u_j}    (u_i+u_j)

In head-on situations, neither ship overtakes the other. Therefore, exposure is
distributed equally over both vessels, adhering to the definition in :ref:`theory_striking_struck`.

.. _crossing_exposure:

Crossing Exposure Model
~~~~~~~~~~~~~~~~~~~~~~~

For crossing exposures, ships sail on different links that intersect at
an angle :math:`\theta`. An important property of the crossing model is that
the resulting exposure frequency is independent of the lateral traffic
distributions. Although the distributions determine where encounters occur
within the meeting area, integration over the complete meeting area removes
their influence on the exposure frequency.

In SAMSON, crossing exposure is evaluated for pairs of links that share
a common end waypoint.

Exposure
^^^^^^^^

Encounters between ships travelling on two different links can only occur
within their common meeting area, which forms a parallelogram (see :numref:`fig:CrossingTrafficLanes`). To determine
the exposure, the traffic streams are decomposed into infinitesimal lanes.
For link :math:`i`, a lane of width :math:`du` is located at a lateral
offset :math:`u` from the link centre line. Likewise, for link :math:`j`,
a lane of width :math:`dv` is located at offset :math:`v`.

.. figure::
    ./images/ship-ship-exposures/crossing_traffic_lanes.svg
    :name: fig:CrossingTrafficLanes
    :alt: crossing_traffic_lanes
    :align: center

    Visualization of the crossing traffic links.

The average traffic density in each lane is described by the lateral
distribution functions :math:`f_i(u)` and :math:`f_j(v)`. For a traffic
intensity :math:`Q_i`, the expected number of ships of type :math:`i`
present per unit length in a lane at offset :math:`u` equals

.. math::
   \frac{Q_i f_i(u)}{u_i},

where :math:`u_i` is the average ship speed on link :math:`i`.
Similarly, the expected number of ships of type :math:`j` present per
unit length equals

.. math::
   \frac{Q_j f_j(v)}{u_j}.

Let :math:`f_i^*(x,y)` and :math:`f_j^*(x,y)` denote the corresponding
density functions expressed in the global coordinate system. The exposure
between ships of types :math:`i` and :math:`j` is then

.. math::
   N_{ij} = \iint \frac{Q_i f_i^* (x,y)}{u_i} \frac{Q_j f_j^*(x,y)}{u_j} u_{ij} D_{ij}  \, dx \, dy,

where :math:`u_{ij}` is the relative encounter speed and :math:`D_{ij}`
is the effective collision width.

Transforming from the global coordinates :math:`(x,y)` to the local link
coordinates :math:`(u,v)` yields

.. math::
   dx\,dy =   \frac{du\,dv}{\sin\theta},

where :math:`\theta` is the crossing angle between the two links.
Substituting gives

.. math::
   N_{ij} =   \frac{Q_i Q_j}{u_i u_j} u_{ij} D_{ij} \iint f_i(u)\,f_j(v)  \frac{\, du \, dv}{\sin\theta}.

Since :math:`f_i` and :math:`f_j` are independent probability density
functions,

.. math::

   \int f_i(u)\,du = 1,
   \qquad
   \int f_j(v)\,dv = 1,

it follows that

.. math::

   N_{ij} = \frac{1}{\sin\theta}\frac{Q_i Q_j}{u_i u_j} u_{ij} D_{ij}.

The crossing exposure corresponds to the combined
frequency of both striking-vessel scenarios.

The exposure for ship :math:`i` striking ship :math:`j`
becomes

.. math::
    N_{i\rightarrow j} =  P(i\rightarrow j) N_{ij}

and similarly

.. math::
    N_{j\rightarrow i}    =    P(j\rightarrow i) N_{ij}.

The distinction between the two striking-vessel scenarios is important
because the collision consequences generally depend on which vessel acts
as the striking vessel and which vessel is struck.

As :math:`\theta` approaches :math:`0` or :math:`\pi`, the
meeting area becomes increasingly elongated. Mathematically, the meeting area scales with
:math:`1/\sin(\theta)` and therefore becomes unbounded as
:math:`\theta` approaches :math:`0` or :math:`\pi`. In these situations, the
assumption that the overlap of the traffic flows is a parallelogram is
not valid anymore. Instead, the traffic streams behave more like parallel traffic flows,
corresponding to the overtaking/head-on models.
Consequently, the crossing model is only applied within a predefined
range of crossing angles. In SAMSON, crossing exposure is evaluated for
angles between :math:`\frac{1}{18}\pi` and :math:`\frac{17}{18}\pi`
(Between :math:`10^\circ` and :math:`170^\circ`).

.. note::
    The crossing formulation is valid only for sufficiently large crossing angles.
    A unified formulation that converges continuously to the head-on and overtaking
    models has not yet been implemented in SAMSON.

.. _cell_exposure:

Cell Exposure Model
-------------------

The cell model considers interactions of ships :math:`i` and :math:`j` modelled in the same cell :math:`C`.
Let :math:`\theta` denote the angle between the directions of movement
of ships :math:`i` and :math:`j`.

Unlike the link-based models, a single exposure equation can be used for
all interaction angles in a cell. The distinction between crossing,
head-on and overtaking interactions only affects the relative velocity
and effective collision width.

Exposure
~~~~~~~~

Let :math:`\rho_i` and :math:`\rho_j` denote the average traffic densities of the two ship types.
Assuming uniform traffic densities within the cell, the exposure becomes

.. math::

    N_{ij} =\iint \rho_i\rho_j u_{ij}D_{ij}dA = \rho_i\rho_j u_{ij}D_{ij}A.

The attribution for striking and struck vessels is

.. math::
    N_{i\rightarrow j}  =  P(i\rightarrow j)N_{ij}, \qquad    N_{j\rightarrow i} =  P(j\rightarrow i)N_{ij}.

Unlike the link-link crossing model, no geometric correction factor
depending on :math:`\theta` appears in the exposure equation. The
interaction area of the cell is independent of the encounter angle,
whereas the interaction area of two crossing links depends on the
crossing geometry.

The above formulation assumes that the cell is embedded in a continuous
traffic-density field. The boundaries of an individual cell do not
represent physical barriers; encounters occurring close to a cell
boundary may involve vessels located in neighbouring cells.

When deriving exposure from a finite cell, a boundary correction term
appears because part of the collision region may extend outside the
cell. The exposure density

.. math::

    \rho_i \rho_j u_{ij} D_{ij}

should therefore be interpreted as a local property of the continuous
traffic field rather than a property of an isolated cell.

Exposure for isotropic heading distributions
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The above formulation is valid for any encounter angle :math:`\theta`. In some applications however,
vessel headings within a cell may be approximately uniformly distributed over all directions.

Assuming that vessel headings :math:`\psi_i` and :math:`\psi_j` are
independent and uniformly distributed on :math:`[0,2\pi)`, the encounter
angle

.. math::

    \theta = \min\left(|\psi_i-\psi_j|, 2\pi-|\psi_i-\psi_j| \right).

is uniformly distributed on :math:`[0,\pi)`. The exposure is then obtained by integrating over :math:`\theta`:

.. math::
    N_{ij} = \rho_i\rho_j A \frac{1}{\pi} \int_0^\pi u_{ij}(\theta)D_{ij}(\theta)\, d\theta

Consistency with head-on and overtaking exposure
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The exposure model for cell interaction has a simpler geometric formulation than for links
as cells do not have the complexity of normal lateral distributions.
It can be shown that the general cell-exposure
formulation reduces exactly to the classical head-on and overtaking
exposure models.

Consider a rectangular cell with length :math:`L` and width :math:`w`, such that the cell
area is

.. math::
    A=wL

Suppose that ships :math:`i` and :math:`j` travel in opposite directions along the length of the cell.

The relation between density, speed and passage frequency is

.. math::
    Q = \rho u w

The lateral positions of the two ships :math:`f_i` and :math:`f_j` are assumed to be uniformly distributed
over the width of the cell (:math:`f_i,f_j \sim U(0,w)`).
The overlap probability is defined as the probability
that the lateral separation distance between :math:`f_i` and :math:`f_j` is smaller than :math:`b_{ij}`.

.. math::
    P_{ij} = P(|f_i-f_j|<b_{ij})

Because :math:`f_i` and :math:`f_j` are independent and uniformly distributed on :math:`[0,w]`,
their joint density is uniform on the square :math:`[0,w]^2`. The overlap probability is therefore
equal to the fraction of the square satisfying :math:`|f_i-f_j|<b_{ij}`, shown as the blue region
in :numref:`fig:OverlapProbabilityCell`.


.. figure::
    ./images/ship-ship-exposures/overlap_probability_cell.svg
    :name: fig:OverlapProbabilityCell
    :alt: overlap_probability_cell
    :align: center

    Visualization of the joint distribution of :math:`f_i` and :math:`f_j`. In blue shaded region the two ships overlap.


Therefore

.. math::
    P_{ij} = 1 - \frac{(w-b_{ij})^2}{w^2} =  \frac{b_i + b_j}{w} - \frac{(b_i+b_j)^2}{4w^2}

The quadratic correction term :math:`\frac{(b_i+b_j)^2}{4w^2}` results from treating the rectangular cell
as an isolated region. In a continuous traffic-density field, encounters near the cell boundary may
also involve vessels outside the cell. When these interactions are accounted for consistently, the
local exposure formulation approaches the continuous-density result. Under these assumptions,
the overlap probability can be written as

.. math::
    P_{ij} = \frac{b_i + b_j}{w}.

Using this overlap probability and substituting :math:`Q_i=\rho_i u_i w` and
:math:`Q_j=\rho_j u_j w` into the head-on exposure formula derived for links gives:

.. math::
    N_{ij} = L \frac{b_i + b_j}{w} \frac{Q_iQ_j}{u_i u_j} u_{ij} = \rho_i \rho_j \frac{b_i + b_j}{w} L w w u_{ij} = \rho_i \rho_j u_{ij} D_{ij} A.

The above derivation was performed for a rectangular cell with a well-defined
width :math:`w`. The resulting expression no longer depends on the width of the rectangular cell.
This indicates that the exposure formulation depends primarily on the local traffic densities and
area rather than the particular discretization geometry. Consequently, the same formulation can be
adopted for cells of arbitrary shape.

This demonstrates that the general cell-exposure formulation is consistent with the classical head-on
exposure model under the assumptions described above. The same argument
applies to overtaking encounters.

Consequently, the cell model provides a single exposure formulation for
crossing, head-on, and overtaking interactions. The interaction type
only affects the relative velocity :math:`u_{ij}` and effective collision
width :math:`D_{ij}`, while the exposure formulation itself remains
unchanged.


.. _linkcell_exposure:

Link-Cell Exposure Model
------------------------

The link-cell model considers interactions between ships sailing on a
link and ships sailing in a cell.
Rather than introducing a separate exposure model, the link-cell model
is reformulated as a cell-cell interaction problem. To
achieve this, the link traffic is converted into an approximately equivalent cell
representation.
This cell representation is obtained by discretizing the link into parallel thin strips,
approximating the continuous lateral traffic distribution by a piecewise constant distribution.
If the original link had a frequency :math:`Q`, the lateral position distribution can be
used to calculate the frequency on each strip. Each strip has a width :math:`w` and a probability :math:`p`.
The strip therefore carries a traffic frequency :math:`pQ`.
When the speed of the ship on the link is :math:`u`, the corresponding density of the strip is

.. math::
    \rho_i = p\frac{Q}{uw}

With this cell representation, the
general cell exposure model can be applied on the intersection of strips and cells.
The procedure is illustrated in :numref:`fig:LinkCellIntersection`.

.. figure::
    ./images/ship-ship-exposures/link_cell_intersection.svg
    :name: fig:LinkCellIntersection
    :alt: link_cell_intersection
    :align: center

    Link-cell interaction represented as an equivalent cell-cell
    interaction


.. _detailed_collision_width:

Geometric derivation of the collision width
--------------------------------------------

The effective collision width is obtained by projecting the lengths
and beams of both vessels onto a direction perpendicular to their
relative velocity (see e.g. :numref:`fig:StrikingStruckCase1`).

Let :math:`L_i^*` and :math:`L_j^*` denote the projected lengths of
vessels :math:`i` and :math:`j`, respectively, and let
:math:`B_i^*` and :math:`B_j^*` denote their projected beams.

Using the angles :math:`\alpha` and :math:`\beta` defined by the
relative-velocity triangle, these contributions are

.. math::

    L_i^* &= l_i\sin\beta,\\
    L_j^* &= l_j\sin\alpha,\\
    B_i^* &= b_i\cos\beta,\\
    B_j^* &= b_j\cos\alpha.

For a non-degenerate relative velocity triangle, the law of sines gives

.. math::

    \frac{u_j}{\sin\beta}
    = \frac{u_i}{\sin\alpha}
    = \frac{u_{ij}}{\sin\theta}.

Using this relation and
:math:`\cos \sin ^{-1} x=\sqrt{1-\sin^2x}`, the projected contributions
can be expressed as

.. math::

    L_i^* &= l_i\frac{u_j\sin\theta}{u_{ij}},\\
    L_j^* &= l_j\frac{u_i\sin\theta}{u_{ij}},\\
    B_i^* &= b_i\sqrt{1-\left(
        \frac{u_j\sin\theta}{u_{ij}}\right)^2},\\
    B_j^* &= b_j\sqrt{1-\left(
        \frac{u_i\sin\theta}{u_{ij}}\right)^2}.

The total effective collision width is therefore

.. math::

    D_{ij}=L_i^*+L_j^*+B_i^*+B_j^*.

Relation to the five-part geometric decomposition
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The effective collision width can also be divided into five
contributions, as illustrated in the figures below.
This decomposition is useful for identifying which parts of the
collision width correspond to the different striking-vessel
scenarios.
The five contributions are related to the projected vessel
dimensions by

.. math::

    D_1 &= \frac{1}{2}L_j^*,\\
    D_2 &= \frac{1}{2}(B_i^*+B_j^*),\\
    D_3 &= L_i^*,\\
    D_4 &= \frac{1}{2}(B_i^*+B_j^*),\\
    D_5 &= \frac{1}{2}L_j^*.

.. _striking_vessel_details:

Striking-Vessel contributions
-----------------------------

The decomposition of the effective collision width into
:math:`D_{i\to j}` and :math:`D_{j\to i}` depends on the
relative motion of the vessels.

In SAMSON, the attribution is based on which vessel's beam first
comes into contact with the other vessel.

The cases are illustrated below, together with the corresponding
attribution formulas.

.. note::

    Recall that :math:`D_{i \to j}` is defined as the part of the effective collision width
    where the beam of ship :math:`i` comes into contact with ship :math:`j`.

Case 1: Ship :math:`j` overtakes ship :math:`i`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ship :math:`j` overtakes ship :math:`i` when

.. math::

    u_j\cos\theta > u_i.

In this situation, all projected beam contributions are assigned
to ship :math:`j` striking ship :math:`i`.

.. figure:: ./images/ship-ship-exposures/striking_struck_case1.svg
   :name: fig:StrikingStruckCase1
   :align: center

   Geometric decomposition of the effective collision width when ship :math:`j` overtakes ship :math:`i`.

The striking-vessel contributions can be deduced from :numref:`fig:StrikingStruckCase1`, resulting in

.. math::

    D_{i\to j} &= L_j^*,\\
    D_{j\to i} &= L_i^* + B_i^* + B_j^*.


Case 2: Near-parallel encounter without overtaking
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

When the encounter angle is smaller than :math:`\pi/2`, but
neither vessel overtakes the other, the striking-vessel contributions are

.. math::

    D_{i\to j} &= L_j^* + B_i^*,\\
    D_{j\to i} &= L_i^* + B_j^*.

In :numref:`fig:StrikingStruckCase2`, the collision width decomposition for this case is shown.
The above formula can be justified by the following observation. Suppose that ship :math:`j` has
zero breadth. Under this assumption, it can be observed that the total length of :math:`D_{i \to j}`
remains unchanged. This implies that :math:`D_{i \to j}` does not depend on the breadth of ship :math:`j`.

.. figure:: ./images/ship-ship-exposures/striking_struck_case2.svg
   :name: fig:StrikingStruckCase2
   :align: center

   Geometric decomposition of the effective collision width for a near-parallel encounter
   without overtaking.


Case 3: Ship :math:`i` overtakes ship :math:`j`
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ship :math:`i` overtakes ship :math:`j` when

.. math::

    u_i\cos\theta > u_j.

In this situation, all projected beam contributions are assigned
to ship :math:`i` striking ship :math:`j`. This case is the opposite of case 1,
where ship :math:`j` overtakes ship :math:`i`, which explains the striking-vessel contributions

.. math::

    D_{i\to j} &= L_j^* + B_i^* + B_j^*,\\
    D_{j\to i} &= L_i^*.


However, the formulas can also be inferred from :numref:`fig:StrikingStruckCase3`. Specifically,
it can be observed that :math:`D_{j\to i}` does not change when the breadth of ships :math:`i` and :math:`j`
are set to zero.

.. figure:: ./images/ship-ship-exposures/striking_struck_case3.svg
   :name: fig:StrikingStruckCase3
   :align: center

   Geometric decomposition of the effective collision width when ship :math:`i` overtakes ship :math:`j`.



Case 4: Opposing encounter
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For encounter angles between :math:`\pi/2` and :math:`\pi`, the beams of ships :math:`i` and :math:`j`
come into contact with each other. In this case, the geometric definition of striking-vessel does
not uniquely define which vessel was struck.
Therefore, the projected beam contribution :math:`D_{i \leftrightarrow j}`
is divided equally between the two striking-vessel scenarios.

.. figure:: ./images/ship-ship-exposures/striking_struck_case4.svg
    :name: fig:StrikingStruckCase4
    :align: center

    Geometric decomposition of the effective collision width for an opposing encounter.
    In this case, the collision width is divided into three parts,
    :math:`\bar D_{i\to j}`, :math:`\bar D_{j\to i}` and :math:`D_{i \leftrightarrow j}`.

The striking-vessel contributions are

.. math::

    D_{i\to j} &= L_j^* + \frac{1}{2} \left( B_i^* +B_j^* \right),\\
    D_{j\to i} &= L_i^* + \frac{1}{2} \left( B_i^* +B_j^* \right).


Summary
~~~~~~~

The attribution of this width depends on the relative motion of
the vessels. The four cases are summarized in
:numref:`tab:striking_vessel_attribution`.

.. _tab:striking_vessel_attribution:

.. list-table:: Striking-vessel attribution for the four encounter cases.
   :header-rows: 1
   :widths: 25 38 38

   * - Encounter case
     - :math:`D_{i\to j}`
     - :math:`D_{j\to i}`
   * - :math:`u_j\cos\theta >u_i`
     - :math:`L_j^*`
     - :math:`L_i^*+B_i^*+B_j^*`
   * - :math:`u_i\cos\theta >u_j`
     - :math:`L_j^*+B_i^*+B_j^*`
     - :math:`L_i^*`
   * - :math:`\theta \in [0,\frac{1}{2}\pi)`, neither vessel overtakes
     - :math:`L_j^*+B_i^*`
     - :math:`L_i^*+B_j^*`
   * - :math:`\theta \in [\frac{1}{2}\pi,\pi]`
     - :math:`L_j^*+\frac{1}{2}(B_i^*+B_j^*)`
     - :math:`L_i^*+\frac{1}{2}(B_i^*+B_j^*)`

In the third case, neither vessel overtakes the other, meaning that
:math:`u_i\cos\theta\leq u_j` and :math:`u_j\cos\theta\leq u_i`.

Continuity of the attribution
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The striking-vessel attribution is continuous at the transitions
between overtaking and near-parallel encounters.

At the boundary :math:`u_i\cos\theta=u_j`, the projected beam
contribution :math:`B_j^*` becomes zero. Similarly, at
:math:`u_j\cos\theta=u_i`, the projected beam contribution
:math:`B_i^*` becomes zero. Consequently, the attribution formulas
agree at both overtaking boundaries.

However, at :math:`\theta=\pi/2`, the attribution changes from
assigning each vessel its own projected beam contribution to
dividing the combined beam contribution equally between the two
striking-vessel scenarios.

This introduces a discontinuity in :math:`D_{i\to j}` of

.. math::

    \Delta D_{i\to j}
    = \frac{1}{2}(B_j^*-B_i^*),

with an equal and opposite discontinuity in :math:`D_{j\to i}`.
The discontinuity vanishes when the projected beam contributions
are equal.

The total effective collision width :math:`D_{ij}` remains
continuous, as the discontinuities in the two attributed
contributions cancel.

Relation to existing attribution methods
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

For opposing encounters, SAMSON divides the projected beam contributions equally between the two striking-vessel
scenarios. This is consistent with the attribution approach described in :cite:`Iwrap_2008`.

For near-parallel and overtaking encounters, SAMSON instead determines the allocation from
the relative motion of the vessels and the corresponding geometric contributions.
This allows the same attribution framework to be applied across different encounter
types, without changing the formulation of the total effective collision width.
