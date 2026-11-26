---
title: "AI software factory — agents between deterministic gates"
subtitle: "A pipeline in which coding agents do the work and tests, judges and people decide what ships"
start: 2026
end: null
era: perelyn
topics: [ai-engineering]
status: ongoing
order: 12
demo: factory
hero:
  src: /images/projects/ai-software-factory-hero.png
  alt: "The factory walkthrough at step six of eight. A rail of steps from intake to merge sits above a map of the system: an issue tracker feeds a classifier, which hands work to an orchestrator that drives spec agent, harness, verifier, human review and merge. Harness, verifier, tracing and error tracking are highlighted, with a rework loop from verifier back to harness. A panel shows simulated output of the rework alert."
  caption: "The factory during verification: three tests fail at gate 1, the change goes back to the harness through the rework loop, and the retry passes. The run and its numbers are illustrative."
  fit: contain
thumb: /images/projects/ai-software-factory-thumb.png
summary: "Coding agents write code quickly; the open question is what a team can vouch for. The software factory puts agents inside a fixed pipeline: a work item is triaged, enriched from an organisational knowledge base, turned into a spec, covered by tests, implemented, verified through three gates with an automatic rework loop, and only then handed to a person as a pull request. Model routing, tracing and an append-only event log make every step attributable."
stats:
  - { value: "8", label: "pipeline steps, intake to merge" }
  - { value: "3", label: "verification gates before human review" }
  - { value: "3", label: "governance tiers" }
findings:
  - title: "Tests come before the change"
    text: "For a migration, the existing code is the specification: it works. The factory first generates tests against the legacy code and requires all of them to pass. Those tests are the contract the migrated code has to meet."
  - title: "Deterministic gates around non-deterministic agents"
    text: "Nothing an agent writes moves on unverified. Gate 1 is lint, compile and tests. Gate 2 is a second model that judges the change against the spec and catches semantic errors tests miss. Gate 3 is an automated security scan. A failed gate triggers a rework loop; hard constraints on security and compliance cannot be overridden."
  - title: "The strong model plans, the cheap model executes"
    text: "A central router sends each call to a model chosen by risk and task: planning and security review go to the strongest model, routine execution to an efficient one. The same router enforces budgets, key management and data-residency rules."
  - title: "The knowledge base is the organisation's memory"
    text: "Agents start from operative rules, architecture decisions, conventions and earlier runs retrieved from a knowledge base, not from zero. What a run teaches, including what needed rework, is written back, so the next run starts better informed."
  - title: "Freedom at the start, enforcement at the end"
    text: "Governance has three tiers: company-wide infrastructure that is not negotiable, project-level guidelines that can be overridden with documentation, and free choice of editor, prompts and personal workflow, as long as the gates are passed."
role: "I work on the factory's architecture and on the research behind it at Perelyn, in particular how agents get the context and memory they need."
collaborators: ["The Perelyn team"]
links:
  - { label: "Survey · Memory-aware software engineering agents", url: "/projects/memory-aware-se-agents/" }
---

## The idea

An agent that can write a module in a minute changes where the effort in software goes. Writing gets cheap. Knowing whether the result is right, and being able to stand behind it, does not. The factory is built around that: agents do the work, and a fixed sequence of checks decides what moves forward. Each step has one job, a defined input and a defined output, so a large task is a path through a state graph and not one long prompt.

## The pipeline

1. **Intake.** A work item arrives from the issue tracker. A classifier decides whether it suits the factory and triages it.
2. **Context.** The orchestrator queries the knowledge base for rules, architecture documents, templates and earlier runs that apply.
3. **Spec.** A spec agent analyses the code and writes a structured plan: what changes, which dependencies are affected, which tests must pass.
4. **Tests.** The harness generates tests against the working code. They have to pass before anything is changed.
5. **Implementation.** The harness agent carries out the plan.
6. **Verification.** Three gates: deterministic checks, an LLM judge against the spec, a security scan. A failure sends the change back to the harness.
7. **Review.** A developer receives a pull request with the full record: what changed, why, which tests pass, what the judge said. The person has the last word.
8. **Merge.** The change is integrated and the lessons of the run go back into the knowledge base.

The walkthrough above plays one run, the migration of a single module from .NET Framework 4.8 to .NET 8. Its numbers are made up to show what each component reports.

## What surrounds the pipeline

- **Model router.** One gateway for every model call. It gives cost control per team and project, central key management, routing by data-residency rule, and routing by risk.
- **Knowledge base.** Not a document archive but operative rules: architecture decisions, conventions, security guidelines and successful earlier runs, found by semantic search and extended by a feedback loop.
- **Tracing and error tracking.** Every model call is recorded with input, output, model, cost and duration. Sentinels watch traces and errors and escalate.
- **Event log.** An append-only bus on which every step is written, so a run can be audited afterwards.

## Governance in three tiers

Not everything has to be controlled centrally, and not everything can be left open. Company-wide infrastructure is fixed: data residency, model routing, cost limits, key management and the audit trail. Project-level rules such as language conventions, tool choice and coverage thresholds are guidelines that a team may override if it documents why. Editor, prompts and personal workflow are the developer's choice. The beginning of the pipeline is about freedom and enablement, the end about standards and enforcement.

## Open questions

The factory depends on what its agents remember. Today's coding agents start each session without the history of earlier ones. What memory they would need, and what current tools and research provide, is the subject of our survey on [memory-aware software engineering agents](/projects/memory-aware-se-agents/).
