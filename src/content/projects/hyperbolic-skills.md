---
title: "Hyperbolic embeddings for a skill taxonomy"
subtitle: "A production competency hierarchy embedded in the Poincaré disk, so that retrieval respects who is whose parent"
start: 2026
end: null
era: perelyn
topics: [knowledge-graphs, geometric-dl]
status: published
order: 46
hero:
  src: /images/projects/hyperbolic-skills-hero.png
  alt: "Two scatter plots of the same 513-node skill graph. Left, Euclidean MDS: almost all nodes collapse into one blob in a corner. Right, Poincaré disk: nodes spread over the disk with role nodes labelled, such as AI/ML Engineering, Data Science and DevOps/SRE Engineering."
  caption: "The same skill graph in two geometries. Euclidean MDS collapses the hierarchy into one blob; the Poincaré disk spreads it out and encodes depth radially (Banf & Kuhn, FGWM 2026, Fig. 1)."
  fit: contain
thumb: /images/projects/hyperbolic-skills-thumb.png
summary: "Matching skills from a CV to a taxonomy is a nearest-neighbour search, almost always in Euclidean space. A taxonomy branches exponentially, Euclidean volume grows only polynomially, and the hierarchy collapses. We embedded a production taxonomy of 513 nodes in the Poincaré disk and measured the difference: 7.9 times higher mean average precision and 40 times stronger hierarchy preservation, with one artefact that still limits parent assignment."
stats:
  - { value: "7.9×", label: "mean average precision vs Euclidean MDS" }
  - { value: "1 % → 40 %", label: "Hits@1" }
  - { value: "40×", label: "hierarchy preservation (|ρ| level vs radius)" }
  - { value: "31–122×", label: "faster insertion of new skills by warm start" }
findings:
  - title: "Hyperbolic space keeps the hierarchy that Euclidean space loses"
    text: "On a 4-level taxonomy with 513 nodes and 548 edges, the Poincaré embedding reaches MAP 0.515 against 0.065 for Euclidean MDS, MRR 0.551 against 0.067, and cuts worst-case distortion from 4,609 to 1,580."
  - title: "Depth becomes radius"
    text: "The absolute correlation between hierarchy level and radial distance is 0.012 in the Euclidean embedding and 0.488 in the Poincaré disk (p < 10⁻⁴): roles sit nearer the centre, skills nearer the boundary."
  - title: "Curvature flags transferable skills without training"
    text: "Forman–Ricci curvature, computed in one pass over the edges, is negative for 96 % of them. The most negative edges connect high-degree nodes across sub-taxonomies, for example AI/ML Engineering and NLP Engineering (−23), and serve as candidates for cross-domain transferability."
  - title: "New skills can be added without retraining"
    text: "Freezing the existing embedding and optimising only new nodes from their parents' centroid is 31–122 times faster than a full retrain and keeps 54–61 % of global MAP. Precision for the new nodes themselves (0.60 at 5 % hold-out) exceeds the full retrain (0.50)."
  - title: "Open problem: radial band compression"
    text: "The ranking loss pushes all levels towards the boundary (mean radius above 0.94 for every level), so adjacent levels overlap. Assigning a skill to its parent domain by nearest neighbour is then worse than in Euclidean MDS: 15.6 % against 22.6 %."
role: "Lead and corresponding author, with Johannes Kuhn. Paper at FGWM 2026, the workshop of the GI Special Interest Group on Knowledge Management (Bremen, August 2026)."
collaborators: ["Johannes Kuhn (Perelyn)"]
links:
  - { label: "Related · curvature-guided lifting", url: "/projects/forman-ricci-lifting/" }
funding: ["German research allowance (Forschungszulage) · R&D projects certified by the BSFZ, 2026"]
figures:
  - src: /images/projects/hyperbolic-skills-table1.png
    alt: "Table comparing Euclidean and Poincaré embeddings on MAP, MRR, Hits@1, Hits@5, hierarchy correlation and worst distortion."
    caption: "Retrieval quality and hierarchy preservation on the 513-node taxonomy, with graph neighbours as ground truth (Table 1)."
  - src: /images/projects/hyperbolic-skills-bridges.png
    alt: "Table of the six edges with the most negative Forman–Ricci curvature, such as AI/ML Engineering to NLP Engineering with −23."
    caption: "Top bridge edges by Forman–Ricci curvature (Table 2)."
  - src: /images/projects/hyperbolic-skills-warmstart.png
    alt: "Table of warm-start insertion versus full retraining for 5, 10 and 20 percent held-out leaf nodes, with MAP, retention, time and speed-up."
    caption: "Warm-start insertion of held-out skills compared with full retraining (Table 3)."
---

## Semantic collapse

A competency taxonomy is close to a tree: each level roughly triples the number of nodes. In Euclidean space the room available at distance $r$ grows like $r^d$, so an exponentially branching hierarchy has to be squeezed. Skills from different branches that share vocabulary land next to each other ("data pipeline orchestration" and "container orchestration"), while siblings with different descriptions (React and Vue.js) are missed.

The Poincaré disk has the room. Its metric $g_{ij}(x) = \frac{4}{(1-\lVert x\rVert^2)^2}\,\delta_{ij}$ gives the geodesic distance

$$
d_{\mathbb{D}}(u,v) = \operatorname{arcosh}\!\left(1 + \frac{2\,\lVert u-v\rVert^2}{(1-\lVert u\rVert^2)(1-\lVert v\rVert^2)}\right)
$$

and the area of a disk of radius $r$ grows like $\pi e^{2r}$, which matches tree-like branching.

## Method

The taxonomy is a production system with four levels: 15 roles, 24 domains, 73 sub-domains and 401 skills. It is a directed acyclic graph, not a tree (6.2 % of nodes have several parents), with Gromov δ-hyperbolicity of 1.5.

Following Nickel and Kiela, nodes are embedded with a ranking loss over each edge $(u,v)$ and $k = 10$ sampled negatives:

$$
\mathcal{L} = \sum_{(u,v)\in E} \log \frac{e^{-d_{\mathbb{D}}(u,v)}}{e^{-d_{\mathbb{D}}(u,v)} + \sum_{i=1}^{k} e^{-d_{\mathbb{D}}(u,v'_i)}}
$$

optimised with Riemannian SGD after a burn-in phase and a hierarchy-aware initialisation. The baseline is classical multi-dimensional scaling of shortest-path distances.

## Retrieval in two spaces

In production the two signals stay separate. A text embedding says what a skill means; the hyperbolic graph embedding says where it sits in the taxonomy. Candidates are retrieved by text similarity and re-ranked by hyperbolic distance. Either model can be replaced without retraining the other.

Curvature adds a third, training-free signal. With $\mathrm{Ric}_F(v_i,v_j) = 4 - \deg(v_i) - \deg(v_j)$, the hubs "AI Implementation Consultant" and "NLP Engineering" come out as the main cross-domain bridges, which agrees with how these roles span several fields.

## What is not solved

Radial compression has to be fixed before seniority can be read off the radius. A radial regularisation that keeps roles near the centre and skills near the boundary is the proposed next step, and the moderate δ suggests trying mixed-curvature spaces.
