.. _theory_ships:

Ships
=====

Ship categories represent groups of vessels with similar geometric and
operational characteristics.

A ship in SAMSON is represented by a simplified geometric model.
The geometry is defined by the vessel length, width, height, and draft.

For each ship category, the following properties are defined:

* **uid**
  Unique identifier of the ship category.

* **Length**
  Overall vessel length.

* **Width**
  Maximum vessel width (beam).

* **Height**
  Vertical dimension of the vessel from keel to highest point. The air draft is obtained by subtracting the draft from the height.

* **Draft**
  Depth of the vessel below the waterline.

* **Default speed**
    Representative sailing speed of the ship type. This value is used unless overridden by link traffic or cell traffic data.
    Speeds should always be larger than :math:`0`.
