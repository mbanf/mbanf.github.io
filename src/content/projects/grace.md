---
title: "GRACE — refining gene regulatory networks with Markov random fields"
subtitle: "Every candidate regulatory link is re-evaluated in the context of functionally related links. Published in 2017, now reimplemented in Python with natural-language access."
start: 2015
end: 2026
era: carnegie
topics: [gene-regulation]
status: published
order: 20
hero:
  src: /images/projects/grace-hero.png
  alt: "The GRACE pipeline in three rows. Input data: an initial regulatory network, a co-functional network, a regulatory gold standard and co-functional evidence. Network refinement in four steps: meta network, modules reduced to maximum spanning trees, Markov random field inference, ensemble learning over 100 bootstraps. Result and access: the Arabidopsis and Drosophila networks with their sizes, and an MCP server answering the question 'What does FLC regulate?'."
  caption: "GRACE end to end: candidate links become nodes of a meta network (A), each connected module is reduced to its maximum spanning tree (B) and solved exactly as a Markov random field (C); the final network is the consensus of 100 bootstrap models (D). The Python release reproduces the published networks and exposes them through an MCP server (E)."
  fit: contain
thumb: /images/projects/grace-thumb.png
summary: "Networks inferred from expression data are full of indirect and spurious links, and in eukaryotes there is too little gold-standard data to train a classifier that removes them. GRACE takes an initial network and asks, for every candidate link, whether it is plausible given the links around it: links of the same transcription factor whose targets are co-functional support each other in a Markov random field. In 2026 I reimplemented the method in Python; it reproduces the published networks link for link and can be queried in plain language through an MCP server."
stats:
  - { value: "792 / 792", label: "published A. thaliana links reproduced" }
  - { value: "7,164 / 7,164", label: "published D. melanogaster links reproduced" }
  - { value: "~400×", label: "faster inference than the R original" }
  - { value: "8", label: "MCP tools for natural-language access" }
findings:
  - title: "Links are judged in context, not one by one"
    text: "Candidate links become nodes of a meta network; two links of the same transcription factor are connected when their targets are co-functional. In A. thaliana 10,098 candidate links form 560 modules, in D. melanogaster 17,772 links form 706."
  - title: "Trees make the inference exact"
    text: "Each module is reduced to its maximum spanning tree, so belief propagation on the Markov random field is exact rather than approximate. The model is trained semi-supervised on a sparse regulatory gold standard and on co-functional gene pairs, and the final network keeps the links predicted by more than half of 100 bootstrap models."
  - title: "The 2017 results reproduce exactly"
    text: "From the published models the Python implementation rebuilds the published networks without a single difference: 792 of 792 links in A. thaliana and 7,164 of 7,164 in D. melanogaster."
  - title: "Retraining is stable"
    text: "Training 100 models from scratch gives a network that overlaps the published one with a Jaccard index of 0.965 (A. thaliana) and 0.992 (D. melanogaster); two reruns with different seeds agree at 0.997 and 0.994. Retraining takes about 20 s and 90 s on 12 cores."
  - title: "The network answers questions"
    text: "An MCP server with eight tools lets an assistant such as Claude query targets of a transcription factor, explain why a link is in the network, retrain with new seeds, change the support threshold and rerun the enrichment against independent evidence."
role: "First and corresponding author of the 2017 paper: I conceived the method, wrote the R implementation and ran the Drosophila and Arabidopsis studies. In 2026 I wrote the Python reimplementation and the MCP server."
collaborators: ["Seung Y. Rhee (Carnegie Institution for Science)"]
links:
  - { label: "Paper · Scientific Reports 2017", url: "https://doi.org/10.1038/srep41174" }
  - { label: "Code · GRACE on GitHub (Python + MCP server; R original on release/1.0)", url: "https://github.com/mbanf/GRACE" }
  - { label: "Talk · video, 38 min", url: "https://www.youtube.com/watch?v=sQ02p4CU6UM" }
  - { label: "Review · BBA Gene Regulatory Mechanisms 2017", url: "https://doi.org/10.1016/j.bbagrm.2016.09.003" }
  - { label: "Review · Frontiers in Plant Science 2023", url: "https://doi.org/10.3389/fpls.2023.1330793" }
