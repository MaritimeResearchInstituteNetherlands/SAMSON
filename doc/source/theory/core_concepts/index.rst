.. _theory_core_concepts:

Core concepts
===============

This section describes the fundamental building blocks of a SAMSON
model.

The area defines the spatial domain in which the model is defined.
An area may contain various elements such as traffic
elements, objects and weather stations.
Ship categories represent groups of vessels with similar geometric and
operational characteristics.
Traffic describes the statistical movement of ships within the area.
Traffic can be assigned to links or cells and forms the primary input to
the exposure models. For ship-object exposure, the geometry of objects is
also required.
Together, the area definition, ship categories, and traffic describe the
traffic situation that is evaluated by the subsequent exposure,
causation, and measure models.

    .. toctree::
        :maxdepth: 1

        theory_area
        theory_ships
        theory_traffic
