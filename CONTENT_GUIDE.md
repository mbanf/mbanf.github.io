# Content guide for project pages

One Markdown file per project in `src/content/projects/<slug>.md`. Schema: `src/content.config.ts`.

## Frontmatter

```yaml
---
title: "Short name — what it is"          # plain, no hype
subtitle: "One line under the title"
start: 2024
end: null                                  # null = ongoing
era: perelyn                               # siegen | carnegie | fabforce | generegulation | perelyn
topics: [geometric-dl]                     # ids below, most specific first
status: published                          # published | preprint | in-preparation | ongoing | legacy
order: 40                                  # lower = earlier within a group
hero:
  src: /images/projects/<slug>-hero.png
  alt: "What the image shows, for someone who cannot see it."
  caption: "What to look at, plus source (Author et al., Venue Year, Fig. N)."
  fit: contain
thumb: /images/projects/<slug>-thumb.png   # optional, ~16:9 card image if the hero crops badly
summary: "Two or three sentences. The problem, what was done, the result."
stats:                                     # optional, max 4 headline numbers from the source
  - { value: "0.754", label: "AUROC on ATRM" }
findings:                                  # 3–5 key findings / takeaways
  - title: "Short claim"
    text: "One or two sentences with the evidence and the number."
role: "What Michael did. Only what the source supports."
collaborators: ["Name (Affiliation)"]
links:
  - { label: "Paper · Venue Year", url: "https://doi.org/…" }
figures:
  - src: /images/projects/<slug>-fig2.png
    alt: "…"
    caption: "…"
demo: forman                               # optional interactive component
explore: { label: "Open the atlas", url: "/explore/<file>.html", note: "…" }   # optional
funding: ["Funder · programme"]
---
```

Topic ids: `gene-regulation`, `binding-variation`, `plant-metabolism`, `genomic-fm`,
`geometric-dl`, `knowledge-graphs` (graphs & language models), `ai-engineering`
(AI software engineering / agentic coding), `manufacturing-ml`, `vision-assistive`.

## Body

- 2–4 short `##` sections. Lead with the idea, not the history.
- Plain, concrete sentences. First person singular or "we" as in the source. No filler,
  no superlatives, no "novel", no rhetorical questions.
- Every number, name, date and claim must come from a source file. If the source does not
  say it, leave it out. Never invent a publication, venue, DOI or URL; omit a link rather
  than guess it.
- Equations: LaTeX with `$inline$` and `$$display$$` (KaTeX at build time).
- Internal links: `/projects/<slug>/`.

## Images

- `public/images/projects/<slug>-<name>.png|jpg`, referenced as `/images/projects/…`.
- Use the real figures from the papers, theses, slides and material folders. No drawn
  placeholders.
- Max 1800 px wide; flatten transparency onto white; crop tight to the figure.
- Check every crop by eye before using it.

## Validate

`python3 scripts/check_fm.py src/content/projects/<slug>.md`
