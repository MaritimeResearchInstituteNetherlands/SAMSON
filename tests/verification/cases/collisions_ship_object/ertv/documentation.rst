ERTV
------------------------------

General
^^^^^^^

:Objective:
  Verify that the ERTV measure is implemented correctly

In this test the following properties of the ERTV measure are verified:
    - Object blacklisting (if all objects are blacklisted, the ERTV measure has no effect)
    - Wind scaling (if the ERTV is not active at a certain windscale, the ERTV measure has no effect)
    - ERTV reaches the object at the correct time
    - The probability that the ERTV is succesfull if it arrived in time is correct


Result
^^^^^^

.. _fig_Exposures_Link_Object_Quantified:

.. figure:: comparison_closeby.svg
   :align: center

   Effectiveness of ertv manual vs SAMSON for closeby ertv

.. figure:: comparison_faraway.svg
   :align: center

    Effectiveness of ertv manual vs SAMSON for faraway ertv

.. literalinclude:: .check_output.txt