figures:
  - src: /images/projects/grace-workflow-2017.jpg
    alt: "The workflow figure from the 2017 paper: random forest regression on transcriptional datasets, top link selection and conserved DNA-binding motif filtering give an initial network; meta network construction and module extraction use protein interaction, phylogenetic and other co-functionality data; ensembles of Markov random fields, trained on regulatory interactions and gene ontology annotations, give the final network."
    caption: "The original workflow (Banf & Rhee, Scientific Reports 2017, Fig. 1): initial network (A), meta network and modules (B), ensembles of Markov random fields (C)."
  - src: /images/projects/grace-initial-grn.jpg
    alt: "Decision trees are grown over subsets of regulators and expression samples; random forest regression for each target gene gives a weighted regulatory network."
    caption: "The starting point: random forest regression per target gene on the expression compendium, filtered by conserved transcription factor binding motifs."
---

## The problem

A gene regulatory network links transcription factors to the genes they control. Inferring it from expression data works poorly for eukaryotes: there are far more genes than conditions, expression is shaped by chromatin and post-transcriptional processes that the data do not show, and the experimentally confirmed links that could train a classifier are few. There are no confirmed non-links at all.

## How GRACE works

GRACE (Gene Regulatory network inference ACcuracy Enhancement) does not infer a network from scratch. It starts from an initial network, here random forest scores filtered by conserved binding motifs, and re-evaluates every candidate link.

The candidate links are the nodes of a meta network. Two links of the same transcription factor are connected when their target genes are co-functional, and the edge is stronger when the two links have similar initial scores. Each connected component of this meta network is a module. A module is reduced to its maximum spanning tree, which makes inference on the Markov random field exact.

In the Markov random field a link is kept if its posterior probability exceeds 0.5. Two parameters decide how much the initial score counts and how much agreement with neighbouring links counts. They are fitted per bootstrap sample by grid search followed by simulated annealing, with an objective that multiplies precision on the regulatory gold standard by recall of co-functional gene pairs. The final network is the set of links that more than half of the 100 models predict.

In the paper GRACE produced higher-confidence networks than the methods it was compared with on *Drosophila melanogaster* and *Arabidopsis thaliana*. In an *A. thaliana* developmental network it recovered known cell-cycle regulation and proposed new links, among them a putative control mechanism of vascular structure formation through changes in cell proliferation.

## The 2026 release

The repository now contains a Python implementation that was checked against the R code step by step: dataset loading, meta network, modules, spanning trees, per-model inference and the ensemble are identical for both species. Training uses the same generalized simulated annealing as the R original, so retrained networks agree closely with the published ones but not bit for bit. Inference is exact belief propagation compiled with Numba, about 400 times faster than in R.

The MCP server exposes the networks to any MCP client. Typical questions are "What does FLC regulate in the GRACE network?", "Why is the FLC → HSD5 link in the network?" or "Which links survive if I require support from 70% of the models?". Every answer is computed from the data by one of eight tools: a summary, queries by transcription factor, gene or link, building a network at a chosen threshold, retraining, validation and comparison of two networks.

## Related work

The [BBA review](https://doi.org/10.1016/j.bbagrm.2016.09.003) with Sue Rhee surveys approaches to network inference and their limits. The [2021 survey in *Computation*](/projects/randomness-grn/) with Thomas Hartwig covers randomised methods for scalable, integrative inference, and the [2023 review in *Frontiers in Plant Science*](https://doi.org/10.3389/fpls.2023.1330793) with Kangmei Zhao and Thomas Hartwig covers machine learning on genomic and epigenomic features. [MERIT](/projects/merit/) asks the complementary question of which links are active in which condition, and [TRIDENT](/projects/trident/) replaces the hand-built integration with a learned joint embedding.
