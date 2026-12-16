Local AI coding tools
#####################

:title: Local AI coding tools for research groups | RNA Forecast
:slug: training/local-ai-tools
:description: Half-day live demonstration of AI coding agents on locally hosted models, with computational biology examples. Live online, 11 February 2027.
:referrer: no-referrer-when-downgrade
:summary: A half-day live demonstration of AI coding agents running against models hosted on your own hardware, on examples from computational biology. Model and hardware choice, a scientific programming workflow, the agents in use with LM Studio, Ollama and exo, and what leaves the machine under each configuration. Live online on Thursday 11 February 2027, 14:00 to 18:00 Vienna time.
:og_type: website
:hero_class: hero-offer
:hero_kicker: Training
:hero_title: Local AI coding tools for research groups
:hero_lead: See how AI coding agents can support scientific programming using models hosted on your own hardware. In this live demonstration we use computational biology examples to assess what local models can do, how much memory they need and which privacy settings to check.
:hero_facts: Date: Thursday 11 February 2027 | Format: Live online demonstration, one afternoon, 14:00–18:00 Vienna time | Group: At most twelve participants | Price: EUR 290 academic, EUR 590 companies, plus tax
:hero_actions: `Register for 11 February <#register-local-ai>`__ `What it covers <#local-ai-tools>`__

.. _local-ai-tools:

What the session covers
-----------------------

.. container:: split split-prose

  .. container:: spec spec-stack

    .. container:: spec-cell

      .. container:: spec-k

        Hardware and model selection

      Compare the memory requirements of local models on machines with 16, 24, 32
      and 64 GB of memory. We show how to check whether a model can use the tools a
      coding agent needs, rather than trusting the agent's own report, and where
      context size becomes the next limit.

    .. container:: spec-cell

      .. container:: spec-k

        Scientific programming

      Follow a computational biology example involving a script, an analysis
      notebook and tests. We show how to review the changes an agent makes, and how
      ``AGENTS.md`` and ``CLAUDE.md`` hold instructions that last between sessions.

    .. container:: spec-cell

      .. container:: spec-k

        Local coding agents

      See the tools in use with LM Studio, Ollama and exo. The demonstration
      includes Claude Code, OpenAI Codex CLI, OpenCode and pi, shown with the local
      backends each supports, with the limitations of each configuration explained.

    .. container:: spec-cell

      .. container:: spec-k

        Privacy and cost

      Examine which data may leave the machine under different configurations,
      including the telemetry switches. We compare the cost of local hardware with a
      year of spending on hosted models.

  .. container:: split-main

    .. container:: kicker-sm

      Who should attend

    The session is intended for researchers and research software developers who
    want to evaluate local AI coding tools. Some experience with programming will
    help you follow the examples.

    .. container:: kicker-sm

      Format

    This is a live demonstration. The tools run on the instructor's hardware and the
    configurations are explained as we go. Questions are welcome throughout.
    Installing the tools is not covered. The published guides below are the place to
    start for that. The session is updated for every run, because the tools change
    constantly.

    .. container:: kicker-sm

      The guides

    .. container:: bullets

      - `Claude Code with a local model on Apple Silicon <https://michaelwolfinger.com/blog/2026/claude-code-local-llm-apple-silicon/>`__
      - `Claude Code with Ollama <https://michaelwolfinger.com/blog/2026/claude-code-ollama-local-llm/>`__
      - `Codex CLI with LM Studio, Ollama or exo <https://michaelwolfinger.com/blog/2026/codex-cli-local-model-lm-studio-ollama/>`__
      - `Four coding agents against ten local models <https://michaelwolfinger.com/blog/2026/coding-agents-local-models-exo-cluster/>`__
      - `A reproducible data analysis with a local model <https://michaelwolfinger.com/blog/2026/claude-code-scientific-data-analysis/>`__

.. _register-and-price:

Date, price and registration
----------------------------

.. container:: split

  .. container:: split-main

    The first cohort runs live and remote on Thursday 11 February 2027, from 14:00 to
    18:00 Vienna time (CET), European afternoon and North American morning, for at
    most twelve participants.

    .. container:: kicker-sm

      Price

    The launch price per participant is EUR 290 for academic and non-profit research
    institutions and EUR 590 for companies. Prices are net, plus 20 % VAT for
    institutions in Austria and plus applicable tax for institutional customers
    outside Austria.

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

      <form class="contact-form" method="post" id="register-local-ai"
            action="https://forms.rnaforecast.com/rnaf-register-local-ai-tools">
        <p class="form-error" id="register-local-ai-error" role="alert" tabindex="-1">Something was missing or not valid. Please check the fields and send again.</p>
        <input type="hidden" name="cohort" value="2027-02-11" />
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="local-ai-name">Participant <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="local-ai-name" name="name"
                 autocomplete="name" required />
        </p>
        <p class="field">
          <label for="local-ai-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="local-ai-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="local-ai-organization">Institution <abbr title="required">*</abbr></label>
          <input class="input" type="text" id="local-ai-organization" name="organization"
                 autocomplete="organization" required />
        </p>
        <p class="field">
          <label for="local-ai-sector">Institution type <abbr title="required">*</abbr></label>
          <select class="input" id="local-ai-sector" name="sector" required>
            <option value="">Choose one</option>
            <option value="academic">Academic or non-profit research, EUR 290</option>
            <option value="industry">Company, EUR 590</option>
          </select>
        </p>
        <p class="field">
          <label for="local-ai-wish">What would you like to see?</label>
          <textarea class="input" id="local-ai-wish" name="wishes" rows="3"
                    placeholder="A kind of task, a model or an agent you are considering"></textarea>
        </p>
        <p class="form-note">Seats are confirmed by personal reply in the order registrations arrive. Billing details are collected after the seat is confirmed. Cancellation is free up to one month before the course.</p>
        <button class="btn btn-primary btn-block" type="submit">Register for 11 February</button>
        <p class="form-note form-fallback">Problems with the form? Email
          <a href="mailto:hello@rnaforecast.com">hello&#64;rnaforecast.com</a>.</p>
      </form>

.. container:: closing

  Questions about the session, or a group with a specific need:
  `hello@rnaforecast.com <mailto:hello@rnaforecast.com>`__
  or the `contact form </#contact>`__. ViennaRNA training from the developers is on the
  `training page </training/>`__.
