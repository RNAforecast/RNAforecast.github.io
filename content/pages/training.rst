Training
########

:title: ViennaRNA training from the developers | RNA Forecast
:slug: training
:description: ViennaRNA training from the developers. Folding and the ensemble, live online on 8–9 or 18–19 February 2027, at most four participants.
:referrer: no-referrer-when-downgrade
:summary: ViennaRNA training from the developers, live online, for researchers who work with RNA sequences. The first course, Folding and the ensemble, covers RNAfold, base pair probabilities and the comparison of minimum free energy, centroid and MEA structures, on real sequences and with the commands to repeat them. Two cohorts run on 8–9 and 18–19 February 2027, for at most four participants each.
:og_type: website
:hero_class: hero-offer
:hero_kicker: Training
:hero_title: ViennaRNA training from the developers
:hero_lead: Learn to use ViennaRNA for RNA secondary structure prediction and interpret the results for your own research. In the first course, Folding and the ensemble, you will work with RNAfold, examine alternative structures and learn how to assess the reliability of a prediction.
:hero_facts: Dates: 8–9 or 18–19 February 2027 | Format: Live online, two afternoons | Time: 14:00–17:30 Vienna time | Group size: Maximum four participants | Fee: EUR 390 academic, EUR 790 companies, per participant
:hero_actions: `Register for February <#register>`__ `What the course covers <#viennarna>`__

.. container:: lead

  Michael T. Wolfinger teaches the course. He is a computational RNA biologist and
  co-developer of the ViennaRNA Package. He has taught computational RNA biology since
  2005, including courses at the University of Vienna, the University of Freiburg and
  FH Campus Wien.

.. _viennarna:

Folding and the ensemble
------------------------

.. container:: kicker

  8–9 and 18–19 February 2027

.. container:: split split-prose

  .. container:: spec spec-stack

    .. container:: spec-cell

      .. container:: spec-k

        RNA structure representation

      Read dot bracket notation and produce structure diagrams with ``RNAplot``.

    .. container:: spec-cell

      .. container:: spec-k

        RNAfold and the energy model

      Examine how ``RNAfold`` calculates a minimum free energy structure and how
      the nearest neighbour model contributes to the prediction.

    .. container:: spec-cell

      .. container:: spec-k

        Base pair probabilities

      Calculate the partition function and use dot plots to identify helices
      supported by the predicted ensemble.

    .. container:: spec-cell

      .. container:: spec-k

        Comparing structure predictions

      Compare minimum free energy, centroid and MEA structures, and discuss which
      representation is useful for different research questions.

    .. container:: spec-cell

      .. container:: spec-k

        Worked examples

      Repeat the analyses on RNA sequences provided during the course.

  .. container:: split-main

    This course covers RNA secondary structure prediction with ViennaRNA. You will
    run ``RNAfold``, examine base pair probabilities and compare the structures
    returned by different prediction methods.

    The exercises use real RNA sequences. You will receive the commands and worked
    examples so that you can repeat the analyses after the course.

    .. container:: kicker-sm

      Who should attend

    The course is intended for researchers and students who work with RNA sequences
    and want to learn how to use ViennaRNA. Previous experience with ``RNAfold`` is
    helpful but not required. You should be familiar with basic RNA biology. We
    provide access to the computing environment used in the exercises, so nothing
    has to be installed beforehand.

    The course focuses on RNA secondary structure prediction and interpretation.
    Tertiary structure modelling and laboratory methods are outside the programme.

    If you need an assessment of a specific RNA construct, we also offer an
    `RNA structure review </structure-review/>`__.

.. _register-and-fees:

Dates, fees and registration
----------------------------

.. container:: split

  .. container:: split-main

    Two cohorts are scheduled, each live online over two afternoons from 14:00 to
    17:30 Vienna time, for at most four participants.

    .. container:: bullets

      - Monday 8 and Tuesday 9 February 2027
      - Thursday 18 and Friday 19 February 2027

    .. container:: kicker-sm

      Fees

    The launch price per participant is EUR 390 for academic and non-profit research
    institutions, i.e. universities, university hospitals and public or non-profit
    research institutes. It is EUR 790 for companies, start-ups included. Prices are
    net, plus 20 % VAT for institutions in Austria and plus applicable tax for
    institutional customers outside Austria.

    .. container:: kicker-sm

      Registration

    The online courses are for institutional participants. Register with the form,
    and we confirm places by email in the order registrations arrive. The invoice
    follows the confirmation, and your institution supplies its VAT identification
    number and billing address at that point.

    .. container:: kicker-sm

      Cancellation

    Cancellation is free up to one month before the course. After that the full price
    is due.

  .. container:: blueprint

    .. container:: kicker-sm

      Register

    .. raw:: html

      <form class="contact-form" method="post" id="register"
            action="https://forms.rnaforecast.com/rnaf-register-viennarna">
        <p class="form-error" id="register-error" role="alert" tabindex="-1">Something was missing or not valid. Please check the fields and send again.</p>
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="register-cohort">Cohort <abbr title="required">*</abbr></label>
          <select class="input" id="register-cohort" name="cohort" required>
            <option value="">Choose one</option>
            <option value="2027-02-08">8 and 9 February 2027</option>
            <option value="2027-02-18">18 and 19 February 2027</option>
          </select>
        </p>
        <p class="field">
          <label for="register-name">Participant <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="register-name" name="name"
                 autocomplete="name" required />
        </p>
        <p class="field">
          <label for="register-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="register-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="register-organization">Institution <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="register-organization" name="organization"
                 autocomplete="organization" required />
        </p>
        <p class="field">
          <label for="register-sector">Institution type <abbr title="required">*</abbr></label>
          <select class="input" id="register-sector" name="sector" required>
            <option value="">Choose one</option>
            <option value="academic">Academic or non-profit research, EUR 390</option>
            <option value="industry">Company, EUR 790</option>
          </select>
        </p>
        <p class="form-note">Seats are confirmed by personal reply in the order registrations arrive. Billing details are collected after the seat is confirmed. Cancellation is free up to one month before the course.</p>
        <button class="btn btn-primary btn-block" type="submit">Register</button>
        <p class="form-note form-fallback">Problems with the form? Email
          <a href="mailto:hello@rnaforecast.com">hello&#64;rnaforecast.com</a>.</p>
      </form>

