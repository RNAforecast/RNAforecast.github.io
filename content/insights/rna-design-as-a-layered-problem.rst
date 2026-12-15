..
   GENERATED FILE — DO NOT EDIT DIRECTLY.
   Every word below comes from the canonical scientific source:
     insights/rna-design-as-a-layered-problem/manuscript.tex
     insights/rna-design-as-a-layered-problem/references.bib
     insights/rna-design-as-a-layered-problem/metadata.yaml
   Edit those and run: make insight-web SLUG=rna-design-as-a-layered-problem
   An edit made here is lost on the next build, and CI fails when this file
   does not match what the sources produce.
   Generated with pandoc 3.14.

RNA Design as a Layered Problem
###############################

:subtitle: What changes when the folding calculation is no longer the hard part
:slug: rna-design-as-a-layered-problem
:date: 2026-11-08
:modified: 2026-11-08
:author: Michael T. Wolfinger
:status: draft
:description: RNA design rests on several models at once: ensemble, accessibility, kinetics, chemistry, cellular context. Where they disagree, and why.
:summary: Folding calculations now run inside design software, and the hard part has moved. An RNA design question sits on several models with different assumptions and no shared uncertainty, and combining them is where the scientific judgement now lies.
:bib_abstract: Thermodynamic RNA folding has become embedded infrastructure. Partition function calculations run inside general-purpose design environments, linear-time approximations fold full-length mRNAs in seconds, and three-dimensional prediction is available as a service. The questions that RNA design actually poses, however, rarely map onto one such calculation. Whether a target site can be bound, whether a construct will be stable, whether a designed switch will switch, each rests on several models at once: the thermodynamic ensemble, accessibility, folding kinetics, the chemistry of modified nucleotides, and the cellular context in which the molecule folds. This perspective sets out those layers, shows with published examples where they disagree, and argues that they share no common measure of uncertainty. As the calculation becomes routine, the scientific work moves to selecting the layer a question belongs to, stating the model and the sequence context used, judging a computed difference against the spread among comparable sequences, and naming the observation that would contradict the interpretation.
:tags: RNA structure, RNA design, RNA folding kinetics, accessibility, computational RNA biology
:version: 1.0
:series: RNA Forecast Insights
:number: 2
:license: CC BY 4.0

.. container:: lead

   For most of the history of computational RNA biology, the folding calculation was the hard part. Obtaining a partition function over a long sequence, with the right parameters, in a tolerable amount of time, was itself the work. That is no longer where the difficulty lies. A structure prediction is something a design environment now performs in the background, and the question a project has to answer almost never corresponds to one such calculation.

An RNA design question of practical interest, i.e. whether a target site will
be bound, whether a construct will be stable, whether a switch will switch,
sits on top of several distinct models. Each has its own assumptions,
parameters, error behaviour and experimental grounding. They are usually run
separately and reported separately. A design decision needs a statement about
the molecule, and arriving at one requires deciding how the layers relate.

The folding calculation has become infrastructure
=================================================

