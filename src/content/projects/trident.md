---
title: "TRIDENT — a shared embedding of motifs, promoters and expression"
subtitle: "Trimodal contrastive learning places transcription factors and genes on one hypersphere, and the geometry of that space carries regulatory meaning"
start: 2026
end: null
era: generegulation
topics: [gene-regulation]
status: in-preparation
order: 3
hero:
  src: /images/projects/trident-hero.png
  alt: "TRIDENT architecture. Three modalities on the left: TF binding motifs, promoter DNA (1 kb upstream and 200 bp downstream of the transcription start site) and condition-specific expression aggregated from 435 experiments. Each has its own encoder. All three project onto a 128-dimensional unit hypersphere, where the score of a TF–gene pair is a weighted sum of two similarities. Outputs on the right: a condition-aware regulatory network, condition attention weights and a joint embedding space."
  caption: "Three encoders, one space. Transcription factor motifs (t), promoter sequence (p) and expression profiles (e) are L2-normalized onto a 128-dimensional hypersphere; a TF–gene pair is scored by the similarity of t and p and of e and p."
  fit: contain
summary: "Expression data shows which genes move together but not whether a transcription factor binds; binding assays show contact but not function. Existing methods combine the two by filtering one with the other. TRIDENT learns them jointly: a CLIP-style model embeds transcription factor motifs, promoter DNA and condition-specific expression of Arabidopsis thaliana into one hyperspherical space, trained only on DAP-seq binding pairs and without any gold-standard regulatory labels. It reaches the highest AUROC on four independent gold standards, and the embedding itself predicts the function of uncharacterized transcription factors."
stats:
  - { value: "1,011", label: "transcription factors embedded, 662 of them zero-shot" }
  - { value: "0.754", label: "AUROC on ATRM; other methods 0.49–0.63" }
  - { value: "6.5×", label: "same-family TFs closer than cross-family pairs" }
  - { value: "37 / 41", label: "function predictions confirmed or partly confirmed" }
findings:
  - title: "Learning the modalities jointly beats combining them in sequence"
    text: "On the 843 motif-embeddable TFs TRIDENT has the highest AUROC on all four gold standards: ATRM 0.754 and Kulkarni ChIP 0.655 without uniformity regularization, AtRegNet 0.649 at λ = 0.5, Kulkarni DE 0.640 at λ = 0.1. Inferelator, PANDA, Giraffe and iRafNet use the same DAP-seq data as a prior and none exceeds 1.5× enrichment on AtRegNet."
  - title: "No regulatory labels, and transfer to unseen TFs"
    text: "The only training signal is a contrastive loss on DAP-seq binding pairs for 349 transcription factors. A further 662 with a motif model but no DAP-seq data are placed in the space by their motifs alone."
  - title: "Uniformity is what makes the space interpretable"
    text: "Without the uniformity loss edge prediction survives but the embedding collapses: mean pairwise cosine similarity 0.94 instead of 0.01, 17 instead of 60 effective dimensions for TFs, family coherence at 1.0×, and the correlation between distance from the family centroid and target divergence drops from r = 0.571 to −0.069."
  - title: "Neighbours in the embedding predict function"
    text: "GO biological process terms predicted from the 10 nearest TFs reach a mean F1 of 0.245, eight times the random baseline. For 41 poorly annotated TFs with published characterizations, 15 predictions were confirmed, 22 were partly consistent and 4 were wrong."
  - title: "The model learns which experiments to trust"
    text: "Condition attention is learned without condition labels. Potassium/zinc stress, light, salicylic acid, pH and heat receive significantly more weight; osmotic stress, cold, salt, oxygen deprivation and fungus receive less. Specific stresses are weighted up, broad stress responses down."
role: "First and corresponding author. With Thomas Hartwig."
collaborators: ["Thomas Hartwig (Heinrich Heine University Düsseldorf; Max Planck Institute for Plant Breeding Research; CEPLAS)"]
funding: ["Deutsche Forschungsgemeinschaft (DFG) · Germany's Excellence Strategy, EXC-2048/1, project 390686111 (CEPLAS)"]
explore:
  label: "Open the TRIDENT atlas"
  url: "/explore/trident-atlas.html"
  note: "All 1,011 transcription factors in the embedding space (t-SNE projection), coloured by family, DAP-seq coverage or condition attention; search by name, ID or family. Built for desktop screens."
