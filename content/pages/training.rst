Training
########

:title: ViennaRNA training from the developers | RNA Forecast
:slug: training
:description: ViennaRNA training from the developers. The base module covers folding and the ensemble. Advanced modules follow, dates in the week of 7 December.
:referrer: no-referrer-when-downgrade
:summary: ViennaRNA training from the developers, for research groups and individual researchers, live and remote. The first module, Folding and the ensemble, covers the nearest neighbour model, the folding algorithms, partition function folding, pair probabilities and which of MFE, centroid and MEA to report. Advanced modules are in preparation. Dates for the first modules are published in the week of 7 December.
:og_type: website
:hero_kicker: Training
:hero_title: Hands-on training for research groups
:hero_lead: RNA Forecast is preparing two hands-on formats for research groups, remote or on site. Dates for the first ViennaRNA modules are published in the week of 7 December. Whoever joins one of the waitlists hears them first.
:hero_actions: `Join the ViennaRNA waitlist <#viennarna-waitlist>`__ `Join the local AI waitlist <#waitlist>`__

.. container:: lead

  Michael T. Wolfinger has taught computational RNA biology since 2005, in
  university courses at the University of Vienna, the University of Freiburg
  and FH Campus Wien, and in invited workshops for research teams. The formats
  below were developed out of that teaching experience. Work in the trainings is done on real
  sequences and participants leave able to run  analyses on their own.

.. _viennarna:

ViennaRNA training from the developers
--------------------------------------

.. container:: kicker

  In preparation

