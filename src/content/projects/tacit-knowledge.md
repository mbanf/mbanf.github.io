---
title: "Knowledge vessels — keeping what experienced workers know"
subtitle: "Tacit knowledge in manufacturing as an agent memory problem, and the Model Context Protocol as the way agents reach the shop floor"
start: 2025
end: null
era: perelyn
topics: [knowledge-graphs, manufacturing-ml]
status: published
order: 50
hero:
  src: /images/projects/tacit-knowledge-hero.png
  alt: "Three boxes in a row: Capture (multimodal ingestion: on-the-job observation, agentic interviews, passive monitoring, retroactive synthesis), Organize (structured memory: episodic store, semantic knowledge graph, procedural memory, temporal versioning) and Transfer (contextual delivery: digital mentoring, real-time guidance, training scenarios), with a dashed feedback arrow labelled continuous learning."
  caption: "The Capture–Organize–Transfer framework. A feedback loop lets the agent refine what it knows from new worker interactions (Banf et al., FGWM 2026, Fig. 1)."
  fit: contain
summary: "An estimated 70 % of critical manufacturing knowledge is never written down, and the people who hold it are retiring. Current tools turn expertise into static documents. In a position paper we argue that it should be treated as agent memory: episodes, a knowledge graph and procedures, all versioned in time. A companion review looks at the Model Context Protocol as the standard interface between such agents and industrial systems."
stats:
  - { value: "70 %", label: "of critical manufacturing knowledge estimated to be unformalised" }
  - { value: "≤ 2 of 5", label: "memory capabilities in any surveyed system" }
  - { value: "17+", label: "commercial products in the landscape analysis" }
  - { value: "3", label: "stages: Capture, Organize, Transfer" }
findings:
  - title: "The field treats a memory problem as a documentation problem"
    text: "Process mining, interview-to-knowledge-graph tools, voice and video capture, connected-worker platforms and cognitive digital twins were assessed against episodic, temporal, procedural, consolidation and agentic capabilities. No surveyed system achieves more than two of the five."
  - title: "The episodic-temporal gap"
    text: "None of the surveyed systems stores situated events, such as who did what on which machine under which conditions, together with temporal versioning, or consolidates such episodes into general knowledge."
  - title: "Graphs fit every layer"
    text: "Episodes become event graphs linking actors, equipment, conditions and outcomes. Consolidated knowledge becomes an ontology-grounded knowledge graph. Procedures become decision trees with provenance edges back to the episodes they came from."
  - title: "Capture has to be minimally invasive"
    text: "Experts cannot leave the line for knowledge-engineering sessions. The framework combines passive mining of logs, ambient observation, brief agent-led interviews at natural pauses and continuous synthesis of shift notes, with the agent tracking what it does not yet know."
  - title: "MCP is promising for manufacturing, with thin evidence so far"
    text: "Our review of the Model Context Protocol covers predictive maintenance, production planning and control, and process automation. The one manufacturing study to date is at laboratory scale; latency, scalability, safety and the interface to OPC UA are open."
role: "Lead and corresponding author of the position paper; first author of the MCP review with Johannes Kuhn."
collaborators: ["Johannes Kuhn", "Emily Rasenecker", "Dominik Filipiak", "Max Becker", "Sebastian Fetz (all Perelyn)"]
links:
  - { label: "Related · graph-structured memory for agents", url: "/projects/graph-memory-agents/" }
  - { label: "Related · memory-aware software engineering agents", url: "/projects/memory-aware-se-agents/" }
figures:
  - src: /images/projects/tacit-knowledge-landscape.png
    alt: "Feature matrix of nine knowledge-capture approaches, from process mining to agent interviews, against episodic, temporal, procedural, consolidation and agentic capabilities; most cells are marked absent."
    caption: "Knowledge-capture approaches against five memory capabilities derived from the CoALA taxonomy and the bi-temporal model (Table 1)."
  - src: /images/projects/tacit-knowledge-memory-types.png
    alt: "Table mapping episodic, semantic and procedural memory to a manufacturing example, a representation and an architectural basis."
    caption: "Three memory stores with a manufacturing example each; all are versioned with bi-temporal validity intervals (Table 2)."
  - src: /images/projects/tacit-knowledge-mcp-architecture.png
    alt: "An MCP client on top, a JSON-RPC 2.0 protocol layer, four MCP servers for manufacturing, ERP/MES, maintenance and quality, and industrial data sources such as IIoT sensors, PLCs, SCADA, MES and ERP at the bottom."
    caption: "An MCP architecture for manufacturing: one client, a protocol layer and domain servers in front of existing infrastructure (Banf & Kuhn, Workshop AI in Production at KI 2025, Fig. 1)."
---

## The knowledge that leaves with people

In Germany, 13.4 million workers, 31 % of the labour force, will pass the legal retirement age by 2039. 57 % of the positions that cannot be filled are in occupations with dual vocational training, the roles where tacit knowledge is most concentrated. At the same time only 17 % of German manufacturing companies actively deploy AI. The Mittelstand is the most exposed to this loss and the least equipped to counter it.

Tools exist, at least 17 commercial products among them. They record procedures and lose the context, or seek knowledge actively and store it as flat documents. What an experienced technician knows is tied to situations: this press, after a humid weekend, with that supplier's material.

## Capture, Organize, Transfer

**Capture.** The agent collects knowledge while experts work, across a spectrum from fully passive to lightly interactive, and asks questions as an apprentice would: "did you do that because…?"

**Organize.** Following the CoALA taxonomy, knowledge goes into three connected stores. Episodic memory holds events as tuples of trigger, context, action, outcome, actor and timestamp, linked to sensor snapshots. Semantic memory holds what several episodes have in common. Procedural memory holds step sequences with links to the episodes that justified each step. Every store is bi-temporal: when something was true, and when the system learned it. A consolidation loop promotes recurring patterns from episodes to general knowledge.

**Transfer.** New workers get the knowledge in context: digital mentoring, guidance during the task, and training scenarios built from real episodes. Their interactions flow back into capture.

The paper walks through a bearing failure after a material substitution to show the three stages on one case. It presents an architecture for discussion, without an implementation, and names its own open questions: where the boundary of what can be expressed lies, how to avoid weakening apprenticeship, what belongs in the graph when anything might be relevant, and whether structured memory is needed at all once models and context windows grow. We argue it is, because the knowledge spans years, validity changes over time, and safety-critical use needs provenance.

## MCP on the shop floor

An agent that preserves knowledge also has to reach machines and systems. The Model Context Protocol standardises that connection through resources, tools and prompts over JSON-RPC. Our review for the Workshop AI in Production at KI 2025 asks how far this carries in manufacturing. Resources could give models uniform access to sensor data and maintenance records; tools could close the gap between predicting a failure and acting on it; prompts could encode planning practice. The literature is young. The first study specific to manufacturing shows an LLM planning and executing multi-step processes on a laboratory system. How MCP behaves under real-time, safety and scale requirements, and next to established protocols such as OPC UA, has not been examined yet.