figures:
  - src: /images/projects/trident-atlas.png
    alt: "Screenshot of the TRIDENT atlas: a scatter of 1,011 transcription factors coloured by family, with a sidebar listing families and condition attention weights."
    caption: "The atlas: every point is a transcription factor; families such as WRKY, NAC and HSF form visible groups although no family label was used in training."
  - src: /images/projects/trident-condition-attention.png
    alt: "Three panels. A: mean attention weight for 27 condition categories, ranked, with significantly elevated conditions in red and reduced ones in blue. B: attention weight against expression variance per experiment. C: condition attention against embedding coherence for 14 conditions."
    caption: "Learned condition attention. (A) Mean weight per condition. (B) Attention against expression variance. (C) Attention against embedding coherence of the TFs assigned to each condition; light and salicylic acid combine high attention with strong coherence."
  - src: /images/projects/trident-functional-prediction.png
    alt: "Three panels. A: F1 of GO term prediction against the number of neighbours, compared with a family baseline and a random baseline. B: the twelve best-predicted GO terms. C: scatter of distance from the family centroid against target divergence."
    caption: "Function from geometry. (A) Leave-one-out prediction of GO terms from embedding neighbours. (B) Best-predicted terms. (C) TFs far from their family centroid regulate different targets than their family (Spearman r = 0.571)."
---

## The idea

TRIDENT follows the dual-encoder design of CLIP. A transcription factor is embedded from its binding motifs: what it looks for in a promoter. A gene is embedded from 1,200 bp of promoter sequence: what its promoter looks like. A third encoder reads how the pair responds across 435 perturbation experiments. All three outputs are normalized onto the unit hypersphere $\mathbb{S}^{127}$, and the score of a pair is

$$
S(\mathrm{TF}, G) = w_{\mathrm{seq}} \, \langle \mathbf{t}, \mathbf{p} \rangle + w_{\mathrm{expr}} \, \langle \mathbf{e}, \mathbf{p} \rangle
$$

with $\mathbf{t}$, $\mathbf{p}$ and $\mathbf{e}$ the motif, promoter and expression embeddings and learned weights $w_{\mathrm{seq}}$, $w_{\mathrm{expr}}$.

The expression encoder first gates each experiment $c$ with a learned attention weight $\alpha_c = \sigma(w_c)$ and then forms three interaction features per experiment from the gated fold changes $\tilde f_c$ of the transcription factor and $\tilde g_c$ of the gene:

$$
\mathbf{h}_c = \bigl[\, \tilde f_c \cdot \tilde g_c \;;\; \tilde f_c - \tilde g_c \;;\; (\tilde f_c + \tilde g_c)/2 \,\bigr]
$$

The product captures co-activation, the difference the direction of regulation, the mean the magnitude.

## Training

There are no gold-standard labels in training. DAP-seq binding pairs are the positives of a contrastive loss, and the other genes in a batch of $N$ pairs are the negatives:

$$
\mathcal{L}_{\mathrm{CLIP}} = -\frac{1}{N} \sum_{i=1}^{N} \log \frac{\exp(s_i^{+}/\tau)}{\sum_{j=1}^{N} \exp(s_{ij}/\tau)}
$$

A uniformity term penalizes embeddings that concentrate in one region of the sphere:

$$
\mathcal{L}_{\mathrm{uniform}} = \log \, \mathbb{E}_{i,j \sim p} \; e^{-2 \lVert \mathbf{z}_i - \mathbf{z}_j \rVert^{2}}, \qquad \mathcal{L} = \mathcal{L}_{\mathrm{CLIP}} + \lambda \, \mathcal{L}_{\mathrm{uniform}}
$$

The weight $\lambda$ turned out to matter less for edge prediction than for everything else. With $\lambda = 0$ the model still ranks edges well, because a learned temperature amplifies what little variance is left, but the transcription factors end up almost on top of each other and the space can no longer be read. One training run takes about an hour on Apple Silicon with MLX.

## What the space is good for

Because transcription factors and genes live in the same continuous space, the model supports analyses that an edge list cannot.

- **Predicted targets match perturbation experiments.** For 18 of 24 transcription factors with ChIP-seq data the top 500 predicted targets are significantly enriched among bound genes (mean 3.2×). For 13 of 17 with knockout expression data they overlap the differentially expressed genes (mean 2.7×).
- **Co-regulatory complexes appear as tight groups.** All 24 NF-Y subunits sit at a mean pairwise cosine similarity of 0.87, although they belong to three different subunit families.
- **Independent chromatin data agrees.** 14 of 15 transcription factors predicted to act in light response have targets with above-background open chromatin specifically under light.
- **Condition-specific programs are recovered.** Factorizing the expression matrix gives five regulatory programs with graded gene membership; all five are coherent in the embedding, while constitutive genes are not.

## Status

The manuscript (Banf & Hartwig) is in preparation. The repository also contains an MCP server with ten tools for querying targets, neighbours and predicted functions in plain language. Code and pre-trained embeddings will be linked here when they are public.

TRIDENT is trained on the same differential expression compendium as [MERIT](/projects/merit/) but is a different method: where MERIT filters step by step, TRIDENT learns one representation.