.. _advanced-courses:

Advanced courses in preparation
-------------------------------

.. container:: split

  .. container:: split-main

    Further ViennaRNA courses are in preparation. Planned topics include analysis of
    chemical probing data, RNA accessibility and interactions, comparative analysis
    of long RNAs, and folding landscapes.

    .. container:: bullets

      - Experimental data in the model, and what chemical probing does and does not
        settle.
      - Accessibility and RNA–RNA interaction, for siRNA, antisense and miRNA target
        sites.
      - Long RNAs and comparative evidence, for viral genomes and conserved elements.
      - Suboptimal structures and folding landscapes.

    In-person courses in Vienna, Austria are in preparation for the second quarter of
    2027.

    Join the waiting list to receive the dates when registration opens, and say
    whether you would rather attend online or in Vienna.

  .. container:: blueprint

    .. container:: kicker-sm

      Waiting list

    .. raw:: html

      <form class="contact-form" method="post" id="advanced"
            action="https://forms.rnaforecast.com/rnaf-waitlist-viennarna">
        <p class="form-error" id="viennarna-error" role="alert" tabindex="-1">Something was missing or not valid. Please check the fields and send again.</p>
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <input type="hidden" name="topic" value="viennarna" />
        <p class="field">
          <label for="advanced-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="advanced-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="advanced-name">Name</label>
          <input class="input" type="text" id="advanced-name" name="name"
                 autocomplete="name" />
        </p>
        <p class="field">
          <label for="advanced-organization">Institution</label>
          <input class="input" type="text" id="advanced-organization" name="organization"
                 autocomplete="organization" />
        </p>
        <p class="field">
          <label for="advanced-format">Online or in Vienna</label>
          <select class="input" id="advanced-format" name="format">
            <option value="">Please choose</option>
            <option value="remote">Online</option>
            <option value="on-site">In person in Vienna</option>
            <option value="either">Either</option>
          </select>
        </p>
        <p class="field">
          <label for="advanced-wishes">Which topics interest you?</label>
          <textarea class="input" id="advanced-wishes" name="wishes" rows="4"
                    placeholder="Probing data, accessibility, long RNAs, folding landscapes, or something else."></textarea>
        </p>
        <p class="form-note">You hear from Michael T. Wolfinger when the dates are set. No other mail, and you can unsubscribe at any time.</p>
        <button class="btn btn-primary btn-block" type="submit">Join the waiting list</button>
      </form>

.. _further-reading:

Further reading
---------------

Free material on the topic, in reading order on the
`ViennaRNA in practice <https://michaelwolfinger.com/rna-structure-prediction/>`__ page.

.. container:: bullets

  - `RNAfold and the ensemble <https://michaelwolfinger.com/blog/2026/rnafold-in-practice/>`__
  - `SHAPE and chemical probing data <https://michaelwolfinger.com/blog/2026/How-to-Interpret-SHAPE-and-Chemical-Probing-Data-for-RNA-Structure-Decisions/>`__
  - `RNAplfold and accessibility <https://michaelwolfinger.com/blog/2026/rnaplfold-accessibility/>`__
  - `ViennaRNA 2.8.0 release note <https://michaelwolfinger.com/blog/2026/viennarna-2-8-0/>`__
  - `RNA structure glossary <https://michaelwolfinger.com/glossary/>`__

.. _local-ai-tools:

Local AI coding tools for research groups
-----------------------------------------

.. container:: kicker

  Thursday 11 February 2027

A half-day live demonstration of what coding agents can do with models on consumer
hardware, on examples from computational biology, for groups whose unpublished data and
code must not leave the machine. Online, 14:00 to 18:00 Vienna time, at most twelve
participants. Programme, price and registration are on
`its own page </training/local-ai-tools/>`__.

.. container:: closing

  Questions about either format, or a group with a specific need:
  `hello@rnaforecast.com <mailto:hello@rnaforecast.com>`__
  or the `contact form </#contact>`__.
