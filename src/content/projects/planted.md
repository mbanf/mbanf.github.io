---
title: "PLANTED — which gene to edit, in which tissue"
subtitle: "A chromatin-informed platform on top of a plant genomic foundation model that predicts, designs and prioritizes tissue-specific gene editing targets across five species"
start: 2026
end: null
era: generegulation
topics: [genomic-fm, gene-regulation]
status: in-preparation
order: 4
hero:
  src: /images/projects/planted-hero.png
  alt: "PLANTED overview in two rows. Top: three inputs (10 kb gene sequence, five histone marks and accessibility in 20 bins, tissue identity) pass through a frozen foundation model, a convolutional chromatin encoder and learned tissue conditioning into a FiLM fusion and prediction head; outputs are tissue-specific expression, an editability catalog and confidence tiers. Bottom: editability catalogs for wheat, strawberry, tomato, Arabidopsis and rice; bench-ready editing design with guide RNAs, editing strategy and functional context; and outcome prediction, marked as in development."
  caption: "From sequence and chromatin to a bench protocol. A frozen 318M-parameter foundation model encodes the gene, a small encoder reads the histone marks, and tissue-specific FiLM parameters modulate how the marks are interpreted. In-silico knock-out of each mark gives an editability catalog, which is tiered by evidence and turned into guide RNAs, primers and an editing strategy."
  fit: contain
thumb: /images/projects/planted-thumb.png
summary: "Tools for designing CRISPR guide RNAs are mature; tools for choosing the gene and the tissue are not. PLANTED predicts tissue-specific expression from a frozen plant genomic foundation model plus histone marks, then asks for every gene what happens if a mark is removed. The answers are combined with regulatory networks, motifs, eQTLs and single-nucleus data into editing targets with a stated level of confidence. On wheat one model with 2.4M trainable parameters reaches a correlation of 0.884 across six tissues, and across five species the analysis shows that the mapping from chromatin to expression does not transfer between species."
stats:
  - { value: "0.884", label: "PCC on wheat expression, six tissues, one model" }
  - { value: "59,390", label: "editable wheat genes, 15,720 tissue-specific" }
  - { value: "r ≈ 0", label: "zero-shot transfer between species" }
  - { value: "372", label: "prioritized strawberry targets with guides and strategy" }
findings:
  - title: "A small head on a frozen foundation model"
    text: "Botanic-1-S (318M parameters, pre-trained on 692 plant genomes) stays frozen; the chromatin encoder, FiLM layers and prediction head have 2.4M trainable parameters. Under chromosome hold-out the model reaches PCC 0.884 on wheat across six tissues. DeepWheat, with six separate models and 245M parameters, reaches a mean of 0.461 on the same tissues."
  - title: "One histone mark recovers almost everything"
    text: "With masked-mark training the model works with any subset of the five marks. H3K4me3 alone gives PCC 0.873, which is 98.8% of the full model. Chromatin without sequence context reaches only 0.534: the sequence embedding supplies the gene's identity, a single mark calibrates it to the tissue."
  - title: "A genome-wide editability catalog"
    text: "Setting each mark to zero for each of 117,319 wheat genes in six tissues gives 3.5 million predictions. 59,390 of 70,901 expressed genes (83.8%) respond, and 15,720 respond in exactly one tissue. For 29,094 genes whose H3K4me3 differs between leaf and spike, the model predicts the direction of the expression difference correctly in 83.8% of cases."
  - title: "Chromatin grammar is species-specific"
    text: "In rice and Arabidopsis chromatin predicts expression about twice as well as sequence (r = 0.241 against 0.118, and 0.415 against 0.228). A model trained on one species fails on the other: r = 0.028 from Arabidopsis to rice and −0.018 in the other direction. Regulatory wiring differs just as much, with a mean cross-species Jaccard overlap of 0.017."
  - title: "Confidence follows the data, and most motifs are inert"
    text: "With only a genome and RNA-seq, motif scanning and network inference already carry 45% of the confidence score. In strawberry, 70% of the transcription factor motifs in target promoters belong to a factor that is not expressed in the affected tissue, which narrows the sites worth editing."
role: "First and corresponding author. With Thomas Hartwig."
collaborators: ["Thomas Hartwig (Heinrich Heine University Düsseldorf)"]
links:
  - { label: "Code · PLANTED on GitHub", url: "https://github.com/mbanf/PLANTED" }
