---
title: "MERIT — context-specific regulatory networks for Arabidopsis"
subtitle: "Master Regulator Inference Tool: which transcription factor regulates which gene, and under which condition and in which tissue"
start: 2018
end: null
era: carnegie
topics: [gene-regulation, plant-metabolism]
status: in-preparation
order: 24
hero:
  src: /images/projects/merit-hero.png
  alt: "The MERIT pipeline in three rows. Input data: differential expression datasets (21,678 genes by 435 samples), transcription factor binding motifs, context annotations and metabolic annotations. Network construction in four steps: ensemble inference with random forest, linear regression and CLR; motif filtering at the target promoter; context enrichment into one network layer per condition and tissue; master regulators of growth and defense metabolism. Resource and access: the released network with its sizes and an MCP server answering 'Tell me about WRKY25'."
  caption: "MERIT end to end: three inference methods agree on a link (A), the transcription factor's motif must occur at the target gene (B), each link is annotated with the conditions and tissues in which it is enriched (C), and transcription factors are tested for enrichment of growth and defense metabolic genes among their context-specific targets (D). Release 1.0 is served through an MCP server (E)."
  fit: contain
thumb: /images/projects/merit-thumb.png
summary: "A regulatory network is not one network: a transcription factor regulates different genes under salt stress in the root than under fungal attack in the leaf. MERIT infers a genome-scale network for Arabidopsis thaliana from 435 differential expression experiments, keeps only links supported by several inference methods and by a binding motif at the target, and annotates every link with the contexts in which it is active. The released network has 168,344 links between 803 transcription factors and 21,150 genes across 84 contexts, and can be queried in plain language through an MCP server."
stats:
  - { value: "168,344", label: "links in the blueprint network" }
  - { value: "84", label: "condition × tissue contexts" }
  - { value: "0.787", label: "AUROC on ATRM, best of seven methods" }
  - { value: "10", label: "MCP tools for natural-language access" }
findings:
  - title: "Three methods, one consensus"
    text: "Random forest importance leads; a link is kept only if linear regression with stability selection or CLR also supports it. Each method is thresholded at the 95th percentile of scores obtained on shuffled expression data. This leaves 1,163,236 links, and 172,367 after requiring the transcription factor's motif in the target's promoter or first 200 bp."
  - title: "Every link carries its contexts"
    text: "A hypergeometric test annotates each link with the treatments and tissues in which it is enriched. The result is a blueprint network of 168,344 links and 84 context-specific subnetworks with 651,315 context-specific links in total."
  - title: "Highest AUROC on all five gold standards"
    text: "Against its constituent methods, each with and without the DNA-binding filter, MERIT ranks first on ATRM (0.787), AtRegNet (0.668), DAP-seq (0.549), Kulkarni ChIP (0.778) and Kulkarni DE (0.647). On ATRM its links are 5.24 times more precise than random."
  - title: "Master regulators of growth and defense metabolism"
    text: "Testing every transcription factor's context-specific targets against 523 experimentally validated metabolic genes (415 growth, 108 defense) gives 1,752 significant enrichments for 403 transcription factors in 7 metabolic domains."
  - title: "A benchmark that was corrected in the port"
    text: "Reimplementing the evaluation in Python exposed a labelling error in the original benchmark code, which counted a link as a hit when its transcription factor and its target each appeared in any gold-standard pair. With pairwise labelling every method's AUROC rises and MERIT stays first."
role: "Co-developed MERIT with Kangmei Zhao: conceptualization, methodology, investigation and writing of the manuscript (author contributions in the draft). I maintain the code: the R implementation, the Python port, the benchmark and the MCP server."
collaborators: ["Kangmei Zhao (Carnegie Institution for Science)", "Seung Y. Rhee (Carnegie Institution for Science; Michigan State University)", "Patrick M. Shih (UC Berkeley)", "and the co-authors of the manuscript"]
figures:
  - src: /images/projects/merit-auroc-summary.png
    alt: "Bar chart of AUROC for seven methods on seven gold standards: linear regression, CLR and random forest, each with and without DNA binding, and MERIT. MERIT has the highest bar in every group."
    caption: "AUROC of predicted links ranked by score, per gold standard. Stars mark Benjamini–Hochberg-adjusted Mann–Whitney p-values for AUROC above 0.5."
  - src: /images/projects/merit-roc.png
    alt: "Seven ROC panels, one per gold standard, each with curves for the seven methods and the AUROC values in the legend."
    caption: "ROC curves per gold standard. AtRegNet is dominated by a single LEAFY ChIP study (61% of its links), so the union of ATRM and AtRegNet without LEAFY is the fairer literature benchmark."
