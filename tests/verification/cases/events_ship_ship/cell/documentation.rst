Cel shipship validation
-------------------

General
^^^^^^^

:Objective:
  Verify that ship ship exposure and events are calculated correctly for cells
:Criteria:
  The difference between the manual calculated values and the samson results should not exceed 0.3%

One case is considered with one cell. On this cell, different traffic types are considered with varying shiptypes, ship direction and speed.
.. figure:: ./casus1/area_overview.svg
   :alt: figure
   :align: center

   Test set-up

Input
^^^^^

.. csv-table:: weatherstations.csv
   :file: ./casus1/Area/weatherstations.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: windstrength.csv
   :file: ./casus1/Area/windstrength.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: winddirection.csv
   :file: ./casus1/Area/winddirection.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shipcategories.csv
   :file: ./casus1/Traffic/shipcategories.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shiplinkdata.csv
   :file: ./casus1/ModelData/shiplinkdata.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shiplinks.csv
   :file: ./casus1/Traffic/shiplinks.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: objects.csv
   :file: ./casus1/Area/objects.csv
   :widths: auto
   :header-rows: 1

Result
^^^^^^
.. literalinclude:: .check_output.txt