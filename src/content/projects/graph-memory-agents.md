---
title: "Graph-structured memory for agents"
subtitle: "A survey of how LLM agents remember with graphs, and why the geometry those graphs are embedded in matters"
start: 2025
end: null
era: perelyn
topics: [knowledge-graphs, geometric-dl]
status: published
order: 48
hero:
  src: /images/projects/graph-memory-agents-hero.png
  alt: "Hand-drawn progression along an axis of expressivity against cost of complexity: flat memory as scattered points, a knowledge graph, a hierarchical tree, a multi-graph with two linked layers, and a geometric representation drawn as a Poincaré disk."
  caption: "From flat memory to geometric representations. Production systems work at the knowledge-graph and hierarchical levels; geometric representations are largely unexplored (Banf et al., FGWM 2026, Fig. 1)."
  fit: contain
summary: "Most LLM agents start every session from scratch, or compress everything they have seen into the prompt. Storing knowledge in a graph and retrieving selectively works better, but every current system embeds that graph in flat Euclidean space. We surveyed more than 30 graph-memory systems from 2023 to 2026 and argue that their three recurring limits are geometric, with remedies already proven in retrieval and knowledge-graph reasoning."
stats:
  - { value: "30+", label: "graph-memory systems surveyed, 2023–2026" }
  - { value: "60 %", label: "use entity-relation knowledge graphs" }
  - { value: "57 %", label: "implement no temporal mechanism" }
  - { value: "6", label: "architectural patterns identified" }
findings:
  - title: "Entity-relation graphs dominate, time is mostly missing"
    text: "Entity-relation knowledge graphs account for 60 % of the surveyed graph-memory papers. 57 % implement no temporal mechanism and only 20 % go beyond timestamps; Graphiti/Zep's bi-temporal model, with validity intervals on every edge, is the most complete."
  - title: "Retrieval is almost entirely training-free"
    text: "Personalized PageRank, Leiden communities, recency decay and multi-strategy fusion power every deployed system, at 10–150 ms on any graph. Only a small fraction of the surveyed work uses GNN message passing."
  - title: "Graph memory helps small models most"
    text: "Across independently reported results, GAM improves F1 over Mem0 by 39 % with a 7B model but by 7 % with GPT-4o, and a trained 4B model with graph memory outperforms the 8B baseline. The studies use different benchmarks, so the trend still needs a controlled test."
  - title: "Three limits, one cause"
    text: "Cognitive accuracy stays below 25 % on LoCoMo-Plus, most systems cannot reason about time, and embeddings collapse as memory grows. We argue these come from embedding non-flat structures in flat space."
  - title: "Geometry offers concrete remedies"
    text: "Forman–Ricci curvature flags the edges where multi-hop retrieval degrades, in one pass and without training. Hyperbolic embeddings keep abstract topics and specific facts apart. Lie-group rotations fuse entities, relations and time. None of this requires retraining the LLM."
role: "Lead and corresponding author of the survey, written with the Perelyn team. Speaker at NODES 25, Neo4j's developer conference (6 November 2025), with the talk “Building Evolving AI Agents Via Dynamic Memory Representations Using Temporal Knowledge Graphs”."
collaborators: ["Johannes Kuhn, Slawomir Garcarz, Liliya Imasheva, Dominik Filipiak, Marc Stiller, Christian Mader, Gustaw Kalek, Maximilian Schattauer, Anton Steuer, Grzegorz Luczyna, Konstantin Gärtner, Emily Rasenecker, Max Becker and Sebastian Fetz (all Perelyn)"]
links:
  - { label: "Related · memory-aware software engineering agents", url: "/projects/memory-aware-se-agents/" }
  - { label: "Related · hyperbolic embeddings for a skill taxonomy", url: "/projects/hyperbolic-skills/" }
  - { label: "Related · curvature-guided lifting", url: "/projects/forman-ricci-lifting/" }
figures:
  - src: /images/projects/graph-memory-agents-systems.png
    alt: "Table of graph-based agent memory systems grouped into production and multi-strategy systems, hierarchical and multi-graph architectures, entity-relation KG systems, temporal-aware systems, RL and learned retrieval, GNN and higher-order systems, and multi-agent and procedural systems, with columns for graph type, temporal mechanism, retrieval, evolution, best score and benchmark."
    caption: "The surveyed systems by architectural pattern, temporal mechanism and retrieval strategy (Table 1)."
---

## Memory as a retrieval problem

Flat memory, such as triplet stores, key-value extraction or embedded chunks, handles factual recall. It fails on temporal reasoning, multi-hop inference and knowledge that changes. Benchmarks show the gap: LoCoMo-Plus reports cognitive accuracy below 25 % across Mem0, Letta and Zep, and MemoryAgentBench finds every method below 7 % on multi-hop conflict resolution.

A graph changes the question from *what to discard* to *how to find the right subgraph*. The survey sorts the systems into four established patterns (entity-relation knowledge graphs, hierarchical event graphs, bipartite and associative graphs, multi-graph composites) and two emerging ones (hypergraph memory and procedural strategy graphs), with temporal grounding as a dimension across all of them.

## Time as a first-class property

This is the part I presented at NODES 25. The design principles are short: a graph as memory architecture, human-readable and schema-less; hybrid retrieval by semantic similarity and graph traversal; and statements that are invalidated, never deleted. A bi-temporal model keeps two intervals on every node and edge: when a fact was true in the world, and when the system believed it. That allows questions such as "what did we believe on 1 October?" and corrections after the fact.

The talk walks through an example with Graphiti and Neo4j. A first study reports that a drug lowers blood glucose; a later one finds no effect. The second study does not overwrite the first. The entity for the drug is updated with the conflicting evidence, the earlier finding is marked invalid from that point on, and the history stays queryable. The open questions are the ones the survey also names: recurring events and facts that hold over several separate intervals do not fit the bi-temporal model well, and time may deserve its own structure in the graph instead of living in properties.

## Where geometry comes in

**Bottlenecks.** Selective retrieval fails when information from many nodes has to pass through one bridge edge. Discrete Ricci curvature diagnoses this per edge; curvature-based flows offer an alternative to Leiden for consolidation; and [lifting graphs to hypergraphs](/projects/forman-ricci-lifting/) can restore multi-hop connectivity.

**Semantic collapse.** As memory grows, hierarchies are pressed into too little Euclidean volume. Hyperbolic space separates levels by construction, as we measured on a [skill taxonomy](/projects/hyperbolic-skills/).

**Time.** Entities, relations and timestamps live in different spaces. Lie groups such as $SO(n)$ have a vector space as tangent space, so heterogeneous factors can be combined there.

The survey ends with a research agenda. The techniques are proven for retrieval and knowledge-graph reasoning; building them into persistent, cross-session memory with a graph that keeps changing is the open problem. The same argument applied to coding agents is on the [memory-aware software engineering agents](/projects/memory-aware-se-agents/) page.
