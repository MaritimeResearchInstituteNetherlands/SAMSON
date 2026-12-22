Finding the wind angle
~~~~~~~~~~~~~~~~~~~~~~

The drift velocity of a ship is decomposed into three distinct components:

.. math::
    :label: eq:ve_drift

    v_{\textrm{drift}} \boldsymbol{e}_{\textrm{drift}} =
    v_{\textrm{current}} \boldsymbol{e}_{\textrm{current}}
    + v_{\textrm{drag}} \boldsymbol{e}_{\textrm{wind}}
    + v_{\textrm{tide}} \boldsymbol{e}_{\textrm{drift}}

Here :math:`\boldsymbol{e}` represent a unit direction vector, :math:`|\boldsymbol{e}| = 1`. The tide is only taken in the direction of the drift
velocity. This can be rewritten as

.. math::
    :label: eq:ve_drift_tide

    (v_{\textrm{drift}} - v_{\textrm{tide}})\boldsymbol{e}_{\textrm{drift}} =
    v_{\textrm{current}} \boldsymbol{e}_{\textrm{current}}
    + v_{\textrm{drag}} \boldsymbol{e}_{\textrm{wind}}

Divide by :math:`v_{\textrm{drag}}` Renaming the first part to :math:`v_e` yields

.. math::
    :label: eq:ve_equation

    v_{\textrm{e}} \boldsymbol{e}_{\textrm{drift}} =
    R \boldsymbol{e}_{\textrm{current}}
    + \boldsymbol{e}_{\textrm{wind}},

with :math:`R = \frac{v_{\textrm{current}}}{v_{\textrm{drag}}}`. Given a drift angle, windscale :math:`S` and a current :math:`C`, the
values for the current and drag velocties can be computed as well as the current direction. It is assumed that in most cases the tide
is not a dominant contributor and on average is zero. This leaves the equation with two unknowns, :math:`v_{\textrm{e}}` and the angle
of the wind :math:`\theta_{\textrm{wind}}`. In theory this system can be solved, however it is possible that there is no solution.
This is the case when the drag velocity can not overcome the current velocity in the orthogonal drift direction. This implies
that the ship can never drift into the direction of the chosen drift angle and the probability of drifting in that direction is zero.

To compute this system of equations first multiply Eq. :eq:`eq:ve_equation` with :math:`\boldsymbol{e}_{\textrm{drift}}` and noting that the
dot product between the same unit vectors is one, leading to

.. math::
    :label: eq:ve_one

    v_e = R a_0 + a_1,

with :math:`a_0 = \boldsymbol{e}_{\textrm{current}} \cdot \boldsymbol{e}_{\textrm{drift}}` and :math:`a_1 = \boldsymbol{e}_{\textrm{wind}} \cdot \boldsymbol{e}_{\textrm{drift}}`.
This can be repeated by multiplying Eq. :eq:`eq:ve_equation` with :math:`\boldsymbol{e}_{\textrm{current}}` and :math:`\boldsymbol{e}_{\textrm{wind}}` leading
to the equations

.. math::
    :label: eq:ve_two

    v_e a_0 = R + a_2

.. math::
    :label: eq:ve_three

    v_e a_1 = R a_2 + 1

where :math:`a_2 = \boldsymbol{e}_{\textrm{current}} \cdot \boldsymbol{e}_{\textrm{wind}}`.

Next :math:`v_e` can be eliminated be substituting Eq. :eq:`eq:ve_one` into Eq. :eq:`eq:ve_two` and Eq. :eq:`eq:ve_three`,

.. math::
    :label: eq:R_one

    R a_0^2 + a_0 a_1 = R + a_2

and,

.. math::
    :label: eq:R_two

    R a_0 a_1 + a_1^2 =  R a_2 + 1

Note that Eq. :eq:`eq:R_one` can eliminate :math:`a_2` from Eq. :eq:`eq:R_two` in a straightforward manner,

.. math::
    :label: eq:solution

    a_1^2 = R^2 (a_0^2 - 1) + 1.

The variable :math:`a_1` is now expressed in known quantities and the system is solved. The wind direction vector can now be computed by
combining Eq. :eq:`eq:solution`, Eq. :eq:`eq:ve_one` and Eq. :eq:`eq:ve_equation`. Taking the atan2 of this vector will yield
the angle.

It is possible that :math:`a_1^2` becomes negative. In these cases there exist no solution. Those are cases where
:math:`v_{\textrm{current}}` and :math:`v_{\textrm{drag}}` can not compensate the velocity components in the orthogonal direction
of :math:`\boldsymbol{e}_{\textrm{drift}}`. The limiting value of the ratio of these velocities can be estimated by setting :math:`a_1` to zero
in Eq. :eq:`eq:solution`,

.. math::
    :label: eq:rlim

    R_{\textrm{lim}} = \sqrt{\frac{1}{1 - a_0^2}}

Note that :math:`a_0 \in [-1,1]` and so :math:`R_{\mathrm{lim}} \in [1,\infty]`. When :math:`R < 1` the solution is always stable.
In cases where :math:`R > R_{\mathrm{lim}}` there will be no net velocity in the direction of the drift angle possible and hence any
given winddirection will give no collision. These drift angles can be neglected. Observe that this equation can also be reverted,
solving for the admissible :math:`a_0` values given the current and drag velocities.

An alternative way to compute the angle, without resorting to vectors is:

.. math::
    :label: eq:b1

    b_1 = - R (\boldsymbol{e}_{\textrm{current}} \times \boldsymbol{e}_{\textrm{drift}}),

.. math::
    :label: eq:theta

    \theta_{\mathrm{wind}} = \theta_{\mathrm{drift}} - \textrm{atan2}(b1,a1)

It can be proven that there is only one solution when :math:`R < 1`, which is that :math:`a_1` must be positive. Take Eq. :eq:`eq:ve_equation` and consider
these possible solutions for postive :math:`v_e`.

.. math::
    :label: eq:sqrt

    \sqrt{R^2 a_0^2 } \pm \sqrt{R^2 + a_0^2 - R^2 + 1} \geq 0.

Now observe that :math:`\sqrt{R^2 + a_0^2 - R^2 + 1} \geq \sqrt{R^2 a_0^2 }` when :math:`- R^2 + 1 > 0`. In that case the negative case
is invalid and hence for :math:`R \leq 1` only the positive solution is valid. Now consider the case where :math:`R > 1`, then
:math:`\sqrt{R^2 + a_0^2 - R^2 + 1} \leq \sqrt{R^2 a_0^2 }` implying that both solutions are always valid.