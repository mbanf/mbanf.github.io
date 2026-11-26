---
title: "METACLUSTERplus: who regulates the cluster?"
subtitle: "Probabilistic inference and visualisation of context-specific transcriptional regulation of biosynthetic gene clusters"
start: 2021
end: 2022
era: genomics
topics: [plant-metabolism, gene-regulation]
status: published
order: 32
hero:
  src: /images/projects/metacluster-hero.png
  alt: "Chord diagram linking transcription-factor families to experimental conditions and tissues for a metabolic gene cluster."
  caption: "Cluster-level view for the marneral cluster in Arabidopsis: transcription-factor families (bottom) linked to the conditions and tissues (top) in which they are predicted to regulate the cluster."
  fit: contain
summary: "METACLUSTER said when a gene cluster is active. METACLUSTERplus adds who switches it on: it integrates gene regulatory network architectures, for example from DAP-seq, with the expression contexts and cluster definitions, and infers which transcription-factor families drive each cluster's context-specific response. It also brings chord-diagram visualisations built for both exploration and publication."
stats:
  - { value: "6,057", label: "expression samples" }
  - { value: "435", label: "treatments in 27 conditions and 9 tissues" }
  - { value: "349", label: "transcription factors (DAP-seq)" }
  - { value: "1.8M", label: "regulatory interactions" }
findings:
  - title: "From when to who"
    text: "METACLUSTER said when a cluster is active. METACLUSTERplus adds which transcription-factor families are over-represented among the cluster genes that respond in that context."
  - title: "Evidence is combined, not stacked"
    text: "Hypergeometric tests on regulators are combined with the co-expression and signature-enzyme evidence through Fisher's method."
  - title: "Two views per cluster"
    text: "Chord diagrams link transcription-factor families to conditions and tissues at the cluster level, and to individual cluster genes. The thalianol and marneral clusters of Arabidopsis are the worked examples."
role: "Sole author and developer; written at EducatedGuess.ai, my research vehicle between Carnegie and Perelyn."
collaborators: []
links:
  - label: "Preprint · bioRxiv 2022"
    url: https://doi.org/10.1101/2022.04.11.487835
---

## From expression to regulation

Co-regulation through shared promoter binding is the most direct way for clustered enzymes to respond together. Given a regulatory network, i.e. transcription factors and their inferred targets, METACLUSTERplus asks, for each cluster and each context, which regulator families are over-represented among the cluster's genes that respond in that context, using hypergeometric tests over context-count matrices and combining them with the earlier co-expression and signature-enzyme evidence through Fisher's method.

## The enrichment test

Two hypergeometric tests carry the inference. The first asks whether a regulator $r$ has more targets among the responding genes of cluster $gc$ in context $(c,t)$ than chance would give:

$$
p_{gc}(c,t,r) = \frac{\dbinom{G_{gc}}{g_{gc,(c,t)}}\dbinom{G - G_{gc}}{g_{(c,t)} - g_{gc,(c,t)}}}{\dbinom{G}{g_{(c,t)}}}
$$

with $G$ genes in total, $G_{gc}$ in the cluster, $g_{(c,t)}$ responding in the context and $g_{gc,(c,t)}$ of those inside the cluster. Only regulators with at least two putative targets in the cluster are tested. The second test runs over the context-count matrix $C_{gc,r}$ and asks whether the pairing of cluster and regulator is concentrated in this particular context rather than spread over all $N_{(c,t)}$ contexts:

$$
p_{gc}(\text{context}) = \frac{\dbinom{N_{gc,(c,t),r}}{n_{gc,(c,t),r}}\dbinom{N_{(c,t)} - N_{gc,(c,t),r}}{n_{(c,t)} - n_{gc,(c,t),r}}}{\dbinom{N_{(c,t)}}{n_{(c,t)}}}
$$

These, together with the co-expression and signature-enzyme evidence $p_{gc}(\text{sig})$, are combined into one score for the involvement of regulator $r$ with cluster $gc$ in context $(c,t)$ by Fisher's method, $X^2 = -2\sum_i \ln p_i \sim \chi^2_{2k}$, as in METACLUSTER.

## Two views

The package produces two chord-diagram views per cluster: transcription-factor families × conditions and tissues at the **cluster** level, and transcription-factor families × individual **cluster genes**, so that a reader can go from "this cluster responds to drought in leaves, probably through WRKY and NAC factors" to the specific enzyme genes those factors are predicted to bind.

## Demonstration

Applied to the predicted clusters of *Arabidopsis thaliana* with a 6,057-sample expression compendium (435 treatments in 27 conditions and 9 tissues) and a DAP-seq-based regulatory network of 349 transcription factors and 1.8 million interactions, the preprint walks through the thalianol and marneral terpene clusters as worked examples.
