:html_theme.sidebar_secondary.remove: true
:html_theme.sidebar_primary.remove: true

====================
SAMSON Documentation
====================

SAMSON is an open-source framework for quantitative assessment of
maritime collision frequencies. It supports maritime companies,
consultants, researchers, and policy makers in evaluating navigation
risks and making informed safety decisions.

SAMSON can be applied to waterways worldwide. The current implementation
is primarily based on methodologies and assumptions developed for the
North Sea and similar open-water environments. Users should assess whether
these assumptions are appropriate for their study area.

The framework combines traffic, environmental conditions, causation factors
and mitigation measures to estimate ship-ship and ship-object collision frequencies.
SAMSON emphasizes transparency, reproducibility and computational efficiency,
making it suitable for investigating maritime collision risks and comparing alternative scenarios.

SAMSON is developed and maintained by MARIN. The source code and
documentation are publicly available in the `SAMSON GitHub repository
<https://github.com/maritimeresearchinstitutenetherlands/SAMSON>`_.
For questions about the
software or additional support, users can contact MARIN through
the channels described in the :doc:`About <source/about/index>`
section.

.. note::

   New to SAMSON?

   Start with the :doc:`User Guide <source/user_guide/index>` for an
   overview of the workflow, then work through the
   :doc:`Tutorials <source/tutorials/index>` to build your first study.

.. grid:: 2 2 3 3
   :gutter: 3

   .. grid-item-card:: User Guide
      :link: source/user_guide/index
      :link-type: doc

      Reference documentation for configuring study areas, running SAMSON and interpreting results.

   .. grid-item-card:: Tutorials
      :link: source/tutorials/index
      :link-type: doc

      Step-by-step examples for setting up and executing SAMSON studies.

   .. grid-item-card:: Theory
      :link: source/theory/index
      :link-type: doc

      Mathematical background, model assumptions and
      methodological descriptions.

   .. grid-item-card:: Guidance
      :link: source/guidance/index
      :link-type: doc

      Practical recommendations and modelling considerations for developing SAMSON studies.

   .. grid-item-card:: Verification
      :link: source/verification/index
      :link-type: doc

      Verification cases demonstrating consistency between the implemented models and their mathematical formulations.

   .. grid-item-card:: About
      :link: source/about/index
      :link-type: doc

      Project information, release notes, known issues and support.

.. admonition:: Additional Resources

   * :doc:`source/glossary`


.. toctree::
    :hidden:
    :maxdepth: 2

    source/user_guide/index
    source/tutorials/index
    source/theory/index
    source/verification/index
    source/guidance/index
    source/glossary
    source/about/index