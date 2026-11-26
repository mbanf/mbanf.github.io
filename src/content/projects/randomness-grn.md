---
title: "The reasonable effectiveness of randomness"
subtitle: "A survey of randomised algorithms for scalable, integrative gene regulatory network inference, from Kolmogorov to random forests"
start: 2020
end: 2021
era: genomics
topics: [gene-regulation]
status: published
order: 22
hero:
  src: /images/projects/randomness-hero.png
  alt: "Random-forest regression for network inference: each gene is predicted from all others with tree ensembles, importance weights are collected into an importance matrix and read as a weighted gene regulatory network."
  caption: "The generalised random-forest view of network inference: predict each gene's expression from all others, read feature importances as regulatory weights (Banf & Hartwig, Computation 2021, Fig. 3)."
  fit: contain
summary: "Why does a method built on coin flips keep winning network-inference challenges? This long-form survey with Thomas Hartwig makes the case for randomness as a design principle in computational biology: a primer on what randomness even is mathematically, then the tools, i.e. MCMC sampling for network structure, random-forest regression, random walks for module detection, randomised matrix factorisation and random projection, and where each has earned its place in gene regulation."
findings:
  - title: "Randomness is a design principle, not noise"
    text: "One of the top performers in the DREAM network-inference challenge, GENIE3, is a random-forest regression model. Randomised methods scale where deterministic ones do not, and they cope with scarce ground truth."
  - title: "A primer first"
    text: "The survey starts from what randomness means mathematically, from von Mises and Kolmogorov to Martin-Löf, and from there to Monte Carlo and Las Vegas algorithms."
  - title: "Four families of methods"
    text: "MCMC sampling for network-structure selection, random-forest regression, random walks for module detection, and randomised matrix factorisation with random projection."
  - title: "Written for two audiences"
    text: "It is meant as a starting point for computational and biological scientists to discuss the concepts, benefits and caveats of the randomised toolbox."
role: "Lead author; wrote the mathematical primer and the methods sections, and drew the figures."
collaborators: ["Thomas Hartwig (Max Planck Institute for Plant Breeding Research)"]
links:
  - label: "Paper · Computation 2021 (open access)"
    url: https://doi.org/10.3390/computation9120146
figures:
  - src: /images/projects/randomness-mcmc.png
    alt: "Metropolis–Hastings sampling: proposals accepted or rejected against the likelihood, moving from a prior to a posterior distribution over parameters."
    caption: "MCMC for network-structure selection: a Markov chain explores the geometry of the posterior, accepting and rejecting proposals (Fig. 2)."
  - src: /images/projects/randomness-rsvd.png
    alt: "A randomised low-rank approximation of a data matrix followed by a deterministic decomposition recovers near-optimal factors."
    caption: "Randomised matrix factorisation: compress first with randomness, decompose deterministically, recover near-optimal factors (Fig. 4)."
  - src: /images/projects/randomness-rp.png
    alt: "Random projection from a high-dimensional space to a lower-dimensional one approximately preserves pairwise distances."
    caption: "Random projection and the Johnson–Lindenstrauss lemma: distances survive the drop in dimension (Fig. 5)."
  - src: /images/projects/randomness-regulation.png
    alt: "Cartoon of transcriptional regulation: enhancers, activators, transcription factors and co-factors at a promoter, RNA polymerase, DNA methylation and a chromatin loop."
    caption: "The biology the methods have to cope with: a crowded, dynamic transcriptional apparatus (Fig. 1)."
---

## Why randomness

Gene regulation is orchestrated by thousands of molecules, i.e. transcription factors and co-factors, chromatin regulators and epigenetic marks, and the datasets that probe it are now large, high-resolution and heterogeneous. Deterministic inference methods scale badly with that, and ground truth for training or testing is usually scarce. Randomised methods are the pragmatic alternative, and not only for speed: one of the top performers in the DREAM network-inference challenge, GENIE3, is a random-forest regression model. The paper's title riffs on Wigner's "unreasonable effectiveness of mathematics"; the point is that here the effectiveness is entirely reasonable once you see what randomness buys.

## What the paper covers

1. **A primer on randomness**: from von Mises, Church, Kolmogorov and Martin-Löf to the complexity-theoretic view: what it means for a sequence to be random, and why randomised algorithms (Monte Carlo, Las Vegas) are a different thing from "noisy" ones.
2. **MCMC sampling for network-structure selection**: Bayesian network learning with Metropolis–Hastings over graph structures, priors that encode biological knowledge, and the trade-offs in mixing.
3. **Random-forest regression**: the GENIE3 family, generalised to integrate heterogeneous data, and why tree ensembles handle interactions and give an inherent cross-validation.
4. **Random walks for module detection**: diffusion and random-walk-based community detection on biological networks, including the ideas behind the DREAM module-identification challenge.
5. **Randomised matrix factorisations**: randomised SVD, random projection and randomised PCA for compressing large omics matrices before deterministic decomposition.
6. **A note on deep learning** for computational biology, and where randomness enters there too.

## Four places randomness enters

**Structure search.** A Bayesian network over genes is a discrete structure, and the space of structures is far too large to enumerate, so it is sampled. Metropolis–Hastings proposes a move from the current structure $m$ to a neighbouring one $m'$, for example creating, deleting or inverting an edge, and accepts it with probability

$$
\alpha = \min\left(1,\ \frac{p(d \mid m')\, p(m')\, K(m \mid m')}{p(d \mid m)\, p(m)\, K(m' \mid m)}\right)
$$

where $K$ is the proposal distribution and $p(m)$ a prior that can encode what is already known about an interaction.

**Regression.** Tree ensembles in the GENIE3 family predict each target gene's expression from the expression of candidate regulators. A node splits on the regulator that maximises the information gain in Gini impurity,

$$
IG(r_i, n) = DGI(r_i, n) - w_L\, IG(r_i, n_L) - w_R\, IG(r_i, n_R)
$$

with $n_L, n_R$ the child nodes and $w_L, w_R$ the fractions of samples reaching them. The randomisation is twofold: each tree sees a bootstrap of the samples, and each node sees only a random subset $k_r$ of the regulators.

**Diffusion.** For module detection a network with adjacency matrix $A$ becomes a Markov chain with transition matrix $M = AD^{-1}$, $D$ the diagonal degree matrix, so a walker at node $x$ moves to a neighbour uniformly:

$$
p(v_{t+1} = y \mid v_t = x) = \begin{cases} \dfrac{1}{d(x)}, & (x,y) \in E \\[4pt] 0, & \text{otherwise} \end{cases}
$$

Where the walk stays trapped for many steps is a module.

**Dimension.** Randomised SVD and random projection compress a large omics matrix before anything deterministic is computed. The justification is the Johnson–Lindenstrauss lemma: a random projection into a much lower-dimensional space preserves pairwise distances up to a small distortion with high probability, so the structure that matters survives the compression.

## Who it is for

It is written for both computational and biological scientists as a starting point for a conversation about the concepts, benefits and caveats of the randomised toolbox, the kind of paper I wish had existed when I started with [GRACE](/projects/grace/).
