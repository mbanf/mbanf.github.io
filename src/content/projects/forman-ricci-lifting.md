---
title: "Curvature-guided lifting against over-squashing"
subtitle: "Forman–Ricci curvature finds a graph's backbone; lifting it to hyperedges shortens the paths that message passing cannot cross"
start: 2024
end: 2026
era: perelyn
topics: [geometric-dl]
status: published
order: 40
demo: forman
hero:
  src: /images/projects/forman-ricci-lifting-hero.png
  alt: "Three panels: a graph G with two dense clusters joined by a chain; the same graph with a Forman–Ricci curvature value on every edge and a histogram of the values split at a threshold θ; the resulting hypergraph H with red and blue hyperedges."
  caption: "Structural lifting γ: G → H for θ = −1 on an unweighted graph. Red hyperedges collect edges with Ric_F ≥ θ, blue ones edges with Ric_F < θ (Banf et al., HOOC 2025, Fig. 3)."
  fit: contain
summary: "Message-passing networks lose information that has to travel far or through a bottleneck. We use Forman–Ricci curvature, an edge statistic that costs one pass over the edges, to split a graph into cluster edges and backbone edges, and lift both to hyperedges. On four graph-classification benchmarks the lifted data improved GCN and GAT in 6 of 8 cases and three hypergraph models in 10 of 12."
stats:
  - { value: "6 / 8", label: "GCN and GAT cases improved by lifting" }
  - { value: "10 / 12", label: "hypergraph-model cases improved" }
  - { value: "0.63 → 0.72", label: "UniGNN2 on NCI1, original vs lifted" }
  - { value: "2nd", label: "best connectivity-based lifting, ICML TDL Challenge 2024" }
findings:
  - title: "Curvature separates clusters from backbone without training"
    text: "For an unweighted graph the Forman–Ricci curvature of an edge is 4 − deg(u) − deg(v). In this edge-based form, strongly negative values mark edges inside dense regions, and values near zero mark long-range interactions, bottlenecks and boundaries."
  - title: "A threshold on the curvature distribution defines the lifting"
    text: "A hyperparameter θ, set directly or as a quantile of the empirical curvature distribution, splits the edges into two classes. Connected nodes of each class form one hyperedge, so a whole bottleneck path becomes a single hop."
  - title: "Standard GNNs benefit from the lifted data"
    text: "Averaged over precision, recall, AUROC and accuracy on NCI1, NCI109, PROTEINS and OGBG-Molhiv, GCN and GAT did better on the lifted datasets in 75 % of test cases (6 of 8)."
  - title: "Hypergraph networks benefit too"
    text: "EDGNN, AllSetTransformer and UniGNN2 already encode higher-order interactions, yet a preceding curvature lifting improved them in 80 % of test cases (10 of 12), for example EDGNN on PROTEINS from 0.67 to 0.73."
  - title: "Available in TopoBench"
    text: "An earlier version of the lifting is part of the TopoBench library. It entered as our submission to the ICML Topological Deep Learning Challenge 2024, where it placed 2nd for best connectivity-based lifting and 3rd for best lifting to the graph, hypergraph or combinatorial domain."
role: "Lead and corresponding author. Developed the lifting with the Perelyn team and presented it at the HOOC workshop (RWTH Aachen, August 2025), the Helmholtz AI Conference 2025 and IOCMA 2026."
collaborators: ["Dominik Filipiak (Perelyn; Adam Mickiewicz University, Poznań)", "Max Schattauer (Perelyn)", "Liliya Imasheva (Perelyn)", "Johannes Kuhn (Perelyn)"]
links:
  - { label: "Paper · HOOC Workshop 2025, arXiv 2508.11390", url: "https://arxiv.org/abs/2508.11390" }
  - { label: "Code · TopoBench on GitHub", url: "https://github.com/geometric-intelligence/TopoBench" }
  - { label: "TopoBench and the TDL challenges", url: "/projects/topobench/" }
