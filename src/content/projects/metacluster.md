---
title: "METACLUSTER: when do metabolic gene clusters switch on?"
subtitle: "A probabilistic framework for context-specific expression analysis of metabolic gene clusters"
start: 2017
end: 2019
era: genomics
topics: [plant-metabolism, gene-regulation]
status: published
order: 30
hero:
  src: /images/projects/metacluster-heatmap.png
  alt: "Heatmap of predicted metabolic gene clusters against experimental conditions such as abscisic acid, auxin, drought, cold and heat."
  caption: "Context-specific co-expression of predicted gene clusters across conditions. METACLUSTER turns these patterns into calibrated per-cluster, per-context probabilities."
  fit: contain
summary: "Plants synthesise tens of thousands of specialised metabolites, and the enzymes for some of them sit next to each other on the chromosome. The Plant Metabolic Network pipeline predicted almost 12,000 such clusters, far more than anyone could test. METACLUSTER asks, for each cluster, in which tissues and under which conditions its enzymes are co-expressed, and returns a probability rather than a yes/no."
findings:
  - title: "Context is the signal"
    text: "Characterised biosynthetic clusters respond together only in some tissues and conditions. Co-expression across a whole compendium hides this; co-expression in the right context reveals it."
  - title: "A probability per cluster and context"
    text: "For every predicted cluster and every annotated context, METACLUSTER tests for context-specific differential co-expression and combines the evidence, including signature and tailoring enzymes, into one score."
  - title: "A shortlist for the bench"
    text: "The output ranks which of the roughly 12,000 predicted plant gene clusters are plausibly functional pathways and when they are active. Released as an R package in Bioinformatics."
role: "Lead author and developer of the R package; designed the probabilistic framework with Kangmei Zhao and Sue Rhee."
collaborators: ["Kangmei Zhao", "Seung Y. Rhee (Carnegie Institution for Science)"]
links:
  - label: "Paper · Bioinformatics 2019"
    url: https://doi.org/10.1093/bioinformatics/btz021
  - label: "Code · METACLUSTER on GitHub"
    url: https://github.com/mbanf/METACLUSTER
  - label: "Talk · German Conference on Bioinformatics 2021"
    url: ""
---

## The question

A characterised biosynthetic gene cluster, for instance the terpene clusters in *Arabidopsis* and *Lotus japonicus*, tends to show tissue- and condition-specific co-expression of its enzymes: the whole cluster responds together, and only in some contexts. General co-expression across a whole compendium misses this; what matters is co-expression *in the right context*.

## The framework

METACLUSTER takes three inputs: a large gene-expression compendium with condition and tissue annotations, a set of cluster definitions (for example from [PlantClusterFinder](/projects/pmn/)), and, optionally, the identity of signature and tailoring enzymes. For every cluster and context it tests for context-specific differential co-expression, combines the evidence probabilistically, and reports a score per cluster × context that can be ranked and visualised. The result is a map of *which* predicted clusters are plausibly functional pathways and *when* they are active, a shortlist for the wet lab, with uncertainty attached.

## How the score is computed

Expression profiles are first reduced to a ternary differential-expression matrix $D$: for each gene and each experimental treatment, up, down or unchanged. Two genes of a cluster are considered co-differentially expressed when they respond in the same direction in significantly many shared treatments. "Significantly many" is not assumed but simulated: all entries of $D$ are shuffled independently per gene, which gives a null distribution of shared responses, and the threshold is its 95th percentile, an empirical $p \le 0.05$.

For a cluster $gc$ in a context, a condition $c$ and a tissue $t$, four probabilities are computed from that matrix: co-differential expression among the cluster's genes, co-expression among them, the probability that the cluster is transcriptionally active in condition $c$, and the probability that it is active in tissue $t$ given $c$. They describe the same underlying data from different angles, so they are combined with Fisher's method in the form that allows for dependent statistics:

$$
X^2 = -2\sum_{i=1}^{k} \ln p_i \;\sim\; \chi^2_{2k}
$$

$$
p_{gc \in (c,t)} = \Pr\Bigl(\chi^2_{2k} > -2\bigl[\ln p^{\text{cde}}_{gc,(c,t)} + \ln p^{\text{coex}}_{gc,(c,t)} + \ln p_{gc}(c) + \ln p_{gc}(t \mid c)\bigr]\Bigr)
$$

A cluster counts as transcriptionally active in that context when $p_{gc \in (c,t)} \le 0.05$. Where no tissue can be assigned to a condition, the term $p_{gc}(t \mid c)$ is dropped and the annotation is kept as condition-only.

It shipped as an R package in *Bioinformatics* (2019). The follow-up, [METACLUSTERplus](/projects/metaclusterplus/), asks the next question: which transcription factors drive the context-specific response.
