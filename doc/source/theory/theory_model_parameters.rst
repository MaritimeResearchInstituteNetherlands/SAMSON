.. _theory_model_parameters:

Model parameters
================

The SAMSON Standard Model 2026 (SSM 2026) defines a set of physical
constants and model parameters that are used throughout the exposure
calculations.

Physical constants represent real-world quantities or generally accepted
engineering coefficients. Model parameters represent implementation
choices within SSM 2026, such as discretization settings and calibration
parameters.

Future releases of SAMSON may introduce alternative parameter sets or
updated standard models. For that reason, values documented on this page
should be interpreted as the defaults used by SSM 2026.

Physical constants
------------------

The physical constants applied by SSM 2026 are listed in
:numref:`tab:PhysicalConstants`.

.. _tab:PhysicalConstants:
.. table:: Physical constants used by SSM 2026

    ============================== ================== ==========
    Constant                       Units              Value
    ============================== ================== ==========
    Gravitational acceleration     :math:`m\ s^{-2}`     9.813
    Water density                  :math:`kg\ m^{-3}` 1025.0
    Air density                    :math:`kg\ m^{-3}`    1.23
    Lateral hull drag coefficient  :math:`-`             0.80
    Lateral wind drag coefficient  :math:`-`             0.90
    ============================== ================== ==========

SSM 2026 parameters
-------------------

The model parameters applied by SSM 2026 are listed in
:numref:`tab:SSM2026Parameters`.

.. _tab:SSM2026Parameters:
.. table:: Model parameters used by SSM 2026

    ============================= ================== ===============
    Parameter                     Units              Value
    ============================= ================== ===============
    Passing distance object area  :math:`m^2`          40000
    Minimum passing distance      :math:`m`              500
    Maximum sub-link bin size     :math:`m`              200
    Maximum sub-cell grid size    :math:`m`              200
    Number of sub-cells per link  :math:`-`               20
    Number of tide samples        :math:`-`               10
    Ram model sigma               :math:`-`           0.2529
    Ram search radius             :math:`m`            20000
    Number of angular bins        :math:`-`               64
    Maximum angular bin size      :math:`rad`        :math:`\pi/32`
    ============================= ================== ===============
