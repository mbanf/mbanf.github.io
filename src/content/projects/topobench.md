---
title: "TopoBench and the Topological Deep Learning Challenges"
subtitle: "An open benchmark library for learning beyond graphs, and what the Perelyn team contributed to it"
start: 2024
end: 2025
era: perelyn
topics: [geometric-dl]
status: published
order: 42
hero:
  src: /images/projects/topobench-powered.png
  alt: "TopoBench artwork: a higher-order structure with filled faces in the centre, surrounded by icons for application domains such as biology, astronomy, neuroscience and commerce, and the words Powered by TopoBench."
  caption: "TopoBench community artwork: one benchmark library for higher-order data from many domains."
  fit: contain
summary: "Topological deep learning extends graph neural networks to relations among more than two elements. TopoBench is the community library that makes such models comparable: one pipeline for data, liftings, models and evaluation. Our team at Perelyn contributed two liftings through the ICML 2024 challenge, co-authored the TopoBench paper, and added the QM9 molecular dataset in the 2025 challenge."
stats:
  - { value: "15 / 22", label: "datasets where higher-order networks score best" }
  - { value: "52", label: "valid submissions, ICML TDL Challenge 2024" }
  - { value: "2nd + 3rd", label: "places for our curvature lifting in 2024" }
  - { value: "44", label: "submissions, TDL Challenge 2025" }
findings:
  - title: "Higher-order networks win most of the benchmark"
    text: "TopoBench compares twelve neural networks across graphs, hypergraphs, simplicial and cell complexes. Higher-order models reach the best score on 15 of 22 datasets, GNNs on six, with one tie, and that with a single fixed lifting per domain."
  - title: "Liftings are the bridge from graph data to topology"
    text: "Most datasets are stored as graphs or point clouds. A lifting maps them, structure and features, to a higher-order domain. The 2024 ICML challenge collected 52 valid lifting implementations from 31 teams and 57 participants."
  - title: "Two liftings from Perelyn, one of them awarded twice"
    text: "We submitted the Forman–Ricci Curvature Coarse Geometry Lifting and a Node Centrality Lifting, both graph to hypergraph. The curvature lifting placed 2nd for best connectivity-based lifting and 3rd for best lifting to the graph, hypergraph or combinatorial domain, and is listed among TopoBench's implemented liftings."
  - title: "The 2025 challenge turned to data"
    text: "Hosted at the first TAG-DS conference, the 2025 edition asked for dataset loaders, benchmark tasks and data infrastructure. It received 44 submissions from 30 teams. As team Perelyn GDL, Dominik Filipiak and I contributed the QM9 dataset in the graph and point-cloud category."
role: "Challenge participant and co-author. First-listed author of the Perelyn team's two lifting submissions in 2024; co-author of the TopoBench paper and of both challenge reports; QM9 dataset contribution in 2025 with Dominik Filipiak."
collaborators: ["Dominik Filipiak (Perelyn; Adam Mickiewicz University)", "Max Schattauer (Perelyn)", "Liliya Imasheva (Perelyn)", "Lev Telyatnikov, Guillermo Bernárdez, Nina Miolane and the TopoBench community"]
links:
  - { label: "TopoBench paper · arXiv 2406.06642", url: "https://arxiv.org/abs/2406.06642" }
  - { label: "ICML TDL Challenge 2024 report · arXiv 2409.05211", url: "https://arxiv.org/abs/2409.05211" }
  - { label: "Code · TopoBench on GitHub", url: "https://github.com/geometric-intelligence/TopoBench" }
  - { label: "Our lifting in detail", url: "/projects/forman-ricci-lifting/" }
figures:
  - src: /images/projects/topobench-domains.png
    alt: "Sets and graphs on the left as traditional discrete domains; simplicial, cellular and combinatorial complexes and hypergraphs on the right as domains of topological deep learning."
    caption: "From pairwise to higher-order relations: the domains TopoBench covers (Telyatnikov et al., Fig. 2; adopted there from Papillon et al. 2023)."
  - src: /images/projects/topobench-workflow.png
    alt: "Block diagram of TopoBench: data modules with loader, preprocessor and transforms including topology and feature lifting; model modules; training and evaluation; callbacks and logger."
    caption: "The TopoBench pipeline. Liftings are transforms in the data module, so any dataset can be moved to another domain before training (Fig. 1)."
  - src: /images/projects/topobench-lifting.png
    alt: "A graph in the centre lifted to a simplicial complex on the left and a cell complex on the right, with feature vectors carried along."
    caption: "Lifting a graph to a simplicial complex (left) and a cell complex (right); the feature lifting carries node features to the new cells (Fig. 3)."
  - src: /images/projects/topobench-challenge-banner.png
    alt: "Challenge banner with the faceted TopoBench mouse mascot among drawings of molecules and polyhedra, and the logos of Arlequin AI, New Theory, the Geometric Intelligence Lab and EPFL."
    caption: "Banner of the Topological Deep Learning Challenge 2025, powered by TopoBench and sponsored by Arlequin AI."
---

## Why a benchmark

Graph neural networks model pairwise relations. Many systems have interactions among several elements at once: rings in molecules, groups in social networks, faces in meshes. Topological deep learning represents these with hypergraphs and simplicial, cell or combinatorial complexes, and passes messages over them. Until recently every paper used its own data preparation and its own evaluation, so results could not be compared.

TopoBench splits the work into independent modules for loading, transforming, lifting, training and evaluating. The same dataset can be lifted to different domains and run through different model families under one protocol.

## What we contributed

**2024, liftings.** The ICML Topological Deep Learning Challenge 2024, hosted within the ELLIS workshop on Geometry-grounded Representation Learning and Generative Modeling, asked participants to implement liftings between domains. We submitted two graph-to-hypergraph liftings that use only connectivity: one driven by Forman–Ricci curvature, one by node centrality. Submissions were ranked by Condorcet voting on correctness, code quality and documentation, not on model performance. The curvature lifting was ranked 2nd in the connectivity-based category and 3rd in the category for liftings to the graph, hypergraph or combinatorial domain. The method and its experiments are on the [curvature lifting page](/projects/forman-ricci-lifting/).

**The library.** TopoBench brings the liftings from the challenges together with a unified evaluation pipeline, and our team is among the co-authors of the TopoBench paper. Its list of implemented liftings includes the Forman–Ricci curvature lifting as a connectivity-based map from graphs to hypergraphs.

**2025, data.** The 2025 challenge addressed the shortage of datasets. Mission A collected dataset loaders (34 submissions), Mission B data infrastructure and new benchmark tasks (10 submissions). Our contribution was a loader for QM9, a standard molecular property dataset, in Category A.1.

## What the benchmark shows

On node classification, node regression, graph classification and graph regression, higher-order networks achieve the best result on fifteen of twenty-two datasets. Where they beat GNNs, the margin is larger than one standard deviation on nine of sixteen datasets; where GNNs lead, the higher-order models stay within one standard deviation. The authors note that this holds even though only one fixed lifting per domain was used, which leaves the choice of lifting as an open lever.