Thermodynamic folding has been a solved engineering problem for some time. The
partition function over secondary structures [#mccaskill1990]_ gives base
pair probabilities rather than a single fold, and implementations have been
available as libraries for two decades [#viennarna2011]_. What has changed
recently is scale and packaging. Folding that scaled cubically with length now has a linear-time
approximation that constrains neither the output structure nor the sequence
length [#huang2019]_, and codon usage and folding stability have
been optimised jointly across the space of synonymous sequences for complete
vaccine antigens [#zhang2023]_. Three-dimensional prediction has moved the
same way, with general structure prediction systems [#abramson2024]_ and
RNA-specific deep learning models [#shen2024]_ available as services.

Running the calculation therefore no longer distinguishes anyone. A design
environment can fold every candidate, report an energy, draw a dot plot and
rank variants without a specialist being involved at any point. This is a real
gain. The difficulty has moved somewhere else.

A design question rarely maps onto a single calculation
=======================================================

Consider a question as ordinary as whether an antisense oligonucleotide will
reach its site. Answering it involves at least the following, and these are
different models rather than different outputs of one model.

*The thermodynamic ensemble.* At finite temperature an RNA populates many
structures, and the quantity of interest is a distribution rather than the
lowest-energy fold [#mccaskill1990]_ [#ding2003]_. Pair probabilities and
ensemble diversity describe how concentrated that distribution
is [#mathews2004]_.

*Accessibility.* Whether a site can be bound depends on the free energy
cost of opening it, computed from local pair probabilities rather than read
off a structure [#muckstein2006]_. The weight of this layer is
established. Accounting for target site accessibility improved siRNA
design [#tafer2008]_, accessibility is part of microRNA target
recognition [#kertesz2007]_, and the effect on antisense efficacy in cells
was reported long before such calculations were routine [#vickers2000]_.

*Kinetics.* A molecule reaches its structures in time, so what is
available during synthesis is not always what is available at equilibrium.
Cotranscriptional folding has been resolved at nucleotide resolution for a
riboswitch [#watters2016]_ and followed through transcriptional
intermediates by NMR [#helmling2017]_. Where a ligand is involved, folding
and binding have to be treated together [#wolfinger2018]_, and the
landscape itself changes as the chain grows [#hofacker2010]_.

*Chemistry.* Therapeutic RNA is rarely made of the four standard
nucleotides. Nearest neighbour parameters were derived for unmodified
RNA [#nndb2024]_. Parameters now exist for several modifications,
including N\ :sup:`6`-methyladenosine [#szabat2022]_,
inosine [#wright2007]_, pseudouridine [#shabangu2026psi]_ and
N\ :sup:`1`-methylpseudouridine [#kierzek2026m1psi]_, and
modification-specific corrections can be applied in
calculation [#varenyk2023]_. Coverage is uneven, so a prediction inherits
the gaps.

*Cellular context.* Structures measured inside cells differ from
structures of the same molecules refolded in vitro [#rouskin2014]_.
Ensemble mapping combined with covariation analysis in living cells identifies
regulatory switches that equilibrium folding of the sequence alone does not
single out [#borovska2026]_.

Any of these layers can be computed. A design question needs them combined,
and nothing in the output of one layer says how to combine it with another.

Where the layers disagree
=========================

The layers are not refinements of one another. They answer different
questions, and a project that treats the first available answer as the answer
will sometimes be wrong in a way that no amount of precision within that layer
can reveal.

Accessibility against kinetics is the clearest case. A site can be open in the
equilibrium ensemble and sequestered during transcription, because the
upstream sequence folds first and a competing helix forms before the site
exists [#watters2016]_ [#wolfinger2018]_. An equilibrium accessibility profile
cannot show this, nor does it give any sign when it happens.

Accessibility also depends on what the calculation is given. Pair
probabilities for a long RNA are computed in windows, and the window and the
maximum base pair span change the result. Local folding outperformed global
folding against probing data, a span near 150 nucleotides balanced correct
pairs against spurious long-range ones, and artificial sequence ends introduce
errors that shrink only when the window is set well beyond the
span [#lange2012]_. A region cut out of its transcript is therefore not the
same object as the region in place, and its first nucleotides are the ones
that look most freely available.

The chemical layer can invalidate the thermodynamic one outright. An mRNA drug
substance may be fully substituted with
N\ :sup:`1`-methylpseudouridine while the energy model applied during
design was parameterised for uridine. The calculation still runs, the numbers
still carry two decimal places, and the molecule they describe is not the
molecule that will be made.

The layers have no shared uncertainty
=====================================

Each layer carries error of a different kind. The thermodynamic layer has
parameter uncertainty that is reasonably well characterised for standard
nucleotides and poorly characterised outside them. The kinetic layer adds
assumptions about transcription rate and move set. Probing data add an
experimental measurement and a conversion from reactivity to structural
restraint, which is itself a modelling choice with several published
alternatives [#deigan2009]_ [#lorenz2016]_. The chemical layer inherits
whatever the parameterisation covers.

These uncertainties are not commensurable. Combining the layers does not
combine them. There is no joint posterior over an RNA design. A pipeline that
presents its output as though there were hides the uncertainty the decision
rests on.

Machine learning changes the shape of the problem without removing it. Models
trained on known structures can score well on standard benchmarks while
learning the composition of the training set rather than the rules of folding.
Tested on synthetic data with known properties, the better architectures
reproduced many but not all structural constraints. Most clearly, the number
of predicted base pairs grew quadratically with sequence length, which no
secondary structure can do [#flamm2022]_. A learned model can be an
excellent approximation of a calculation and still carry an error that is
invisible in the metric by which it was selected.

Where the specialist work moves
===============================

If the calculation is free and the layers are many, the scarce skills are the
ones that connect them.

.. container:: blueprint chain

   #. choosing which layer the question belongs to

   #. stating the model, the parameters and the sequence context used

   #. deciding whether a computed difference exceeds the variation among comparable sequences

   #. naming the observation that would contradict the interpretation

The third step is the one most often skipped. A difference in ensemble free
energy between two variants means little without a sense of how much two
arbitrary synonymous variants of the same construct differ, and that
comparison is cheap to compute and rarely reported. The fourth separates an
analysis from a decoration. A structural argument that no experiment could
contradict has not entered the project.

None of this is new as scientific practice. It is new as a division of labour.
When folding was expensive, the specialist was the person who could run it,
and the interpretation came with the calculation because the same person did
both. When folding is a library call made by software, the interpretation is
the part that is missing by default.

That missing part deserves a name, so that it can be asked for and planned
for. I call it an *RNA structure review*. It is a written judgement on a
predicted structure before anything is built on it, stating which helices are
supported and by what evidence, where the ensemble disagrees with the single
structure, which of the layers above the question actually belongs to, what
the model does not contain, and which observation would contradict the
interpretation. The analogy is to a code review or a design review. A review
adds no calculation. It adds a reader who is accountable for the reading, and a
written record that the next person can follow on the next construct.

What this does not do
=====================

None of this makes integrated design environments a problem, nor does every
RNA design need a specialist. Many
questions genuinely are single-layer questions, and a calculation that software performs
correctly is better than one performed badly by hand.

It also does not claim that the layers can be unified. Nothing presented here
combines thermodynamics, kinetics, chemistry and cellular context into one
model with one error bar, and no such framework should be expected soon. The
honest position is that an RNA design rests on several models that have to be
selected, run and interpreted in a defensible order, and that the order and
the interpretation are scientific decisions in their own right.

What follows for practice is modest and specific. State which layer answers
the question. State the sequence context the calculation was given. Compare
the predicted effect against the spread among comparable sequences. Say what
would falsify the reading. For thirty years the calculation was the hard
part. It no longer is.



References
==========

.. container:: refs

  .. [#mccaskill1990] McCaskill JS. The equilibrium partition function and
     base pair binding probabilities for RNA secondary structure.
     *Biopolymers* 29:1105–1119 (1990).
     `doi:10.1002/bip.360290621 <https://doi.org/10.1002/bip.360290621>`__
  .. [#viennarna2011] Lorenz R, Bernhart SH, Höner zu Siederdissen C, et al.
     ViennaRNA package 2.0. *Algorithms for Molecular Biology* 6:26 (2011).
     `doi:10.1186/1748-7188-6-26 <https://doi.org/10.1186/1748-7188-6-26>`__
  .. [#huang2019] Huang L, Zhang H, Deng D, et al. LinearFold: Linear-time
     approximate RNA folding by 5’-to-3’ dynamic programming and beam search.
     *Bioinformatics* 35(14):i295–i304 (2019).
     `doi:10.1093/bioinformatics/btz375 <https://doi.org/10.1093/bioinformatics/btz375>`__
  .. [#zhang2023] Zhang H, Zhang L, Lin A, et al. Algorithm for optimized mRNA
     design improves stability and immunogenicity. *Nature* 621:396–403
     (2023).
     `doi:10.1038/s41586-023-06127-z <https://doi.org/10.1038/s41586-023-06127-z>`__
  .. [#abramson2024] Abramson J, Adler J, Dunger J, et al. Accurate structure
     prediction of biomolecular interactions with AlphaFold 3. *Nature*
     630:493–500 (2024).
     `doi:10.1038/s41586-024-07487-w <https://doi.org/10.1038/s41586-024-07487-w>`__
  .. [#shen2024] Shen T, Hu Z, Sun S, et al. Accurate RNA 3D structure
     prediction using a language model-based deep learning approach. *Nature
     Methods* 21:2287–2298 (2024).
     `doi:10.1038/s41592-024-02487-0 <https://doi.org/10.1038/s41592-024-02487-0>`__
  .. [#ding2003] Ding Y, Lawrence CE. A statistical sampling algorithm for RNA
     secondary structure prediction. *Nucleic Acids Research* 31:7280–7301
     (2003).
     `doi:10.1093/nar/gkg938 <https://doi.org/10.1093/nar/gkg938>`__
  .. [#mathews2004] Mathews DH. Using an RNA secondary structure partition
     function to determine confidence in base pairs predicted by free energy
     minimization. *RNA* 10:1178–1190 (2004).
     `doi:10.1261/rna.7650904 <https://doi.org/10.1261/rna.7650904>`__
  .. [#muckstein2006] Mückstein U, Tafer H, Hackermüller J, et al.
     Thermodynamics of RNA–RNA binding. *Bioinformatics* 22(10):1177–1182
     (2006).
     `doi:10.1093/bioinformatics/btl024 <https://doi.org/10.1093/bioinformatics/btl024>`__
  .. [#tafer2008] Tafer H, Ameres SL, Obernosterer G, et al. The impact of
     target site accessibility on the design of effective siRNAs. *Nature
     Biotechnology* 26:578–583 (2008).
     `doi:10.1038/nbt1404 <https://doi.org/10.1038/nbt1404>`__
  .. [#kertesz2007] Kertesz M, Iovino N, Unnerstall U, Gaul U, Segal E. The
     role of site accessibility in microRNA target recognition. *Nature
     Genetics* 39:1278–1284 (2007).
     `doi:10.1038/ng2135 <https://doi.org/10.1038/ng2135>`__
  .. [#vickers2000] Vickers TA, Wyatt JR, Freier SM. Effects of RNA secondary
     structure on cellular antisense activity. *Nucleic Acids Research*
     28:1340–1347 (2000).
     `doi:10.1093/nar/28.6.1340 <https://doi.org/10.1093/nar/28.6.1340>`__
  .. [#watters2016] Watters KE, Strobel EJ, Yu AM, Lis JT, Lucks JB.
     Cotranscriptional folding of a riboswitch at nucleotide resolution.
     *Nature Structural & Molecular Biology* 23:1124–1131 (2016).
     `doi:10.1038/nsmb.3316 <https://doi.org/10.1038/nsmb.3316>`__
  .. [#helmling2017] Helmling C, Wacker A, Wolfinger MT, et al. NMR structural
     profiling of transcriptional intermediates reveals riboswitch regulation
     by metastable RNA conformations. *Journal of the American Chemical
     Society* 139(7):2647–2656 (2017).
     `doi:10.1021/jacs.6b10429 <https://doi.org/10.1021/jacs.6b10429>`__
  .. [#wolfinger2018] Wolfinger MT, Flamm C, Hofacker IL. Efficient
     computation of co-transcriptional RNA–ligand interaction dynamics.
     *Methods* 143:70–76 (2018).
     `doi:10.1016/j.ymeth.2018.04.036 <https://doi.org/10.1016/j.ymeth.2018.04.036>`__
  .. [#hofacker2010] Hofacker IL, Flamm C, Heine C, et al. BarMap: RNA folding
     on dynamic energy landscapes. *RNA* 16(7):1308–1316 (2010).
     `doi:10.1261/rna.2093310 <https://doi.org/10.1261/rna.2093310>`__
  .. [#nndb2024] Mittal A, Turner DH, Mathews DH. NNDB: An expanded database
     of nearest neighbor parameters for predicting stability of nucleic acid
     secondary structures. *Journal of Molecular Biology* 436:168549 (2024).
     `doi:10.1016/j.jmb.2024.168549 <https://doi.org/10.1016/j.jmb.2024.168549>`__
  .. [#szabat2022] Szabat M, Prochota M, Kierzek R, Kierzek E, Mathews DH. A
     test and refinement of folding free energy nearest neighbor parameters
     for RNA including N6-methyladenosine. *Journal of Molecular Biology*
     434:167632 (2022).
     `doi:10.1016/j.jmb.2022.167632 <https://doi.org/10.1016/j.jmb.2022.167632>`__
  .. [#wright2007] Wright DJ, Rice JL, Yanker DM, Znosko BM. Nearest neighbor
     parameters for inosine-uridine pairs in RNA duplexes. *Biochemistry*
     46:4625–4634 (2007).
     `doi:10.1021/bi0616910 <https://doi.org/10.1021/bi0616910>`__
  .. [#shabangu2026psi] Shabangu TS, Kierzek E, Arteaga S, et al. Nearest
     neighbor parameters for estimating the folding stability of RNA including
     pseudouridine. *bioRxiv* (2026). Preprint.
     `doi:10.64898/2026.05.16.725682 <https://doi.org/10.64898/2026.05.16.725682>`__
  .. [#kierzek2026m1psi] Kierzek E, Shabangu TS, Hiltke OM, et al. RNA folding
     nearest neighbor parameters including the modification
     1-methyl-pseudouridine. *bioRxiv* (2026). Preprint.
     `doi:10.64898/2026.04.09.717343 <https://doi.org/10.64898/2026.04.09.717343>`__
  .. [#varenyk2023] Varenyk Y, Spicher T, Hofacker IL, Lorenz R. Modified RNAs
     and predictions with the ViennaRNA Package. *Bioinformatics*
     39(11):btad696 (2023).
     `doi:10.1093/bioinformatics/btad696 <https://doi.org/10.1093/bioinformatics/btad696>`__
  .. [#rouskin2014] Rouskin S, Zubradt M, Washietl S, Kellis M, Weissman JS.
     Genome-wide probing of RNA structure reveals active unfolding of mRNA
     structures in vivo. *Nature* 505:701–705 (2014).
     `doi:10.1038/nature12894 <https://doi.org/10.1038/nature12894>`__
  .. [#borovska2026] Borovská I, Zhang C, Dülk S-LJ, et al. Identification of
     conserved RNA regulatory switches in living cells using RNA secondary
     structure ensemble mapping and covariation analysis. *Nature
     Biotechnology* 44(6):989–1001 (2026).
     `doi:10.1038/s41587-025-02739-0 <https://doi.org/10.1038/s41587-025-02739-0>`__
  .. [#lange2012] Lange SJ, Maticzka D, Möhl M, et al. Global or local?
     Predicting secondary structure and accessibility in mRNAs. *Nucleic Acids
     Research* 40(12):5215–5226 (2012).
     `doi:10.1093/nar/gks181 <https://doi.org/10.1093/nar/gks181>`__
  .. [#deigan2009] Deigan KE, Li TW, Mathews DH, Weeks KM. Accurate
     SHAPE-directed RNA structure determination. *Proceedings of the National
     Academy of Sciences USA* 106:97–102 (2009).
     `doi:10.1073/pnas.0806929106 <https://doi.org/10.1073/pnas.0806929106>`__
  .. [#lorenz2016] Lorenz R, Luntzer D, Hofacker IL, Stadler PF, Wolfinger MT.
     SHAPE directed RNA folding. *Bioinformatics* 32:145–147 (2016).
     `doi:10.1093/bioinformatics/btv523 <https://doi.org/10.1093/bioinformatics/btv523>`__
  .. [#flamm2022] Flamm C, Wielach J, Wolfinger MT, et al. Caveats to deep
     learning approaches to RNA secondary structure prediction. *Frontiers in
     Bioinformatics* 2:835422 (2022).
     `doi:10.3389/fbinf.2022.835422 <https://doi.org/10.3389/fbinf.2022.835422>`__