figures:
  - src: /images/projects/forman-ricci-lifting-oversquashing.png
    alt: "A small tree-like graph shown at message-passing layers 0 to 3; red arrows show information flowing towards one node, which becomes a bottleneck."
    caption: "Over-squashing. Information propagates one hop per layer. Node v_β is a bottleneck, and with three layers the features of v_j never reach v_i, which is four hops away (Fig. 1)."
  - src: /images/projects/forman-ricci-lifting-curvature.png
    alt: "A sphere, a flat grid and a saddle surface with geodesics drawn on them; below, a clique, a grid graph and a tree."
    caption: "Curvature and its graph analogues. Geodesics converge on a sphere (K > 0), stay parallel in the plane (K = 0) and diverge on a saddle (K < 0); cliques, grids and trees are the discrete counterparts (Fig. 2)."
  - src: /images/projects/forman-ricci-lifting-results.png
    alt: "Table of scores for GCN, GAT, AllSetTransformer, EDGNN and UniGNN2 on NCI1, NCI109, OGBG-Molhiv and PROTEINS, each on the original and the curvature-lifted dataset."
    caption: "Original versus lifted datasets (rows marked Ric_F) across graph and hypergraph architectures; the better of each pair is in bold (Table 1)."
---

## The problem

A message-passing network updates each node from its neighbours, layer by layer:

$$
\mathbf{x}_i^{(l)} = \varphi^{(l)}\Big(\mathbf{x}_i^{(l-1)},\ \bigoplus_{j \in \mathcal{N}(v_i)} \psi^{(l)}\big(\mathbf{x}_i^{(l-1)}, \mathbf{x}_j^{(l-1)}, \mathbf{e}_{i,j}\big)\Big)
$$

After $l$ layers a node sees its $l$-hop neighbourhood. That neighbourhood can grow exponentially while the node's representation stays the same size, so signals from distant nodes are compressed through few paths and lost. The effect is called over-squashing. It is measured by the Jacobian $\partial \mathbf{x}_i^{(l)} / \partial \mathbf{x}_j$, which is bounded by powers of the graph's normalised adjacency matrix: the structure of the graph itself decides how bad it gets.

## The metric

Curvature describes how space bends locally, and it has discrete versions for graphs. We use Forman–Ricci curvature because it is purely edge-based and scales to large networks, where Ollivier–Ricci curvature needs optimal transport. For an edge $e$ between nodes $v_i, v_j$ with weights $\omega$:

$$
\mathrm{Ric}_F(e) = \omega(e)\left(\frac{\omega(v_i)}{\omega(e)} + \frac{\omega(v_j)}{\omega(e)} - \sum_{e_{v_i} \sim e,\ e_{v_j} \sim e}\left[\frac{\omega(v_i)}{\sqrt{\omega(e)\,\omega(e_{v_i})}} + \frac{\omega(v_j)}{\sqrt{\omega(e)\,\omega(e_{v_j})}}\right]\right)
$$

For an unweighted graph it reduces to $\mathrm{Ric}_F(u,v) = 4 - \deg(u) - \deg(v)$. Edges between high-degree nodes get strongly negative values; they sit where edges spread out in many directions. Edges with $\mathrm{Ric}_F(e) \approx 0$ are the long-range interactions, bottlenecks, interfaces and boundaries.

## The remedy

Curvature-guided rewiring adds edges around bottlenecks, but a graph can still only express pairwise relations. We lift instead. A threshold $\theta$, chosen directly or as a quantile of the empirical curvature distribution, separates two kinds of hyperedge: one built from edges with $\mathrm{Ric}_F(e) \geq \theta$ (the backbone that connects communities) and one from edges with $\mathrm{Ric}_F(e) < \theta$ (the clusters). Nodes joined by edges of the same class end up in the same hyperedge of $\mathcal{H} = (V, \mathcal{E}_\mathcal{H})$. Distant nodes along the backbone become direct neighbours in the hypergraph.

## About the demo

The demo above computes the unweighted curvature on a small random graph with three communities. Drag θ to move edges between the two classes and see which groups of nodes the lifting would merge into hyperedges.
