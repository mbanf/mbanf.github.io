---
title: "Tripartite GraphRAG — prompts built from a concept-anchored graph"
subtitle: "Objects, a plug-in ontology of concepts, and text chunks in one graph; choosing what goes into the prompt becomes node classification"
start: 2025
end: null
era: perelyn
topics: [knowledge-graphs]
status: published
order: 44
hero:
  src: /images/projects/tripartite-graphrag-schema.png
  alt: "Hand-drawn graph schema: yellow object nodes linked by Exhibits edges to green concept nodes, which belong to a concept class; blue text chunk nodes linked to concepts by Mentions edges and to sections and documents by Belongs-to and Has-successor edges."
  caption: "The tripartite schema. Objects of investigation (yellow) exhibit concepts from a curated ontology (green); text chunks (blue) mention them (Banf & Kuhn, FGWM 2025, Fig. 1)."
  fit: contain
summary: "Retrieval-augmented generation picks text chunks by embedding similarity, which gives noisy, incomplete prompts for questions with many aspects. We put a small domain ontology between the thing being examined and the source texts, store concept-specific extracts on the edges, and select prompt content by a per-concept statistical test. In a first healthcare experiment the prompts covered more concepts at a fraction of the length."
stats:
  - { value: "8", label: "concepts recovered on average, vs 4–6 for naive RAG" }
  - { value: "1.5–5.5k", label: "prompt tokens, vs 3–31k for naive RAG" }
  - { value: "27", label: "curated concepts in 4 classes" }
  - { value: "6", label: "cardiology guidelines as source documents" }
findings:
  - title: "Concept-specific extracts instead of generic summaries"
    text: "For every concept an LLM reads each text chunk and, if it is relevant, stores the extracted information on a concept–chunk edge. The compression keeps what matters for that concept, where a generic summary made at indexing time may drop it."
  - title: "Relevance is judged against each concept's own distribution"
    text: "The similarity between what an object exhibits and what a chunk says about a concept is ranked within that concept's empirical distribution of similarities. A chunk enters the prompt when it exceeds the quantile α (0.9 in the experiment), so one global similarity cut-off is not needed."
  - title: "Co-mentioned concepts support each other"
    text: "If a chunk passes for one concept, a second concept discussed in the same chunk is admitted at a lower threshold β (0.5). The rule is borrowed from the local independence structure of Markov random fields."
  - title: "Higher information density in a first experiment"
    text: "On three fictitious patient anamneses with 11 concepts each on average, Tripartite GraphRAG recovered about 8 concepts with prompts of roughly 1,500–5,500 tokens. Naive RAG recovered 4–6 with roughly 3,000–31,000 tokens, and often missed one of two source statements needed to assess a finding."
  - title: "New objects, concepts and documents need no entity resolution"
    text: "Because chunks attach to curated concepts and not to extracted entities, extending the graph does not require deduplicating entities. The evaluation so far is small and against a naive baseline; established ontologies such as SNOMED CT and standard benchmarks are the next step."
role: "Lead and corresponding author; designed the tripartite representation and the prompt-selection method with Johannes Kuhn."
collaborators: ["Johannes Kuhn (Perelyn)"]
links:
  - { label: "Paper · FGWM Workshop at KI 2025 (Potsdam), arXiv 2504.19667", url: "https://arxiv.org/abs/2504.19667" }
  - { label: "Related · graph-structured memory for agents", url: "/projects/graph-memory-agents/" }
funding: ["German research allowance (Forschungszulage) · R&D project certified by the BSFZ, 2025"]
figures:
  - src: /images/projects/tripartite-graphrag-anamnesis.png
    alt: "A fictitious patient anamnesis on the left and a guideline text chunk on the right, both linked to the concept blood pressure; the passages relevant to blood pressure are highlighted in red and repeated on the edges."
    caption: "Concept-specific pre-compression. Only the highlighted statements about blood pressure are stored on the edges between the anamnesis, the concept and the guideline chunk (Fig. 2)."
  - src: /images/projects/tripartite-graphrag-classification.png
    alt: "Sketch of the graph G with object o, concepts c_i and c_j and chunk t, transformed into a classification graph G' whose nodes x_i and x_j carry probabilities."
    caption: "From knowledge graph to classification graph: each concept–chunk edge related to an object becomes a node whose state says whether its content enters the prompt (Fig. 3)."
  - src: /images/projects/tripartite-graphrag-distribution.png
    alt: "Worked example with three patients, the concept blood pressure and two text chunks; a table of six cosine similarities and a histogram with the threshold alpha."
    caption: "Deriving the per-concept distribution P_c from all object–chunk similarities for one concept, and selecting the chunk whose similarity lies above α (Fig. 4)."
  - src: /images/projects/tripartite-graphrag-neo4j.png
    alt: "Screenshot of the generated medical knowledge graph in Neo4j with node labels Document, Section, Chunk, Table, Concept Class, Concept and Anamnesis."
    caption: "The generated graph in Neo4j: 6 documents, 157 sections, 282 chunks, 27 concepts and 10 anamneses (Fig. 5)."
  - src: /images/projects/tripartite-graphrag-comparison.png
    alt: "Two answers side by side: a short generic RAG answer and a longer Tripartite GraphRAG answer in which the patient finding, the guideline target and supporting statements are highlighted."
    caption: "Same question, two prompts. RAG answers generically; Tripartite GraphRAG links the patient's home blood pressure readings to the guideline targets (Fig. 6)."
---

## The idea

Language models hallucinate, cannot be updated quickly, and do not show their sources. Retrieval helps, but selecting chunks by embedding similarity is unreliable when chunk sizes vary and a query touches many topics. Knowledge graphs help more, yet building one by extracting and clustering entities from text is costly and brings entity resolution and deduplication with every extension.

We take a different route. A small ontology of domain concepts is plugged in as a middle layer. On one side sit the complex objects to be examined, for example a patient's anamnesis. On the other side sit the chunks of the source documents, connected among themselves by the lexical structure of sections and successors. Both sides are linked to concepts by an LLM pre-analysis: an object *exhibits* a concept, a chunk *mentions* it, and the edge stores the extracted statement.

## Selecting the prompt

For an object $o$, a concept $c$ and a chunk $t$, relevance is the cosine similarity of the two stored extracts:

$$
w_{o,c,t} = \cos\big(E(e_{o,c}),\, E(e_{c,t})\big)
$$

Collecting $w_{o,c,t}$ over all objects and chunks attached to $c$ gives an empirical distribution $P_c$. The content of edge $e_{c,t}$ becomes a binary node $x$ in a classification graph $G'_o$:

$$
x = 1 \quad \text{if} \quad P_c(w_{o,c,t}) > \alpha
$$

Two nodes are connected when their edges share a chunk. If $x_i = 1$ and the neighbouring concept satisfies $P_{c_j}(w_{o,c_j,t}) > \beta$ with a more lenient $\beta$, then $x_j = 1$ as well. The prompt lists, concept by concept, what the object exhibits, followed by the selected extracts with their document references, in the order the documents give them.

## First experiment

Six guidelines from the European Society of Cardiology were parsed into a graph with GPT-4o-mini and Neo4j. Four concept classes with 27 concepts (diseases, symptoms, medication, risk factors) were curated by hand, and GPT-4o generated fictitious anamneses and answered the final queries. With $\alpha = 0.9$ and $\beta = 0.5$ the prompts averaged 3,500 tokens.

The paper is explicit about the limits: three anamneses, fictitious data, a naive RAG baseline, hand-made ontology, and hyperparameters chosen empirically. Ongoing work plugs in established ontologies and moves to standard medical question-answering benchmarks.
