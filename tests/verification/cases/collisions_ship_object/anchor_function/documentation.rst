Drift Anchor Function
---------------------

General
^^^^^^^

:Objective:
  Verify that the computed exposure, event, and collision frequencies for a drifting ship align with the theoretical model, 
  and confirm that the anchor function is correctly implemented. 
:Criteria:
  The calculated collision frequency must correspond with the reference values produced in the test script for this simplified scenario.

In this test case, the weather condition is set to Beaufort force 7 with an eastward wind. The setup includes one link, one cell and a single
object represented as a line.
It is verified that the anchor measure gives the expected results.

.. figure:: .case1/area_overview.svg
   :alt: figure
   :align: center

   Test set-up

Input
^^^^^

.. csv-table:: weatherstations.csv
   :file: ./Area/weatherstations.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: windstrength.csv
   :file: ./Area/windstrength.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: winddirection.csv
   :file: ./Area/winddirection.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shipcategories.csv
   :file: ./Traffic/shipcategories.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shiplinkdata.csv
   :file: ./ModelData/shiplinkdata.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: shiplinks.csv
   :file: ./Traffic/shiplinks.csv
   :widths: auto
   :header-rows: 1

.. csv-table:: objects.csv
   :file: ./Area/objects.csv
   :widths: auto
   :header-rows: 1

Result
^^^^^^

.. literalinclude:: .check_output.txt
