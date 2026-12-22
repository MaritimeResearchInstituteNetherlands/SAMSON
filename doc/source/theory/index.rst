.. _theory:

******
Theory 
******

The SAMSON model can be used to evaluate the risks and safety of maritime traffic in a specific area. This model employs a probabilistic approach 
at a macro level to calculate the likelihood of ships colliding with other vessels or stationary objects within the area. It also estimates the 
number of collisions over a given period using historical accident data for the region. Collisions can result in structural damage to the ship and 
potential cargo tank leaks. This implementation exclusively quantifies the probability of collision occurrence, without incorporating consequence 
analysis or computing the overall risk metric. Risk can be assessed using the SAMSON output in conjunction with an additional data source that 
captures the consequences. 

The frequency of ship-ship, drift, or ram events at sea is determined by multiplying an exposure frequency by a causation factor. These events can then
be adjusted with various measures to predict the collision frequency.

.. glossary::

   Exposure
      This refers to a specific traffic situation that represents a particular type of accident. It serves as an indicator for that accident.

   Causation Factor
      This is the probability that an exposure will lead to a ship-ship, drift, or ram event, derived from real accident data. More exposure
      leads to more events.
      
   Measures
      These are actions taken to reduce the predicted number of collisions. An example of a measure is the engine repair probability function.

We can summarize it as follows:

.. math::

   \text{exposure} \cdot \text{causation factor} {=} \text{events}

And:

.. math::

   \text{events} \cdot \text{measures} {=} \text{collisions}     

Exposure, events, and collisions are quantified as frequencies. Mitigation
measures are expressed as probabilities between 0 and 1. In the absence of any measures, the probability of
applying them becomes 1, resulting in the event
frequency being equal to the collision frequency.
 
In SAMSON the schematic representation of the nautical area is defined by the :ref:`theory_core_concepts`.
In this area exposure can occur between two ships and a ship and an object.
This concept is elaborated in :ref:`theory_exposure_models`.
Hereafter the possible measures in section :ref:`theory_measures`.


..  toctree::
    :maxdepth: 3
    :hidden:

    theory_conventions
    core_concepts/index
    exposure_models/index
    causation_factors
    theory_measures
    theory_model_parameters
    references