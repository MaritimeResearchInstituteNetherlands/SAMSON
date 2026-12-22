.. _guidance_ship_object_dimensions:

Accounting for Ship Dimensions in Ship-Object Exposure
---------------------------------------------------------

Introduction
~~~~~~~~~~~~

The ship-object exposure models described in :ref:`exposure_cell_object`
and :ref:`exposure_link_object` treat vessels as points. For applications
involving large objects, such as windfarms, this assumption is accurate.
However, for smaller objects such as offshore platforms or wind turbines,
the dimensions of the vessel increase the exposure, as the rear or front
of the ship can collide with the object even when the center of the ship
does not.


General methodology
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

In the SAMSON ship-object exposure model, exposure is computed for each segment
of an object. For our approximation, we simplify this method by associating one value
:math:`d_O(\alpha)`, the relative object width given a direction :math:`\alpha`, for each
combination of link and object. This procedure is illustrated in :numref:`fig:ShipObjectRayCasting`.

.. _fig:ShipObjectRayCasting:
.. figure::
    ./images/link_object_rays.svg
    :alt: link_object_rays
    :align: center

    In the left pane it is shown how the length of link segments is calculated for a direction :math:`\alpha`.
    In the right pane the simplified approximation for estimating the length of link segments is shown.


As is evident from the figure, the approximation does not take into account that it can happen that
a part of the segment lies outside of the link.
On top of that, it may be observed that the distances :math:`D_{0s}` and :math:`D_{1s}` are less accurate
in the approximation.
The results derived below are only as accurate as the approximation shown in :numref:`fig:ShipObjectRayCasting`.
Specifically we can observe that:

*   The projected segment lengths become relatively large when the smallest angle between direction
    vector :math:`\alpha` and the direction of the link become small. Therefore, the approximation does not hold
    for objects lying right in the front/back of the link.
*   The error in the distances between link and object :math:`D_{0s}` and :math:`D_{1s}` are small as long as
    the distance between link and object is comparable to the distance between link and the centroid of the object.


Applying effective object width
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

The relative object width :math:`d_O(\alpha)` makes it possible to include ship dimensions in the
exposure/collision frequency calculations. Suppose that :math:`L_s` is the length of the ship in the
direction perpendicular to :math:`\alpha`, then the effective object width is

.. math::

   d_{\mathrm{eff}}(\alpha) = d_O(\alpha) + L_s

If a ship is modelled as a rectangle with length :math:`L` and width :math:`B`, and if the ship has relative
orientation :math:`\phi` relative to the direction :math:`\alpha`, we have that

.. math::
    L_s(\phi) = L | \sin\phi | + B | \cos \phi |.

For simplicity, we write :math:`L_s` and omit the dependency on :math:`\phi` in what follows.

In :numref:`fig:ShipObjectDimensions` it is illustrated how the effective object width can
be used to include ship dimensions in the result. In order to do this, a distinction must be made between links and cells.
For links, the effective object width depends on the direction :math:`\alpha`. For the cell model, the effective object width
is a function of the relative location between cell and object.

.. _fig:ShipObjectDimensions:
.. figure::
    ./images/ship_object_dimensions.svg
    :alt: ship_object_dimensions
    :align: center

    Illustration of the procedure for estimating ship-object exposure including ship dimensions.

Link object
^^^^^^^^^^^

For link-object, assuming that :math:`S_{\mathrm{eff}}` and :math:`S_0` are fully contained on the link,
we have that as a result of isomorphic triangles, the effective segment length is

.. math::
    S_{\mathrm{eff}} = S_O\,\frac{d_O(\alpha)+L_s}{d_O(\alpha)}.

The total exposure frequency including ship dimension becomes (reusing notation from :ref:`exposure_link_object`):

.. math::
   N_e &= Q \sum_k\sum_i p_i P_d(\alpha_k) S_k \approx Q \sum_k\sum_i p_i P_d(\alpha_k) S_k\,\frac{d_O(\alpha)+L_s}{d_O(\alpha)}\\
       &= \left( Q \sum_k\sum_i p_i P_d(\alpha_k) S_k \right) + \left( Q \sum_k\sum_i p_i P_d(\alpha_k) \frac{S_k}{d_0(\alpha)} \right) \cdot L_s = a+b\cdot L_s.

