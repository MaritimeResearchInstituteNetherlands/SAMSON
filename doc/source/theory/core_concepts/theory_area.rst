.. _theory_area:

Area
====

An area defines the spatial domain of a SAMSON model.

The area contains geometric elements that are used by the various
SAMSON model components. Depending on the application,
an area may contain traffic elements, objects, weather stations,
measure elements, and other object types.

The currently supported object types are described in the following
sections.

Traffic elements
----------------

Traffic elements define the spatial representation of maritime traffic
within an area.

Two traffic element types are available:

* Links
* Cells

Links provide the geometric basis for link traffic, whereas cells
provide the geometric basis for cell traffic.

A link represents a directed shipping route between two waypoints. Waypoints
are represented by vertices and may be shared by multiple links.

A cell represents a spatial region used to describe traffic within that region.
Its boundary is described by a closed polyline.

The statistical traffic properties associated with links and cells are described in the
:ref:`theory_traffic` chapter.

Objects
--------------

Objects represent fixed infrastructure or areas that may be
involved in drift or ramming events.
The geometry of an object is represented by one or more open or
closed polylines at a specified elevation.

Objects may include, but are not limited to, the following
types:

* Platform
* Wind farm
* Wind turbine
* Grounding area

Weather stations
----------------

Weather stations represent the spatial distribution of environmental
conditions within an area. Multiple weather stations may be defined.

For each weather station, the following properties are specified:

* Latitude-longitude position.

* Wind strength. The probability of occurrence of each Beaufort scale
  and associated significant wave height. The probabilities for all
  wind strengths sum to 1.

* Wind direction. The probability distribution of wind direction for a
  given wind strength. The probabilities for each distribution sum to
  1.

* Current. The probability distribution of current velocity and current
  direction. Each velocity-direction combination is assigned a
  probability. The probabilities sum to 1.

* Tide. The tidal motion is represented by one or more harmonic
  components. Each component is defined by an amplitude, frequency,
  and phase.

* Tide direction. The principal direction of the tidal motion.

Wind, wave, current, and tide directions follow the ENU going-to
convention.

For wind and wave conditions, directional probability distributions are
internally represented using a stepwise constant distribution.

The nearest weather station is selected for each traffic element in the area.

.. note::

   The tidal model is a simplified representation intended for
   navigational risk assessments. Tidal motion is assumed to occur
   along a single dominant axis defined by the tidal direction.
   Spatial variations within the area are not explicitly modelled.

.. note::

   Currents are represented as discrete velocity-direction states.
   Temporal and spatial variations within a weather station domain are
   not explicitly modelled.

Measure elements
----------------

Measure elements define the spatial extent of risk mitigation measures
within an area.

* Emergency Response Towing Vessels (ERTVs) are represented by a vertex
  indicating their initial location.