.. container:: split

  .. container:: split-main

    The ViennaRNA training is built as a series of modules that can be taken in any order.
    Dates for the first modules go out in the week of 7 December 2026.

    The series opens with a base module, Folding and the ensemble, which stays on
    secondary structure and the Boltzmann ensemble and goes into both properly.
    By the end of the course, you can take an RNA sequence, fold it, and say which
    parts of the answer the calculation supports and which are one possibility among many.
    Learning to make that judgement, and to defend it to a reviewer, is the content
    of the module:

    - How a secondary structure is written down and drawn. Dot bracket notation, the
      other representations in common use, drawings with ``RNAplot``, and what a single
      clean diagram hides.
    - What ``RNAfold`` actually computes. The nearest neighbour energy model, the
      assumptions that make the calculation possible at all, and the dynamic programming
      underneath it, from Nussinov to Zuker.
    - Why one structure is not the answer. Partition function folding, pair
      probabilities and the dot plot, which is where a well supported helix becomes
      visibly different from a guess.
    - Which of the answers to report. The reliability measures the programs already
      produce, and MFE against centroid against MEA for a given question.

    Participants leave with the worked examples and the commands that produced them,
    which they can follow again on their own sequences.

    ..  The base module is suited for people who already meet structure predictions
        in their work and want to read them properly. Experimental RNA labs adding
        computational depth, doctoral programmes, biotech teams working on mRNA,
        siRNA or structured RNA, computational groups and tool developers.

    The open cohort runs live and remote, over two afternoons of three and a half hours,
    European afternoon and North American morning, in small groups of 4 to 6 participants.
    
    ..  In-house training for one group runs as a full day, remote or on site.
        Materials stay with the participants.

    Beyond the base module, advanced courses are in preparation and will be announced through December and January:

    ..  The base module is the recommended starting point without being a prerequisite,
        so every advanced module opens with a short ``RNAfold`` primer for anyone who
        has not attended it. Four are planned, in the order they are likely to run.

    - Experimental data in the model, and what chemical probing does and does not settle.
    - Accessibility and RNA–RNA interaction, for siRNA, antisense and miRNA target sites.
    - Long RNAs and comparative evidence, for viral genomes and conserved elements.
    - Suboptimal structures and folding landscapes.

    .. Held back for the pre-announcement, restore when the dates are published.

       Four things stay outside every course. Tertiary structure prediction. Wet-lab work,
       including probing library preparation. Building or engineering an analysis pipeline.
       Design methodology, meaning how to arrive at a construct, as distinct from how to
       read what a prediction says about one. The courses cover how far secondary structure
       and ensembles carry a question before those become necessary.

       An `RNA structure review </structure-review/>`__ is a separate service. Somebody who
       already has one specific molecule and a decision resting on it will get more from a
       review than from any course.

       The worked examples are set in advance, because an introduction needs cases chosen
       to make each point cleanly. Questions about your own molecule are welcome throughout.

    Free material on the topic, in reading order on the
    `ViennaRNA in practice <https://michaelwolfinger.com/rna-structure-prediction/>`__
    page:
    `RNAfold and the ensemble <https://michaelwolfinger.com/blog/2026/rnafold-in-practice/>`__,
    `SHAPE and chemical probing data <https://michaelwolfinger.com/blog/2026/How-to-Interpret-SHAPE-and-Chemical-Probing-Data-for-RNA-Structure-Decisions/>`__,
    `RNAplfold and accessibility <https://michaelwolfinger.com/blog/2026/rnaplfold-accessibility/>`__,
    the `ViennaRNA 2.8.0 release note <https://michaelwolfinger.com/blog/2026/viennarna-2-8-0/>`__
    and the `RNA structure glossary <https://michaelwolfinger.com/glossary/>`__.

  .. container:: blueprint

    .. container:: kicker-sm

      Waitlist

    .. raw:: html

      <form class="contact-form" method="post" id="viennarna-waitlist"
            action="https://forms.rnaforecast.com/rnaf-waitlist-viennarna">
        <p class="form-error" id="viennarna-error">Something was missing or not valid. Please check the fields and send again.</p>
        <input type="hidden" name="topic" value="viennarna" />
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="viennarna-name">Name</label>
          <input class="input" type="text" id="viennarna-name" name="name"
                 autocomplete="name" />
        </p>
        <p class="field">
          <label for="viennarna-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="viennarna-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="viennarna-organization">Affiliation</label>
          <input class="input" type="text" id="viennarna-organization" name="organization"
                 autocomplete="organization" placeholder="Institute, company or group" />
        </p>
        <p class="field">
          <label for="viennarna-role">You are</label>
          <select class="input" id="viennarna-role" name="role">
            <option value="">Choose one</option>
            <option value="experimental-lab">An experimental lab</option>
            <option value="computational-group">A computational group</option>
            <option value="biotech-industry">Biotech or industry</option>
            <option value="doctoral-programme">A doctoral programme or course</option>
            <option value="tool-developer">A tool developer</option>
            <option value="other">Something else</option>
          </select>
        </p>
        <p class="field">
          <label for="viennarna-format">Preferred format</label>
          <select class="input" id="viennarna-format" name="format">
            <option value="">No preference yet</option>
            <option value="remote">Remote</option>
            <option value="on-site">On site</option>
            <option value="either">Either</option>
          </select>
        </p>
        <p class="field">
          <label for="viennarna-group">Who would attend</label>
          <select class="input" id="viennarna-group" name="group">
            <option value="">Not sure yet</option>
            <option value="just-me">Just me</option>
            <option value="2-5">2 to 5 people</option>
            <option value="6-12">6 to 12 people</option>
            <option value="more-than-12">More than 12</option>
          </select>
        </p>
        <p class="field">
          <label for="viennarna-wish">What should it cover?</label>
          <textarea class="input" id="viennarna-wish" name="wishes" rows="3"
                    placeholder="Your sequences, your questions, the methods you want to see"></textarea>
        </p>
        <p class="form-note">You get one e-mail when a date is fixed and nothing else, and a reply to that e-mail takes you off the list.</p>
        <button class="btn btn-primary btn-block" type="submit">Join the ViennaRNA waitlist</button>
        <p class="form-note form-fallback">Problems with the form? Email
          <a href="mailto:hello@rnaforecast.com">hello&#64;rnaforecast.com</a>.</p>
      </form>

.. _local-ai-tools:

Local AI coding tools for research groups and small teams
---------------------------------------------------------

.. container:: kicker

  In preparation