Here, the :math:`\approx` sign is introduced because the assumption that :math:`S_{\mathrm{eff}}`
and :math:`S_0` are fully contained on the link is not always true.
This demonstrates an approximately linear relation between ship object link exposure and ship dimension.

Cell object
^^^^^^^^^^^

For cell-object, we split our cell into subcells :math:`C_i`.
The distance to the object :math:`R_i` depends on the subcell, as well
as the effective object width :math:`d_O(C_i)`. We have that

.. math::
    \Delta\theta_{O,i} = 2\arctan\left(\frac{d_O(C_i)}{2R_i}\right)\, , \quad
    \Delta\theta_{\mathrm{eff},i} = 2\arctan\left(\frac{d_O(C_i)+L_s}{2R_i}\right)

When

.. math::
    R_i \gg d_O(C_i) + L_s,

the small angle approximation for the :math:`\arctan` applies, yielding:

.. math::
    \Delta\theta_{O,i} \approx \frac{d_O(C_i)}{R_i}\, , \quad
    \Delta\theta_{\mathrm{eff},i} \approx \frac{d_O(C_i)+L_s}{R_i}.

This gives the following relation:

.. math::
    \Delta\theta_{\mathrm{eff,i}} \approx \Delta \theta_{O,i} \frac{d_O(C_i) + L_s}{d_O(C_i)}

Now recall the formula for cell-object exposure from :ref:`exposure_cell_object`.

.. math::
    N_O &=  \rho u A  \sum_i p_i \int_{\theta_{O,i0}}^{\theta_{O,i1}} P_d(\theta) \, d\theta \\
    N_{\mathrm{eff}} &=  \rho u A  \sum_i p_i \int_{\theta_{\mathrm{eff},i0}}^{\theta_{\mathrm{eff},i1}} P_d(\theta) \, d\theta

Assuming that the directional probability density :math:`P_d` varies approximately linearly
over the enlarged angular interval :math:`[\theta_{\mathrm{eff},i0},\theta_{\mathrm{eff},i1}]`,
it can be represented by a first-order Taylor approximation around the midpoint of the original interval.

.. math::

    \hat{\theta_i} =\frac{\theta_{O,i0}+\theta_{O,i1}}{2}.

Suppose that

.. math::
    P_d^i(\theta) \approx c_{0,i} + c_{1,i} \theta

Additionally, assume that enlarging the object preserves the midpoint of the angular collision interval:

.. math::
    :label: eq:theta_symmetric

    \hat{\theta_i} =\frac{\theta_{O,i0}+\theta_{O,i1}}{2} = \frac{\theta_{\mathrm{eff},i0}+\theta_{\mathrm{eff},i1}}{2}.

Then it follows that

.. math::
     \frac{\int_{\theta_{\mathrm{eff},i0}}^{\theta_{\mathrm{eff},i1}} P_d^i(\theta)  \, d\theta}
    {\int_{\theta_{O,i0}}^{\theta_{O,i1}} P_d^i(\theta)  \, d\theta}
    \approx \frac{\int_{\theta_{\mathrm{eff},i0}}^{\theta_{\mathrm{eff},i1}} c_{0,i}+c_{1,i}\theta \, d\theta}
    {\int_{\theta_{O,i0}}^{\theta_{O,i1}} c_{0,i}+c_{1,i}\theta \, d\theta}
    =  \frac{\frac{1}{2}\left(\theta_{\mathrm{eff},i1}-\theta_{\mathrm{eff},i0}\right) \left(c_{1,i}\left(\theta_{\mathrm{eff},i1}+\theta_{\mathrm{eff},i0}\right)+2c_{0,i}\right)}
    {\frac{1}{2}\left(\theta_{O,i1}-\theta_{O,i0}\right)  \left(c_{1,i}\left(\theta_{O,i1}+\theta_{O,i0}\right)+2c_{0,i}\right)}
    = \frac{\Delta\theta_{\mathrm{eff},i}}{\Delta\theta_{O,i}},

