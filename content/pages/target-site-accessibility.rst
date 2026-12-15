Target site accessibility
#########################

:title: Target site accessibility for ASO and siRNA, RNA Forecast
:slug: target-site-accessibility
:description: Gapmers that bind open sites hit 70 per cent knockdown twice as often. RNA Forecast ranks candidate sites by accessibility before synthesis.
:referrer: no-referrer-when-downgrade
:summary: Candidates binding the open quarter of a transcript reach 70 per cent knockdown about twice as often as those binding the closed quarter. RNA Forecast ranks a candidate list by site accessibility in the full-length transcript before synthesis, with the numbers documented for a methods section.
:og_type: website
:hero_class: hero-offer
:hero_kicker: Commissioned assessment
:hero_facts: Fee: From EUR 3,500 | Scope: One transcript, up to fifty candidates | Output: A written assessment with a citable methods section | Terms: Scope and fee agreed in writing before work starts
:hero_title: Target site accessibility
:hero_lead: Candidates that bind an open site reach 70 per cent knockdown about twice as often as candidates that bind a closed one, across 15,194 gapmers from published industrial screens. At 90 per cent knockdown the difference is close to fourfold. Which group your candidates fall into is known from the transcript, before anything is ordered.
:hero_actions: `Send an enquiry <#enquiry>`__ `What it delivers <#what-you-get-back>`__

.. _what-you-get-back:

What is a target site accessibility assessment
----------------------------------------------

.. container:: split split-prose

  .. container:: spec spec-stack

    .. container:: spec-cell

      .. container:: spec-k

        Accessibility

      The probability that the whole site is unpaired in the ensemble of the
      full-length transcript, not of a fragment cut around it. The same number
      is given as an opening cost in kcal/mol.

    .. container:: spec-cell

      .. container:: spec-k

        Percentile

      Its rank against every other site of that length in that transcript, so a
      number can be read against the spread it came from.

    .. container:: spec-cell

      .. container:: spec-k

        Closed fraction

      A flag on the candidates whose sites the structure argues against,
      whatever the composition rules say.

    .. container:: spec-cell

      .. container:: spec-k

        Methods

      The transcript that was folded and why, with the software versions,
      written as a methods section so the numbers can be reproduced and cited.

    .. container:: spec-cell

      .. container:: spec-k

        Limits

      The limits for this molecule, and the observation that would contradict
      the reading.

  .. container:: split-main

    Candidate lists are usually ranked by properties of the oligonucleotide,
    i.e. composition, melting temperature and specificity. Those rankings
    separate good molecules from poor ones. They say nothing about whether the
    site each molecule is aimed at can be reached.

    Accessibility is a property of the target rather than of the
    oligonucleotide. A site that is paired in the folded transcript is not
    available to bind. For a gapmer, which has to find and hold its site
    unaided, that is the difference between a candidate that can work and one
    that never could.

    A target site accessibility assessment puts a number on that for every
    candidate on the list. The practical result is a shorter list. Candidates
    whose sites the structure argues against can be dropped before synthesis,
    so the same budget buys more molecules that had a chance.

    Assessments are commissioned before a synthesis batch is committed, after a
    walk when the hit pattern needs a structural explanation, when the target is
    GC-rich and the composition rules no longer separate the candidates, and
    when a partner or an internal committee asks why these sites and not others.

    The work needs the transcript and the candidate list. Nothing has to be sent
    before the scope and the transfer have been agreed.

.. _scope-and-pricing:

Scope and pricing
-----------------

.. container:: split

  .. container:: split-main

    A standard assessment covers one transcript and up to fifty candidates, for
    EUR 3,500. A full walk of up to 250 candidates on one transcript is
    EUR 6,000. Several transcripts, or a comparison across isoforms, are quoted.
    Scope and fee are agreed in writing before work starts. Prices are net, plus
    20 per cent VAT for institutions in Austria and plus applicable tax
    elsewhere.

    A commission covers the candidate list on one transcript, the written
    assessment described above, and one round of questions on that assessment
    after it is delivered.

    The written offer states what the assessment covers for your target. It is
    agreed before anything is sent.

    An assessment is not a collaboration and carries no co-authorship. The group
    keeps the assessment and its results.

    A defined question on the structure of one molecule, rather than a ranking
    of sites along a transcript, is a separate commission, under
    `RNA structure review </structure-review/>`__.

    Groups that would rather run the analysis in-house will find the guidance
    for it in `ViennaRNA training from the developers </training/#viennarna>`__.

  .. container:: blueprint

    .. container:: kicker-sm

      Enquiry

    .. raw:: html

      <form class="contact-form" method="post" id="enquiry"
            action="https://forms.rnaforecast.com/rnaf-accessibility">
        <p class="form-error" id="accessibility-error" role="alert" tabindex="-1">Something was missing or not valid. Please check the fields and send again.</p>
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="acc-name">Name <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="acc-name" name="name"
                 autocomplete="name" required />
        </p>
        <p class="field">
          <label for="acc-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="acc-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="acc-organization">Company or institute</label>
          <input class="input" type="text" id="acc-organization" name="organization"
                 autocomplete="organization" />
        </p>
        <p class="field">
          <label for="acc-modality">Modality <abbr title="required">*</abbr></label>
          <select class="input" id="acc-modality" name="modality" required>
            <option value="">Please choose</option>
            <option value="aso-gapmer">Antisense, RNase H gapmer</option>
            <option value="sirna">siRNA</option>
            <option value="both">Both</option>
            <option value="other">Something else</option>
          </select>
        </p>
        <p class="field">
          <label for="acc-stage">Stage</label>
          <select class="input" id="acc-stage" name="stage">
            <option value="">Please choose</option>
            <option value="choosing-candidates">Selecting candidates before synthesis</option>
            <option value="explaining-results">Explaining the results of a walk</option>
            <option value="second-opinion">Second opinion on an existing analysis</option>
            <option value="other">Other</option>
          </select>
        </p>
        <p class="field">
          <label for="acc-message">Target and question <abbr title="required">*</abbr></label>
          <textarea class="input" id="acc-message" name="message" rows="5" required
                    placeholder="Which transcript, roughly how many candidates, and the decision it feeds."></textarea>
        </p>
        <p class="form-note">You get a reply from Michael T. Wolfinger, usually within two working days. No sequences are needed to agree scope, and none should be sent before transfer has been settled.</p>
        <button class="btn btn-primary btn-block" type="submit">Send the enquiry</button>
        <p class="form-note form-fallback">Problems with the form? Email
          <a href="mailto:hello@rnaforecast.com">hello&#64;rnaforecast.com</a>.</p>
      </form>

.. _who-does-the-work:

Who does the work
-----------------

.. raw:: html

  <div class="portrait">
    <figure class="blueprint">
      <img src="/static/images/mtw.jpg" alt="Michael T. Wolfinger" width="240" height="317" loading="lazy" />
    </figure>
    <div class="portrait-main">
      <h2>Michael T. Wolfinger</h2>
      <p>Co-developer of the ViennaRNA Package, the software in which local folding and
        accessibility were implemented and on which much of this field runs. Twenty-five
        years on RNA structure, folding dynamics and the computational design of functional
        RNAs, with work published in Nature Biotechnology, Nucleic Acids Research and
        Nature Microbiology.</p>
      <p><a href="/about/">About Michael T. Wolfinger</a> · <a href="/publications/">Publications</a></p>
    </div>
  </div>
