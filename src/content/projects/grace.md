---
title: "GRACE: refining gene regulatory networks with Markov random fields"
subtitle: "Every candidate regulatory link is re-evaluated in the context of functionally related links, and the resulting networks can be queried in plain language"
start: 2015
end: 2026
era: genomics
topics: [gene-regulation]
status: published
order: 20
hero:
  src: /images/projects/grace-hero.png
  alt: "The GRACE pipeline in three rows. Input data: an initial regulatory network, a co-functional network, a regulatory gold standard and co-functional evidence. Network refinement in four steps: meta network, modules reduced to maximum spanning trees, Markov random field inference, ensemble learning over 100 bootstraps. Result and access: the Arabidopsis and Drosophila networks with their sizes, and an MCP server answering the question 'What does FLC regulate?'."
  caption: "GRACE end to end: candidate links become nodes of a meta network (A), each connected module is reduced to its maximum spanning tree (B) and solved exactly as a Markov random field (C); the final network is the consensus of 100 bootstrap models (D), and an MCP server exposes it to natural-language queries (E)."
  fit: contain
thumb: /images/projects/grace-thumb.png
summary: "Networks inferred from expression data are full of indirect and spurious links, and in eukaryotes there is too little gold-standard data to train a classifier that removes them. GRACE takes an initial network and asks, for every candidate link, whether it is plausible given the links around it: links of the same transcription factor whose targets are co-functional support each other in a Markov random field. The method is implemented in Python, runs in seconds on a laptop, and the networks it produces can be queried in plain language through an MCP server."
stats:
  - { value: "10,098 → 792", label: "A. thaliana candidate links kept" }
  - { value: "17,772 → 7,164", label: "D. melanogaster candidate links kept" }
  - { value: "100", label: "bootstrap models in the ensemble" }
  - { value: "8", label: "MCP tools for natural-language access" }
findings:
  - title: "Links are judged in context, not one by one"
    text: "Candidate links become nodes of a meta network; two links of the same transcription factor are connected when their targets are co-functional. In A. thaliana 10,098 candidate links form 560 modules, in D. melanogaster 17,772 links form 706."
  - title: "Trees make the inference exact"
    text: "Each module is reduced to its maximum spanning tree, so belief propagation on the Markov random field is exact rather than approximate."
  - title: "Two kinds of evidence are optimised together"
    text: "The model is trained semi-supervised, with an f-score that multiplies precision on a sparse regulatory gold standard by recall of co-functional gene pairs, which is what makes learning possible where confirmed links are scarce."
  - title: "The network is a consensus, not a single fit"
    text: "Hyperparameters are fitted per bootstrap sample by grid search followed by simulated annealing, and the final network keeps the links that more than half of 100 models predict."
  - title: "The network answers questions"
    text: "An MCP server with eight tools lets an assistant such as Claude query targets of a transcription factor, explain why a link is in the network, retrain with new seeds, change the support threshold and rerun the enrichment against independent evidence."
role: "First and corresponding author: I conceived the method, wrote the implementation and ran the Drosophila and Arabidopsis studies."
collaborators: ["Seung Y. Rhee (Carnegie Institution for Science)"]
links:
  - { label: "Paper · Scientific Reports 2017", url: "https://doi.org/10.1038/srep41174" }
  - { label: "Code · GRACE on GitHub (Python + MCP server)", url: "https://github.com/mbanf/GRACE" }
  - { label: "Talk · video, 38 min", url: "https://www.youtube.com/watch?v=sQ02p4CU6UM" }
  - { label: "Review · BBA Gene Regulatory Mechanisms 2017", url: "https://doi.org/10.1016/j.bbagrm.2016.09.003" }
  - { label: "Review · Frontiers in Plant Science 2023", url: "https://doi.org/10.3389/fpls.2023.1330793" }
figures:
  - src: /images/projects/grace-workflow-2017.jpg
    alt: "The workflow figure from the 2017 paper: random forest regression on transcriptional datasets, top link selection and conserved DNA-binding motif filtering give an initial network; meta network construction and module extraction use protein interaction, phylogenetic and other co-functionality data; ensembles of Markov random fields, trained on regulatory interactions and gene ontology annotations, give the final network."
    caption: "The workflow (Banf & Rhee, Scientific Reports 2017, Fig. 1): initial network (A), meta network and modules (B), ensembles of Markov random fields (C)."
  - src: /images/projects/grace-initial-grn.jpg
    alt: "Decision trees are grown over subsets of regulators and expression samples; random forest regression for each target gene gives a weighted regulatory network."
    caption: "The starting point: random forest regression per target gene on the expression compendium, filtered by conserved transcription factor binding motifs."
---

## The problem

A gene regulatory network links transcription factors to the genes they control. Inferring it from expression data works poorly for eukaryotes: there are far more genes than conditions, expression is shaped by chromatin and post-transcriptional processes that the data do not show, and the experimentally confirmed links that could train a classifier are few. There are no confirmed non-links at all.

## The meta network

GRACE (Gene Regulatory network inference ACcuracy Enhancement) does not infer a network from scratch. It starts from an initial network, here random forest scores filtered by conserved binding motifs, in which a link $l : r \rightarrow g$ between a regulator $r$ and a target $g$ carries a weight $\upsilon^{\mathrm{grn}}_l$, and it re-evaluates every candidate link.

The candidate links become the *nodes* of a meta network. Two links $l, l'$ of the same regulator are connected when their target genes are co-functional, and the strength of that connection combines how co-functional the two targets are with how similar the two initial scores are:

