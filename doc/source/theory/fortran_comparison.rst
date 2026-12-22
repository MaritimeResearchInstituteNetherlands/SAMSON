
.. note::

   Earlier Fortran-based versions of SAMSON evaluated interactions
   between nearby links when their lateral traffic distributions
   overlapped, even if the links were not explicitly connected.

   The current SAMSON implementation restricts ship-ship interactions to
   links that are connected through the network topology. As a result,
   crossing and head-on exposures are only evaluated for links that share
   a waypoint.