---

## Why context matters

Most network inference returns a single list of links. For metabolism that is not enough. The question behind MERIT was how plants coordinate the metabolic genes that support growth with those that produce chemical defenses, and that coordination changes with the stress and the tissue. A useful network has to say not only that a transcription factor regulates a gene, but when and where.

## The pipeline

The input is a compendium of 435 differential expression experiments covering 21,678 genes, each annotated with its condition and tissue, together with binding motifs for 1,011 transcription factors.

1. **Ensemble inference.** Random forest regression, linear regression with stability selection and CLR each score every transcription factor–gene pair. The expression matrix is shuffled per gene and each method rerun; scores below the 95th percentile of that background are set to zero. A random forest link is kept if one of the two other methods agrees.
2. **Motif filtering.** A link survives only if the transcription factor's position weight matrix matches the 1 kb promoter or the first 200 bp of the target gene.
3. **Context annotation.** A hypergeometric test finds the treatments and tissues in which each link is enriched. Links without an enriched context are dropped.
4. **Master regulators.** For any set of genes, MERIT tests which transcription factors have more of them among their context-specific targets than expected. The released analysis uses growth- and defense-associated metabolic genes.

The steps are orchestrated with Nextflow; each calls the `merit` Python package.

## Benchmark

All seven networks are inferred from the same compendium and differ only in how links are scored and filtered. AUROC is computed on the links each network predicts.

| Gold standard | LR | LR + DNA | CLR | CLR + DNA | RF | RF + DNA | MERIT |
|---|---|---|---|---|---|---|---|
| ATRM | 0.688 | 0.636 | 0.601 | 0.584 | 0.713 | 0.771 | **0.787** |
| AtRegNet | 0.606 | 0.568 | 0.518 | 0.625 | 0.597 | 0.665 | **0.668** |
| DAP-seq | 0.518 | 0.534 | 0.515 | 0.527 | 0.518 | 0.539 | **0.549** |
| Kulkarni ChIP | 0.651 | 0.725 | 0.604 | 0.713 | 0.661 | 0.745 | **0.778** |
| Kulkarni DE | 0.572 | 0.588 | 0.569 | 0.623 | 0.581 | 0.615 | **0.647** |

Two caveats belong next to these numbers. DAP-seq and the motif filter both reflect in-vitro DNA binding, so that comparison is partly circular. And the evaluation rewards ranking and precision of the links a method keeps, not recall, which is limited by design in a sparse network.

## Asking the network

Release 1.0 is served through the Model Context Protocol. Once the server is added to an MCP client such as Claude, a researcher can ask "What does WRKY25 regulate?", "Show me the salt-root regulatory network" or "Recompute enrichments with p < 0.01 and fold change > 2". Six tools read the network and its annotations; four run analyses, including the benchmark and a comparison of two context-specific subnetworks. The numbers in an answer come from the data, not from the language model.

The manuscript, "Coordinating Growth and Chemical Defense in Plants: Transcriptional Control of Metabolic Networks" (Zhao, Banf *et al.*), is in preparation. It uses MERIT to select candidate regulators of growth and defense metabolism for experimental testing.

## Related

MERIT shares its starting point, expression-based inference filtered by binding motifs, with [GRACE](/projects/grace/). [TRIDENT](/projects/trident/) uses the same expression compendium but learns the integration of motif, sequence and expression instead of filtering step by step. The master-regulator analysis draws on the metabolic annotations of the [Plant Metabolic Network](/projects/pmn/).
