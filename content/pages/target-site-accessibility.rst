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
:hero_actions: `Send a transcript <#enquiry>`__ `What it delivers <#what-you-get-back>`__

.. _what-you-get-back:

What is a target site accessibility assessment
----------------------------------------------

.. container:: split split-prose

  .. container:: spec spec-stack

    .. container:: spec-cell

      .. container:: spec-k

        Accessibility

      The accessibility of each site, i.e. the probability that the whole site
      is unpaired in the ensemble of the full-length transcript, not of a
      fragment cut around it.

    .. container:: spec-cell

      .. container:: spec-k

        Opening cost

      The opening cost in kcal/mol that has to be paid before hybridisation.

    .. container:: spec-cell

      .. container:: spec-k

        Percentile

      Its percentile against every possible site of that length in that
      transcript, so a number can be read against the spread it came from.

    .. container:: spec-cell

      .. container:: spec-k

        Closed fraction

      A flag on candidates in the closed fraction, where the structure argues
      against spending a synthesis slot whatever the composition rules say.

    .. container:: spec-cell

      .. container:: spec-k

        Transcript

      The transcript that was folded and why, which decides the answer when a
      gene has several annotated ends or splice forms.

    .. container:: spec-cell

      .. container:: spec-k

        Methods

      Methods and software versions, written as a methods section, so the
      numbers can be reproduced and cited.

    .. container:: spec-cell

      .. container:: spec-k

        Limits

      The limits for this molecule, and the observation that would contradict
      the reading.

  .. container:: split-main

    A target site accessibility assessment asks whether each candidate site is
    open in the folded transcript. Every candidate is reported against every
    other site of the same length in that transcript, so the ranking describes
    the target rather than the oligonucleotide.

    Composition filters, melting temperature and specificity screens all
    describe the antisense oligonucleotide (ASO). None of them says whether the
    site can be reached, which is a property of the target's secondary
    structure. For an RNase H-dependent gapmer that gap is expensive, because
    the oligonucleotide has to hybridise on its own before the enzyme has a
    substrate to cut.

    A walk of two hundred candidates spends a large part of its synthesis budget
    on sites that were closed before the first plate was made. Taking the closed
    fraction out first changes what the same budget buys.

    Assessments are commissioned before a synthesis batch is committed, after a
    walk when the hit pattern needs a structural explanation, when the target is
    GC-rich and the composition rules no longer separate the candidates, and
    when a partner or an internal committee asks why these sites and not others.

    The work needs the transcript and the candidate list. Nothing has to be sent
    before the scope and the transfer have been agreed.

    The measurement behind the figures above, with the siRNA comparison that
    shows the effect is specific to RNase H chemistry, is in
    `Where a gapmer binds decides whether it works <https://michaelwolfinger.com/blog/2027/gapmer-target-accessibility/?utm_source=rnaforecast.com&utm_medium=referral&utm_campaign=accessibility>`__.

.. _scope-and-pricing:

Scope and pricing
-----------------

.. container:: split

  .. container:: split-main

    A standard assessment covers one transcript and up to fifty candidates, for
    EUR 3,500. A full walk of up to 250 candidates on one transcript is
    EUR 6,000. Several transcripts, or a comparison across isoforms, are quoted.
    Prices are net, plus 20 per cent VAT for institutions in Austria and plus
    applicable tax elsewhere.

    Scope is agreed in writing before work starts, and that written offer states
    what the assessment covers for your target.

    Groups that would rather run the analysis in-house will find the guidance
    for it in `ViennaRNA training from the developers </training/#viennarna>`__.

  .. container:: blueprint

    .. container:: kicker-sm

      Send a transcript

    .. raw:: html

      <form class="contact-form" method="post" id="enquiry"
            action="https://forms.rnaforecast.com/rnaf-accessibility">
        <p class="form-error" id="accessibility-error">Something was missing or not valid. Please check the fields and send again.</p>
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