where we exploited :eq:`eq:theta_symmetric`.
This yields

.. math::
    N_{\mathrm{eff}} &=  \rho u A \sum_i p_i \int_{\theta_{\mathrm{eff},i0}}^{\theta_{\mathrm{eff},i1}} P_d(\theta) \, d\theta
    \approx \rho u A \sum_i p_i \frac{\Delta\theta_{\mathrm{eff},i}}{\Delta\theta_{O,i}} \int_{\theta_{Oi0}}^{\theta_{O,i1}} P_d(\theta) \, d\theta \\
    & \approx \left(\rho u A \sum_i p_i\int_{\theta_{O,i0}}^{\theta_{O,i1}} P_d(\theta) \, d\theta \right)
        + \left(\rho u A \sum_i p_i \frac{1}{d_O(C_i)}\int_{\theta_{O,i0}}^{\theta_{O,i1}} P_d(\theta) \, d\theta \right) L_s
        = c +d\cdot L_s,

establishing an approximate linear relation between ship object cell exposure and ship dimension.

Deriving effective object width
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Above, it is shown how the relative object width can be used to estimate ship-object exposure including ship dimensions.
In the special case of a circular object, we have that the relative object width is equal to the diameter of the circle.
Therefore, we have that for a circle with diameter :math:`D`:

.. math::
    N_{\mathrm{eff}} \approx \left(1+\frac{L_s}{D}\right)\cdot N_O.

However, for general objects it is not straightforward to calculate the relative object width.
In these cases, the linear relationship between exposure and ship dimension can be exploited.
Given an object :math:`O`, construct another object :math:`O'` by creating a buffer of size :math:`x` around it.
For any subcell :math:`C_i` and any link :math:`L` and direction :math:`\alpha`, the following relationship
between the relative object widths holds:

.. math::
    d_{O'} = d_O + 2x.

This implies that :math:`N_{O'}` is the effective exposure for object :math:`O` with ship dimension :math:`2x`.
Applying the fact that there is a linear relationship between exposure and ship dimension, we have that

.. math::

   N_{\mathrm{eff}} \approx N_O + \frac{N_{O'} - N_O}{2x} L_s.

Consequently, the influence of arbitrary ship dimensions can be
estimated from only two exposure calculations:

* exposure of the original object;
* exposure of a buffered version of the object.

The same line of reasoning can be applied for collision frequencies.

Applicability
~~~~~~~~~~~~~

In the above derivations, several approximations have been made.

*   The :math:`\arctan` approximation only holds for small values. Under the assumption that an object is at least 500m away from the cell, the object has a relative diameter of 100m and the ship dimension is 200m. Then, the error made in the approximation is :math:`2.9\%`. When the distance between ship and object is 1000m, the error is approximately  :math:`0.75\%`.
*   The error made in the approximation of the distances is small because the distance between link/cell and object when the center of the ship does not hit the object will be very similar to the case where the center of the ship does hit the object.
*   The  approximation :math:`P_d(\theta) \approx c_0+c_1 \theta` is exact when the directional density is
    locally linear over the heading interval.
    The approximation error therefore depends on the curvature of
    :math:`P_d`, i.e. the magnitude of its second derivative.
    In practice, collision intervals associated with individual
    subcells are small. Furthermore, object exposure is obtained
    by aggregating contributions from many subcells with different
    viewing directions. Consequently, local approximation errors
    tend to cancel when the total exposure is evaluated.

Empirical validation
~~~~~~~~~~~~~~~~~~~~

The previous derivations suggest that exposure should vary
approximately linearly with ship length.

To evaluate this assumption, exposure frequencies were
computed for a range of buffer distances and ship lengths.

For each traffic-object combination, the correlation between exposure and ship length was computed.

The resulting correlations were highly linear for both the
cell-object and link-object models.

* Cell-object interactions:

  * mean correlation: 0.999
  * median correlation: 0.999

* Link-object interactions:

  * mean correlation: 0.997
  * median correlation: 0.999

These results indicate that the linear approximation provides
a good representation of the effect of ship dimensions
for the tested scenarios.

.. note::
    Although these results are promising, for each use case it should be verified that the assumptions hold and the approximation can be made.