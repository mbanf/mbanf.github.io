---
title: "ARSK1: how roots sense phosphate"
subtitle: "A regulatory-network view of phosphorus and iron deficiency that pointed to the kinase connecting nutrient sensing to TOR signalling"
start: 2018
end: 2023
era: genomics
topics: [gene-regulation]
status: published
order: 25
hero:
  src: /images/projects/arsk1-hero.png
  alt: "Inferred gene regulatory network of the Arabidopsis root response to phosphate and iron deficiency, with three large hub-centred clusters coloured by condition."
  caption: "The inferred regulatory network of root genes responsive to phosphate (−P) and iron (−Fe) deficiency: 584 links between 12 transcription factors and 230 targets, each annotated to the treatment it responds to. ARSK1 sits in the −P / +Fe module (Cho et al., Current Biology 2023, Fig. 1C)."
  fit: contain
thumb: /images/projects/arsk1-fig1c.png
summary: "Plants stop root growth within hours of running out of phosphate. Which genes orchestrate that response? A regulatory network inferred from root transcriptomes under phosphate and iron deficiency, combining time-ordered co-differential expression, ensemble promoter-motif scanning and random-forest regression on a root-stress compendium, placed the root-specific kinase ARSK1 at the hub of the phosphate module. The experimental follow-up showed that ARSK1 phosphorylates RAPTOR1B, feeding the nutrient signal straight into the energy-sensing TOR pathway."
stats:
  - { value: "584", label: "regulatory links inferred" }
  - { value: "12", label: "transcription factors" }
  - { value: "230", label: "target genes" }
findings:
  - title: "A network built without a prior hypothesis"
    text: "From the 242 root genes that respond to phosphate or iron deficiency, three kinds of evidence, i.e. time-ordered co-differential expression, ensemble promoter-motif scanning and random-forest regression on a root-stress compendium, give 584 links between 12 transcription factors and 230 targets."
  - title: "One kinase sits at the hub of the phosphate module"
    text: "The network falls into three modules. The module specific to phosphate limitation is organised around a few hubs, with the root-specific kinase ARSK1 at its centre."
  - title: "The hub held up at the bench"
    text: "arsk1 mutants are insensitive to early root-growth inhibition and over-expressers are hypersensitive. ARSK1 phosphorylates RAPTOR1B, a core component of TOR complex 1, which connects phosphate sensing to the energy-sensing TOR pathway."
role: "Computational biology: designed and ran the gene-regulatory-network inference (co-differential expression across the −P/−Fe time courses, ensemble PWM promoter scanning, random-forest support from a root-stress expression compendium) that identified ARSK1 as the hub; code on GitHub. Supported by an Alexander von Humboldt postdoctoral fellowship."
collaborators: ["Huikyong Cho and Hatem Rouached (Michigan State University)", "Seung Y. Rhee (Carnegie Institution for Science)", "Zaigham Shahzad", "Jelle Van Leene and Geert De Jaeger (VIB Ghent)", "Gabriel Krouk and Benoit Lacombe (Montpellier)", "Federica Brandizzi (MSU)"]
links:
  - label: "Paper · Current Biology 2023"
    url: https://doi.org/10.1016/j.cub.2023.03.005
  - label: "Code · plant-root-growth-regulation on GitHub"
    url: https://github.com/mbanf/plant-root-growth-regulation
figures:
  - src: /images/projects/arsk1-fig1c.png
    alt: "The same network with the hub genes labelled: ARSK1 (AT5G65640), AT3G16280, AT1G15580, AT1G77200, AT5G54230 in the phosphate module; AT4G28790, AT4G35700, AT5G07700 in the iron module."
    caption: "Hub transcription factors (circles) and their targets (squares) coloured by the treatment they respond to; ARSK1 is the triangle at the centre of the −P module."
---

## The biology

Phosphorus is one of the nutrients plants most often lack. Within hours of phosphate deprivation Arabidopsis roots stop elongating, a fast, early response that is distinct from the slower transcriptional reprogramming of starvation. How the root *perceives* phosphate limitation to trigger that early inhibition was not known.

## The network

To look for candidates without a prior hypothesis, we inferred a regulatory network among the 242 root genes that were differentially expressed under phosphate and/or iron deficiency, using the 13 transcription factors among them as candidate regulators. The inference integrates three kinds of evidence:

- **Causal co-differential expression**: a TF is linked to a target only if it changes before or together with the target in the −P / −Fe time courses, and each link is annotated to the treatment (+P/−Fe, −P/+Fe, −P/−Fe) in which it appears.
- **Promoter binding**: an ensemble of position-weight-matrix scans of each target's promoter (−1000 to +200 bp around the TSS), run across many hyperparameter settings and combined into a 0–1 score; links without binding support are dropped.
- **Regression support**: for TFs without known motifs, random-forest regression on a curated compendium of 66 root-stress differential-expression profiles, turned into a per-link probability by its empirical distribution.

Which genes count as responding is decided by a three-way analysis of variance over phosphate, iron and time,

$$
Y = \mu + \alpha_{\mathrm{P}} + \beta_{\mathrm{Fe}} + \gamma_{T} + (\alpha\beta)_{\mathrm{P}\times\mathrm{Fe}} + (\alpha\gamma)_{\mathrm{P}\times T} + (\beta\gamma)_{\mathrm{Fe}\times T} + (\alpha\beta\gamma)_{\mathrm{P}\times\mathrm{Fe}\times T} + \varepsilon
$$

where $Y$ is a gene's normalised expression and $\varepsilon$ the unexplained variance. Genes whose coefficients are significant at $p < 0.05$, other than those driven by time alone, are retained: 242 of 26,320. Promoter binding is scored by running the position-weight-matrix scan under $M$ different hyperparameter settings and averaging the outcome,

$$
s_{\mathrm{bind}}(r, g) = \frac{1}{M}\sum_{m=1}^{M} \mathbb{1}\bigl[\text{motif of } r \text{ found in promoter of } g \text{ under setting } m\bigr] \; > \; 0.5
$$

so a link needs more than half of the settings to support it. Random-forest support is turned into a comparable number by the empirical cumulative distribution over all predicted links, $\hat{F}(w) = \frac{1}{L}\sum_{i=1}^{L}\mathbb{1}[w_i \le w]$, which maps a regression weight to a probability in $[0,1]$; again the cut-off is $0.5$.

The final network has 584 links between 12 TFs and 230 targets. It falls into three modules organised around a handful of hubs; the −P / +Fe module, i.e. the response specific to phosphate limitation, has the root-specific kinase ARSK1 (*ARABIDOPSIS ROOT SPECIFIC KINASE 1*) at its centre.

## From hub to mechanism

That placement made ARSK1 the obvious thing to test. *ARSK1* expression is induced by −P; *arsk1* mutants are insensitive to the early root-growth inhibition, over-expressers are hypersensitive. Interactome and phosphoproteomics then showed that ARSK1 phosphorylates RAPTOR1B, a core component of TOR complex 1, and that this phosphorylation is what prevents root growth inhibition under phosphate deficiency. The result is a signalling route that integrates nutrient sensing with the energy-sensing TOR pathway, a connection that had been missing.

## Why it matters to me

It is the clearest example in my work of network inference doing what it should: not a ranked list of a million edges, but a short list of hubs good enough to put a wet-lab programme behind. The same question, i.e. which regulators, under which conditions, runs through the [metabolic gene cluster](/projects/metacluster/) and [binding-variation](/projects/maize-bqtl/) work, and the integration-of-evidence idea is a cousin of [GRACE](/projects/grace/), though this network was inferred with its own pipeline.