$$
\upsilon^{\mathrm{crn}}_{l,l'} = \frac{\bigl|\upsilon^{\mathrm{cf}}_{g,g'}\bigr|}{1 + \bigl|\upsilon^{\mathrm{grn}}_{l} - \upsilon^{\mathrm{grn}}_{l'}\bigr|}
$$

Here $\upsilon^{\mathrm{cf}}_{g,g'}$ is the co-functionality of the target pair, taken from a gene functional network. As the two links disagree in strength, the connection between them weakens. Each connected component of this meta network is a module, and a module is reduced to its maximum spanning tree, which is what makes the inference below exact.

## The Markov random field

A module is an undirected graphical model over binary states $x_l \in \{0, 1\}$: keep the link, or drop it. By the Hammersley–Clifford theorem the joint distribution factorises over cliques, and writing the potentials as exponentials gives

$$
p(x) = \frac{1}{Z}\exp\bigl(-E(x)\bigr), \qquad
E(x) = \sum_{l \in V} \psi_l(x_l) + \sum_{l,l' \in E} \psi_{l,l'}(x_l, x_{l'})
$$

with the partition function $Z$. The energy that encodes co-regulation is

$$
E(x) = \sum_{l \in V} \upsilon^{\mathrm{grn}}_{l}\,\bigl|x_l - 1\bigr|
\;+\; \sum_{l \in V} \varphi\bigl(\upsilon^{\mathrm{grn}}_{l}, \gamma\bigr)\, x_l
\;+\; \lambda \sum_{l,l' \in E} \upsilon^{\mathrm{crn}}_{l,l'}\,\bigl|x_l - x_{l'}\bigr|
$$

The first term rewards keeping links with a high initial score. The third penalises neighbouring links that end up in different states, with a global weight $\lambda$ on how much the co-functional evidence counts. The middle term is a learned cut-off: links whose score falls below a threshold $\gamma$ pay a penalty for being kept,

$$
\varphi\bigl(\upsilon^{\mathrm{grn}}_{l}, \gamma\bigr) =
\begin{cases}
1, & \text{if } \upsilon^{\mathrm{grn}}_{l} \le \gamma \\
0, & \text{otherwise}
\end{cases}
$$

so a weak link survives if it sits among strong, co-functionally coherent links, but not if it is merely attached to many other weak ones. On a tree, belief propagation gives the exact marginal $p_l$ per link, and a link is kept when $p_l > 0.5$.

## Learning without enough gold standard

The two hyperparameters $\theta = \{\gamma, \lambda\}$ have to be learned from data that barely exists: curated regulatory interactions are sparse and there are no negatives. GRACE therefore optimises a combined score in which precision is measured against the regulatory gold standard and recall against co-functional evidence:

$$
f_\beta = (1 + \beta^2)\cdot\frac{P_{\mathrm{grn}} \cdot R_{\mathrm{cf}}}{\beta^2 P_{\mathrm{grn}} + R_{\mathrm{cf}}}
$$

$P_{\mathrm{grn}}$ is the fraction of predictions that are known regulatory links; $R_{\mathrm{cf}}$ is the fraction of co-regulated gene pairs that share experimental functional annotation. With $\beta = 1$ both count equally, and $\beta$ lets a user shift the emphasis. The search is coarse to fine: grid search narrows the range, simulated annealing finds the optimum inside it.

## The ensemble

One fit of $\theta$ is one opinion. GRACE combines the per-module fields into a likelihood over the whole meta network,

$$
L(x, \theta) = \sum_{u \in N_U} p_u(x, \theta) = \sum_{u \in N_U} \frac{1}{Z}\exp\bigl(-E(x, \theta)\bigr)_u
$$

and then averages $N = 100$ models trained on bootstrap samples of the modules and the gold standard:

$$
L(x) = \frac{1}{N}\sum_{j=1}^{N} L(x, \theta_j)
$$

A link enters the final network when $L(x_l) > \varepsilon_p$, with $\varepsilon_p = 0.5$: more than half of the models have to agree.

## Results and access

On *Drosophila melanogaster* and *Arabidopsis thaliana* GRACE produced higher-confidence networks than the methods it was compared with. In an *A. thaliana* developmental network it recovered known cell-cycle regulation and proposed new links, among them a putative control mechanism of vascular structure formation through changes in cell proliferation. Of 10,098 candidate links in *A. thaliana*, forming 560 modules, 792 survive; of 17,772 links in *D. melanogaster*, forming 706 modules, 7,164 do.

Inference is exact belief propagation compiled with Numba, so retraining 100 models takes about 20 seconds for *A. thaliana* and 90 seconds for *D. melanogaster* on 12 cores. An MCP server exposes the networks to any MCP client. Typical questions are "What does FLC regulate in the GRACE network?", "Why is the FLC → HSD5 link in the network?" or "Which links survive if I require support from 70% of the models?". Every answer is computed from the data by one of eight tools: a summary, queries by transcription factor, gene or link, building a network at a chosen threshold, retraining, validation and comparison of two networks.

## Related work

The [BBA review](https://doi.org/10.1016/j.bbagrm.2016.09.003) with Sue Rhee surveys approaches to network inference and their limits. The [2021 survey in *Computation*](/projects/randomness-grn/) with Thomas Hartwig covers randomised methods for scalable, integrative inference, and the [2023 review in *Frontiers in Plant Science*](https://doi.org/10.3389/fpls.2023.1330793) with Kangmei Zhao and Thomas Hartwig covers machine learning on genomic and epigenomic features. [MERIT](/projects/merit/) asks the complementary question of which links are active in which condition, and [TRIDENT](/projects/trident/) replaces the hand-built integration with a learned joint embedding.
