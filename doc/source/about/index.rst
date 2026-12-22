.. _about:

About SAMSON
============

SAMSON is a quantitative maritime collision frequency assessment
framework developed and maintained by the Maritime Research Institute
Netherlands (MARIN).

SAMSON has a long history of application in maritime safety studies,
particularly in the North Sea. The framework has evolved over several
decades.

The current SAMSON implementation is a redevelopment of the legacy
Fortran-based software. It provides a modular framework for calculating
ship-ship and ship-object collision frequencies using link-based and
cell-based traffic representations.


Support
-------

For general questions or additional support, contact:

**samsonsupport@marin.nl**

Funding
-----------------------

The redevelopment of SAMSON has been largely funded by the Dutch
Ministry of Infrastructure and Water Management (I&W), supporting
the modernization and continued development of the framework.

License
-------

The source code, tests and documentation are publicly available
under the European Union Public Licence (EUPL) v1.2.

The full license is available in the ``LICENSE`` file in the
GitHub repository.


Release Notes
-------------

SAMSON 2026.0
~~~~~~~~~~~~~

SAMSON 2026.0 is the first public release of the new SAMSON implementation.


Known Issues
------------

This section describes known issues affecting the current SAMSON implementation.
Users should consider their relevance when interpreting results and assessing the
suitability of SAMSON for a particular study.
General modelling assumptions and recommendations are described in the
:doc:`Guidance <../guidance/best_practices>` section.


Objects in front of links
~~~~~~~~~~~~~~~~~~~~~~~~~

The SAMSON drift model for link-object interactions may give wrong results
for objects directly in front of links. The issue is known in SAMSON 2026.0
and is intended to be addressed in a future release. In :doc:`Best practices <../guidance/best_practices>`
an alternative modelling suggestion is presented to bypass this issue in v2026.0.

Strong-current drift calculations
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Under certain strong-current conditions, the calculation of
ship-object collision frequencies may be affected by an
implementation issue in the treatment of the second drift solution.

The issue occurs when the current velocity is greater than or
equal to the wind- and wave-induced drift velocity. More precisely,
the affected condition is

.. math::

    r = \frac{v_{\mathrm{current}}}
             {v_{\mathrm{drag}} + 10^{-8}} \geq 1.

When no current is present or :math:`r < 1`, this issue does not
occur. When :math:`r \geq 1`, the calculated collision frequencies
may be affected, depending on the contribution of the second
drift solution.

The issue is known in SAMSON 2026.0 and is intended to be
addressed in a future release.

For further information, see `GitHub Pull Request #2
<https://github.com/MaritimeResearchInstituteNetherlands/SAMSON/pull/2>`_.
