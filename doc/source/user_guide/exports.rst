.. _export_files:

GIS Exports
===========

In addition to numerical results, SAMSON exports a collection of GIS datasets.
These datasets correspond directly to the study area described in
:ref:`user_guide_creating_area` and provide a convenient way to inspect
the configured study inputs.

Area Exports
------------

.. list-table::
   :header-rows: 1
   :widths: 25 15 40 15

   * - File
     - Geometry
     - Description
     - Attributes
   * - ``waypoints.shp``
     - Point
     - Route-network waypoints.
     - ``uid``
   * - ``links.shp``
     - LineString
     - Route-network links.
     - ``uid``, ``comment``
   * - ``cells.shp``
     - Polygon
     - Traffic-model cells.
     - ``gridUid``
   * - ``objects.shp``
     - LineString
     - Objects used in ship-object calculations.
     - ``uid``
   * - ``weatherstations.shp``
     - Point
     - Weather station locations.
     - ``uid``
   * - ``zones.shp``
     - Polygon
     - Measure zones.
     - ``uid``
   * - ``ertvs.shp``
     - Point
     - Emergency Response Towing Vessel (ERTV) locations.
     - ``uid``

Derived Geometry Exports
------------------------

.. list-table::
   :header-rows: 1
   :widths: 25 15 40 15

   * - File
     - Geometry
     - Description
     - Attributes
   * - ``linkRectangle.shp``
     - Polygon
     - Rectangular approximations of route links used for validation and
       visual inspection of route-based interaction calculations.
     - ``link_uid``
   * - ``linkPolygon.shp``
     - Polygon
     - Detailed traffic corridor polygons associated with route links.
       Provides a more accurate representation than
       ``linkRectangle.shp``.
     - ``link_uid``