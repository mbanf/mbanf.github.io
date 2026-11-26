---
title: "PLANTED: which gene to edit, in which tissue"
subtitle: "A platform that prioritises tissue-specific gene editing targets in plants"
start: 2026
end: null
era: genomics
topics: [genomic-fm, gene-regulation]
status: in-preparation
order: 4
summary: "Tools for designing CRISPR guide RNAs are mature; tools for choosing which gene to edit, and in which tissue, are not. PLANTED predicts tissue-specific expression in plants and turns those predictions into a catalogue of candidate editing targets, each with a stated level of confidence and a bench-ready design. The work is being prepared for publication, so this page describes only what the platform is for."
findings:
  - title: "The hard part is target choice, not guide design"
    text: "Once a gene and a tissue are chosen, designing the edit is routine. PLANTED addresses the step before that: which gene, in which tissue, with what expected effect."
  - title: "Confidence is stated, not implied"
    text: "Species differ widely in how much regulatory data exists for them. Every candidate target carries an explicit confidence level that reflects the evidence actually available for that species."
  - title: "Regulation does not transfer between species"
    text: "A central result of the study is that what predicts expression in one plant species does not carry over to another, which constrains how such platforms can be deployed."
role: "First and corresponding author. With Thomas Hartwig."
collaborators: ["Thomas Hartwig (Heinrich Heine University Düsseldorf)"]
---

## What it is

PLANTED predicts, for a gene in a given tissue, how strongly it is expressed, and then asks what would happen if its regulatory state were changed. The answers become a catalogue of candidate editing targets across several crop and model species, each annotated with how confident the platform is and what evidence that confidence rests on. For the strongest candidates it produces a bench-ready design.

## Status

The manuscript (Banf & Hartwig) is in preparation. Methods, figures and results are held back until publication; this page is here to say that the work exists. Once the paper is out, the full description will follow.

Related: [bQTL-Predict](/projects/bqtl-predict/) applies plant genomic foundation models to transcription factor binding variation in maize.
