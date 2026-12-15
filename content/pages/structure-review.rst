RNA structure review
####################

:title: RNA structure review, RNA Forecast
:slug: structure-review
:description: Commissioned scientific assessments of a predicted RNA structure, before synthesis or publication. Projects start at EUR 2,500.
:referrer: no-referrer-when-downgrade
:summary: Commissioned scientific assessments of a predicted RNA structure, documented so that they hold up in a manuscript, a grant or a design meeting.
:og_type: website
:hero_class: hero-offer
:hero_kicker: Commissioned assessment
:hero_facts: Fee: From EUR 2,500 | Scope: One question on one sequence or sequence set | Output: A written assessment with a citable methods section | Terms: Scope and fee agreed in writing before work starts
:hero_title: RNA structure review
:hero_lead: A secondary structure prediction takes a second. The decisions built on it, a synthesis run, a mutant series, a figure in a grant, cost months. A commissioned scientific assessment reads the prediction the way a code review reads code, states what is supported and by what, and is documented so that it holds up in a manuscript, a grant or a design meeting.
:hero_actions: `Send an enquiry <#enquiry>`__ `What a review is <#what-a-review-will-contain>`__

.. _what-a-review-will-contain:

What is an RNA structure review
-------------------------------

.. container:: split split-prose

  .. container:: spec spec-stack

    .. container:: spec-cell

      .. container:: spec-k

        Support

      Which helices of the predicted structure are supported, and by what, i.e.
      base pair probabilities, ensemble diversity, suboptimal structures,
      conservation where homologues exist, probing data where there are any.

    .. container:: spec-cell

      .. container:: spec-k

        Ensemble

      Where the ensemble disagrees with the single structure in the figure, and
      whether that disagreement touches the region the question is about.

    .. container:: spec-cell

      .. container:: spec-k

        Next experiment

      Which observation would contradict the interpretation, so that the next
      experiment is chosen to settle something.

    .. container:: spec-cell

      .. container:: spec-k

        Methods

      The methods and software versions, named as in a methods section, so that
      the assessment can be cited.

  .. container:: split-main

    An RNA structure review evaluates computational results with the published
    methods of the field. It answers one defined question about one sequence or
    one set of sequences. The answer is written down so that it can be repeated
    and cited.

    Reviews are commissioned before modified mRNAs go to synthesis, before a
    mutant series designed against a helix, and before a structure figure goes
    into a manuscript or a grant application. They are also commissioned when
    probing data and prediction disagree, and when a design has to keep its
    structure under sequence changes.

    A review is not tertiary structure prediction, wet-lab work, project
    management, or a promise about how the molecule behaves in a cell. It says
    how far the computation carries the question and where the evidence has to
    come from somewhere else.

    The work needs the sequence, the question the structure has to answer, and
    any probing or structural data that already exists. Nothing has to be sent
    before the scope and the transfer have been agreed.

.. _scope-and-pricing:

Scope and pricing
-----------------

.. container:: split

  .. container:: split-main

    Projects start at EUR 2,500. The fee depends on the number and length of the
    sequences, on what experimental data exists and on the analysis the question
    needs. Scope and fee are agreed in writing before work starts. Prices are net,
    plus 20 per cent VAT for institutions in Austria and plus applicable tax
    elsewhere.

    A commission covers one defined question on one sequence or one set of
    sequences, the written document described above, and one round of questions on
    that document after it is delivered.

    A review is not a collaboration and carries no co-authorship. The group keeps
    the document and its results.

    Whether the candidate sites of an antisense or siRNA campaign are open in the
    folded transcript is a separate assessment, under
    `target site accessibility </target-site-accessibility/>`__.

    Groups that would rather learn to do this themselves will find the same
    questions in `ViennaRNA training from the developers </training/#viennarna>`__.

    What a wrong structure costs a project, worked through on real sequences, is in
    `What a wrong RNA structure costs <https://michaelwolfinger.com/blog/2026/what-a-wrong-rna-structure-costs/?utm_source=rnaforecast.com&utm_medium=referral&utm_campaign=structure-review>`__.

  .. container:: blueprint

    .. container:: kicker-sm

      Enquiry

    .. raw:: html

      <form class="contact-form" method="post" id="enquiry"
            action="https://forms.rnaforecast.com/rnaf-structure-review">
        <p class="form-error" id="review-error" role="alert" tabindex="-1">Something was missing or not valid. Please check the fields and send again.</p>
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="review-name">Name <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="review-name" name="name"
                 autocomplete="name" required />
        </p>
        <p class="field">
          <label for="review-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="review-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="review-organization">Company or institute</label>
          <input class="input" type="text" id="review-organization" name="organization"
                 autocomplete="organization" />
        </p>
        <p class="field">
          <label for="review-decision">What rests on it</label>
          <select class="input" id="review-decision" name="decision">
            <option value="">Please choose</option>
            <option value="before-synthesis">Before synthesis or ordering</option>
            <option value="manuscript">A structure figure in a manuscript or grant</option>
            <option value="probing-disagrees">Probing data and prediction disagree</option>
            <option value="design-stability">A design that has to hold its structure</option>
            <option value="other">Other</option>
          </select>
        </p>
        <p class="field">
          <label for="review-budget">Indicative budget (optional)</label>
          <select class="input" id="review-budget" name="budget">
            <option value="">Please choose</option>
            <option value="under-2500">Under EUR 2,500</option>
            <option value="2500-5000">EUR 2,500 to 5,000</option>
            <option value="5000-10000">EUR 5,000 to 10,000</option>
            <option value="above-10000">Above EUR 10,000</option>
            <option value="to-be-determined">Still to be determined</option>
          </select>
        </p>
        <p class="field">
          <label for="review-message">Molecule and question <abbr title="required">*</abbr></label>
          <textarea class="input" id="review-message" name="message" rows="5" required
                    placeholder="Which sequence or sequences, the question the structure has to answer, and any probing data that exists."></textarea>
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
      <p>Computational RNA biologist and co-developer of the ViennaRNA Package. His
        research covers RNA structure, folding dynamics, viral RNA biology and the
        computational design of functional RNAs. He has taught computational RNA
        biology at universities in Austria and Germany for more than two decades.</p>
      <p><a href="/about/">About Michael T. Wolfinger</a> · <a href="/publications/">Publications</a></p>
    </div>
  </div>