.. container:: split

  .. container:: split-main

    The setup guides this course is built on are published and maintained on
    michaelwolfinger.com. The course itself is in preparation and will run as
    a live half-day cohort, updated for every run because the tools change
    monthly.

    A scientist's workshop on running coding agents, Claude Code, OpenAI
    Codex CLI, OpenCode and pi, against models that run on your own hardware
    with LM Studio, Ollama or an exo cluster across several machines, on Apple
    Silicon and on Linux with NVIDIA or AMD GPUs, with notes for Windows. For
    research groups and small teams whose unpublished data, manuscripts and code must
    not leave the machine.

    Every participant leaves with a working setup on their own laptop or against the
    group's server, and with the judgement to keep it working as the tools change.

    - Hardware and model choice. What fits in 16, 24, 32 and 64 GB with measured memory
      needs, tool calling as the property that decides whether a model is usable at all
      and how to check it instead of trusting the agent's report, and context size as
      the second limit.
    - Setup on macOS and Linux, with the differences on Windows. LM Studio, Ollama, the
      environment variables, and the context length that breaks most sessions.
    - A research workflow. Scripts and analysis notebooks, tests as the safety net,
      ``AGENTS.md`` and ``CLAUDE.md`` for durable instructions, reading diffs.
    - Where local models fall short of hosted ones, how that shows up in practice, and
      how to work around it.
    - Privacy and cost. What leaves the machine under each configuration, the telemetry
      switches, and what a GPU box costs against a year of API spend.

    Participants need a laptop with 16 GB or more, or access to a group machine, and
    some comfort with a terminal. The cohort runs live for half a day, 6 to 12
    participants, remote or on site.

    The guides:
    `Claude Code with a local model on Apple Silicon <https://michaelwolfinger.com/blog/2026/claude-code-local-llm-apple-silicon/>`__,
    `Claude Code with Ollama <https://michaelwolfinger.com/blog/2026/claude-code-ollama-local-llm/>`__,
    `Codex CLI with LM Studio, Ollama or exo <https://michaelwolfinger.com/blog/2026/codex-cli-local-model-lm-studio-ollama/>`__,
    `four coding agents against ten local models <https://michaelwolfinger.com/blog/2026/coding-agents-local-models-exo-cluster/>`__
    and `a reproducible data analysis with a local model <https://michaelwolfinger.com/blog/2026/claude-code-scientific-data-analysis/>`__.

  .. container:: blueprint

    .. container:: kicker-sm

      Waitlist

    .. raw:: html

      <form class="contact-form" method="post" id="waitlist"
            action="https://forms.rnaforecast.com/rnaf-waitlist-local-ai-tools">
        <p class="form-error" id="local-ai-tools-error">Something was missing or not valid. Please check the fields and send again.</p>
        <input type="hidden" name="topic" value="local-ai-tools" />
        <input class="hp" type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" />
        <p class="field">
          <label for="local-ai-tools-name">Name</label>
          <input class="input" type="text" id="local-ai-tools-name" name="name"
                 autocomplete="name" />
        </p>
        <p class="field">
          <label for="local-ai-tools-email">Email <abbr title="required">*</abbr></label>
          <input class="input" type="email" id="local-ai-tools-email" name="email"
                 autocomplete="email" required />
        </p>
        <p class="field">
          <label for="local-ai-tools-organization">Affiliation</label>
          <input class="input" type="text" id="local-ai-tools-organization" name="organization"
                 autocomplete="organization" placeholder="Institute, company or group" />
        </p>
        <p class="field">
          <label for="local-ai-tools-role">You are</label>
          <select class="input" id="local-ai-tools-role" name="role">
            <option value="">Choose one</option>
            <option value="experimental-lab">An experimental lab</option>
            <option value="computational-group">A computational group</option>
            <option value="biotech-industry">Biotech or industry</option>
            <option value="doctoral-programme">A doctoral programme or course</option>
            <option value="tool-developer">A tool developer</option>
            <option value="other">Something else</option>
          </select>
        </p>
        <p class="field">
          <label for="local-ai-tools-format">Preferred format</label>
          <select class="input" id="local-ai-tools-format" name="format">
            <option value="">No preference yet</option>
            <option value="remote">Remote</option>
            <option value="on-site">On site</option>
            <option value="either">Either</option>
          </select>
        </p>
        <p class="field">
          <label for="local-ai-tools-group">Who would attend</label>
          <select class="input" id="local-ai-tools-group" name="group">
            <option value="">Not sure yet</option>
            <option value="just-me">Just me</option>
            <option value="2-5">2 to 5 people</option>
            <option value="6-12">6 to 12 people</option>
            <option value="more-than-12">More than 12</option>
          </select>
        </p>
        <p class="field">
          <label for="local-ai-tools-wish">What should it cover?</label>
          <textarea class="input" id="local-ai-tools-wish" name="wishes" rows="3"
                    placeholder="Your hardware, your workflow, what must stay on the machine"></textarea>
        </p>
        <p class="form-note">You get one e-mail when a date is fixed and nothing else, and a reply to that e-mail takes you off the list.</p>
        <button class="btn btn-primary btn-block" type="submit">Join the local AI tools waitlist</button>
        <p class="form-note form-fallback">Problems with the form? Email
          <a href="mailto:hello@rnaforecast.com">hello&#64;rnaforecast.com</a>.</p>
      </form>

.. container:: closing

  Questions about either format, or a group with a specific need:
  `hello@rnaforecast.com <mailto:hello@rnaforecast.com>`__
  or the `contact form </#contact>`__.
