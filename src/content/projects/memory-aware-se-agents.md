---
title: "Memory-aware software engineering agents"
subtitle: "A survey of what coding agents remember, across ten production harnesses, ten MCP add-ons and the recent research"
start: 2026
end: 2026
era: perelyn
topics: [ai-engineering, knowledge-graphs]
status: published
order: 14
hero:
  src: /images/projects/memory-aware-se-agents-hero.png
  alt: "A matrix of twenty systems against twenty memory capabilities, marked supported, partial or absent. Rows: ten production coding agents (Claude Code, Gemini CLI, Codex CLI, Copilot, Cursor, OpenCode, Windsurf, Devin, Aider, OpenHands) and ten MCP community add-ons (claude-mem, Mem0, Graphiti/Zep, Cognee, AgentMemory, Letta/MemGPT, Codebase-Memory, Engram-MCP, Ourmem, Hindsight). Columns are grouped into memory types, memory operations, temporal, software engineering, collaboration and governance, and integration. The temporal and governance columns are almost entirely marked absent."
  caption: "Memory capability matrix: ten production harnesses and ten MCP community add-ons along 20 dimensions in six categories. Temporal versioning, bi-temporal validity and governance are absent almost everywhere (Banf et al. 2026, Table 1)."
  fit: contain
thumb: /images/projects/memory-aware-se-agents-thumb.png
summary: "Coding agents now work across the whole development lifecycle, yet each task begins without memory of earlier sessions, resolved bugs or accumulated project understanding. We compared ten production harnesses and ten MCP-based memory add-ons along 20 dimensions and classified the memory architectures in the recent literature. The result is an episodic-temporal deficit: no production harness ships episodic memory or temporal versioning natively."
stats:
  - { value: "10", label: "production harnesses" }
  - { value: "10", label: "MCP memory add-ons" }
  - { value: "20", label: "capability dimensions" }
  - { value: "0", label: "harnesses with native episodic memory or temporal versioning" }
findings:
  - title: "An episodic-temporal deficit"
    text: "All ten harnesses support human-written instruction files, and five generate memories automatically. None distinguishes factual from experiential knowledge, and none supports episodic memory or temporal versioning. The capabilities that matter most for agents that learn over time are the ones no tool implements."
  - title: "The community fills the gap through MCP, but not the temporal part"
    text: "We found over 40 MCP-based memory servers, and nine of ten major coding agents support MCP. Semantic memory is near-universal and episodic recall is emerging; temporal versioning and procedural memory remain nearly absent. Graphiti/Zep is the only reviewed production system with true bi-temporal validity intervals."
  - title: "Three architectures, three different strengths"
    text: "Extraction-based memory excels at factual recall but discards causal chains and reasoning paths. Self-managing memory preserves behavioural continuity but is hard to inspect or correct. Graph-based temporal memory supports causal reasoning and validity over time at the price of latency and complexity. No single paradigm covers all competency types."
  - title: "Experience helps only when it is distilled"
    text: "On the SWE Context Bench, summarised experience improves issue resolution while unfiltered experience hurts. Reported results also show a capacity threshold: 7B models do not benefit from experiential memory, 32B+ models gain clearly."
  - title: "Team memory and governance are open"
    text: "Memory research has a strong single-agent bias. Shared memory is vulnerable to injection attacks, no approach offers repository-aligned access control, and no orchestration layer decides which of several memory stores to consult or how to resolve conflicts between them."
role: "Lead author."
collaborators: ["Johannes Kuhn (Perelyn)", "Slawomir Garcarz (Perelyn)", "Max Becker (Perelyn)"]
links:
  - { label: "Paper · Fraunhofer Publica record", url: "https://publica.fraunhofer.de/entities/publication/3de395d3-5cf5-4140-b55b-d554c879559d" }
  - { label: "Workshop · AI4SE, application of AI for software engineering", url: "https://siebert-julien.github.io/ai4se-workshop/" }
  - { label: "Related · AI software factory", url: "/projects/ai-software-factory/" }
figures:
  - src: /images/projects/memory-aware-se-agents-paradigms.png
    alt: "A table comparing four memory paradigms, extraction, self-managing, graph-temporal and hybrid, on factual recall, behavioural continuity, causal reasoning, temporal grounding, transparency and setup complexity, with Mem0, Letta, Graphiti and MAGMA as representative systems."
    caption: "Memory architecture paradigms compared on the properties that matter for software engineering agents (Banf et al. 2026, Table 2)."
---

## The problem

An agent that resolves a bug across several files, discovers how a codebase is organised or takes part in a code review builds up a good deal of task-specific knowledge. When the session ends, that knowledge is gone. The next run repeats the investigation, rediscovers the constraints and relearns the project's conventions. Two things are missing in particular: episodic memory, meaning structured records of past sessions, debugging trajectories and the reasons behind decisions, and temporal versioning, meaning the ability to track when a piece of knowledge was valid, when it changed and when it went stale.

## What we compared

We selected ten production harnesses that were generally available as of June 2026, actively developed and widely adopted, and ten representative add-ons from over 40 memory servers built on the Model Context Protocol. Each was rated as supported, partial or absent on 20 dimensions in six categories: memory types and operations and temporal mechanisms, taken from the CoALA taxonomy and a recent survey of agent memory, plus software-engineering capabilities, collaboration and governance, and integration. Ratings rest on documentation, publications, hands-on testing where possible and community reports; ambiguous cases were rated conservatively.

## What the literature offers

Retrieval-augmented memory is the dominant paradigm; it underpins over 60% of the contributions to the ICLR 2026 MemAgents workshop. Three variants have reached production maturity: extraction-based memory, which stores atomic facts for similarity search; self-managing memory, where the model reads and writes its own hierarchical store; and graph-based temporal memory, which separates the time an event happened from the time the system learned of it and puts validity intervals on every edge.

For software engineering, graphs have three specific advantages. Code is already a graph of imports, inheritance and calls, so dependency tracking comes naturally. Decision records, review discussions and commit rationale form a causal graph that preserves why the code is the way it is. And a bi-temporal model maps directly onto software evolution: an API that is no longer valid, a convention adopted last month, a dependency that has been deprecated.

## Where the gaps are

- Resolution trajectories are discarded after each session; no production harness or community add-on integrates cross-session learning.
- No production agent, and only a tiny fraction of add-ons, track how long a piece of knowledge is valid.
- Convention retention, experience transfer, staleness detection and decision provenance are not evaluated by any benchmark.
- Software engineering craft knowledge is overwhelmingly procedural, yet procedural memory is the rarest type in both research and the community ecosystem.
- Assembling a full memory stack from MCP servers is manual integration work.

The survey is a snapshot of mid 2026, and its ratings come from documentation and hands-on testing, not controlled experiments. Its argument is that persistent, temporally grounded memory is the prerequisite for agents that learn alongside the teams they work with. That is the memory layer the [AI software factory](/projects/ai-software-factory/) needs.