figures:
  - src: /images/projects/planted-wheat.png
    alt: "Four panels for wheat. a: Pearson correlation rises from 0.831 with one histone mark to 0.884 with five. b: 15,720 highly tissue-specific, 34,747 moderately specific, 8,923 constitutive and 11,511 not editable genes. c: dominant mark per editable gene, H3K4me3 33.2%, H3K36me3 28.8%, ATAC 24.5%, H3K27me3 6.8%, H3K27ac 6.7%. d: tissue-specific targets per tissue, 8,803 in leaf and 5,953 in spike."
    caption: "Wheat. (a) Performance as marks are removed. (b) Editability classes. (c) The mark that dominates each gene's response. (d) Tissue-specific editing targets per tissue."
  - src: /images/projects/planted-cross-species.png
    alt: "Three panels. a: bars for sequence-only, chromatin-only and multimodal models in rice and Arabidopsis; chromatin-only is highest in both. b: a two-by-two transfer matrix with 0.444 and 0.142 on the diagonal and 0.028 and −0.018 off the diagonal. c: model correlation per species, wheat 0.884, strawberry 0.590, Arabidopsis 0.415, tomato 0.237, rice 0.142."
    caption: "Across species. (a) Chromatin features outperform sequence features. (b) Within-species models work, zero-shot transfer does not. (c) Model performance per species with its data tier."
  - src: /images/projects/planted-tiers.png
    alt: "Three panels. a: total, editable and tissue-specific genes for five species on a log scale. b: confidence weight per evidence layer at data tiers 1, 2 and 3. c: overlap of catalog genes with eQTLs, 18.3% in wheat, 28.2% in rice, 12.5% in strawberry."
    caption: "The tiered framework. (a) Catalog sizes per species. (b) What each evidence layer contributes at each data tier. (c) Overlap of the catalogs with independently mapped eQTLs."
  - src: /images/projects/planted-strawberry.png
    alt: "Four panels for strawberry. a: per-tissue correlation with a mean of 0.590. b: gain from adding regulatory network features per tissue, largest in flower and stem. c: pie chart of motif-bearing targets by whether the transcription factor is active, present, absent or unmapped. d: 372 targets by confidence tier: 6, 97, 132 and 137."
    caption: "Strawberry, where six data types are integrated. (a) Expression prediction per tissue. (b) Contribution of regulatory network features. (c) Whether the factor behind a motif is expressed and co-regulated. (d) The catalog by confidence tier."
  - src: /images/projects/planted-mechanistic.png
    alt: "Three panels. a: donut of 372 targets by mechanism: 59% chromatin only, 32% rewiring, 9% TF disruption, 1% causal eQTL. b: funnel from 68,535 eQTLs to 9,955 putatively causal variants; 64 of 372 targets have causal support. c: heatmap of evidence types per mechanistic mode."
    caption: "How an edit is expected to act. (a) Mechanistic mode per target. (b) Filtering eQTLs down to putatively causal variants. (c) Evidence available per mode."
---

## The model

Three inputs describe a gene in a tissue: a 10 kb sequence window around the transcription start site, the signal of five chromatin features (H3K4me3, H3K27ac, H3K36me3, H3K27me3 and ATAC-seq) in 20 bins across promoter and gene body, and the tissue itself. The sequence goes through the frozen Botanic-1-S foundation model and yields an embedding $\mathbf{s}$. A three-layer convolutional encoder turns the marks into a representation $\mathbf{h}$. For each tissue $t$ the model learns a scale $\gamma_t$ and a shift $\beta_t$ that modulate the chromatin representation (feature-wise linear modulation, FiLM), and a prediction head outputs log expression:

$$
\hat y_t = \mathrm{MLP}\bigl(\,[\,\mathbf{s}\,;\ \gamma_t \odot \mathbf{h} + \beta_t\,]\,\bigr)
$$

During training one to three of the five marks are zeroed at random. This costs nothing when all marks are present and lets the model run on whatever a lab has measured.

## From prediction to editing targets

A model that predicts expression from chromatin can be asked a counterfactual question: what changes if a mark is taken away? Doing this for every mark, gene and tissue gives the editability catalog. In wheat, 74% of the editable genes respond to the removal of an active mark and 26% to the removal of a repressive mark. 26,467 genes respond in opposite directions to different marks, so the same gene can be activated or silenced by the choice of editor.

Promoter motif scanning and tissue-specific regulatory networks then say which transcription factor sits at a target and where. The catalog supports three kinds of intervention: epigenome editing with dCas9 fusions, disruption of a binding motif with Cas9, and editing of transposable elements.

## Five species, three data tiers

Not every species has multi-tissue ChIP-seq. PLANTED therefore states what its confidence rests on.

- **Tier 1**: genome and RNA-seq only. Regulatory networks and motif scanning; available for any species with a reference genome.
- **Tier 2**: limited chromatin, either predicted accessibility or chromatin states from a few tissues.
- **Tier 3**: measured multi-tissue chromatin, as in wheat, where the full model predicts magnitude and direction of an edit.

Wheat, rice, Arabidopsis, strawberry and tomato each enter at the tier their data allow. The comparison makes one point clearly: how many tissue-specific targets a species yields depends on the tissue resolution of its chromatin data, not on how well the model fits. Wheat gives 15,720, Arabidopsis with pooled chromatin gives 6.

## Strawberry in depth

For *Fragaria vesca* the platform combines bulk RNA-seq from 9 tissues, regulatory networks with 342,826 edges, motif scanning, chromatin states, 68,535 eQTLs and single-nucleus RNA-seq from 32,017 nuclei. The result is a catalog of 372 tissue-specific targets, 6 of them in the highest confidence tier. Single-nucleus data extend the predictions to cell types and identify 10,722 genes that are both cell-type-specific and predicted to respond strongly.

For the top 100 targets PLANTED designs SpCas9 guide RNAs in the 2 kb promoter, with validation primers for 94 of them, recommends an editor matched to the dominant mark, and annotates how the edit is expected to act: through chromatin alone (58.6%), by shifting the balance between several transcription factors (31.7%) or by disrupting a binding site (8.6%).

## Status

The manuscript (Banf & Hartwig) is in preparation; the numbers on this page are from the current draft and may change. Outcome prediction for designed edits is in development.

Related: [bQTL-Predict](/projects/bqtl-predict/) applies plant genomic foundation models to transcription factor binding variation in maize.
