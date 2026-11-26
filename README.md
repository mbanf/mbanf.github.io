# Michael Banf · personal research site

Static site built with [Astro](https://astro.build), deployed to GitHub Pages at
`mbanf.github.io`. The same projects are shown two ways, **by time** (five periods) and
**by topic** (nine topics). Every project has its own page with a hero figure, headline
numbers, key findings, the text, the figures and the related publications.

## Run locally

```bash
npm install
npm run dev        # http://localhost:4321
npm run build      # static output in dist/
npm run preview    # serve dist/
```

Node ≥ 22.23.4 (the deploy workflow uses Node 24).

## Deploy

Push to `main`. `.github/workflows/deploy.yml` builds and publishes to GitHub Pages
(repository setting: Pages → Source → GitHub Actions).

## Where things live

```
src/data/profile.json        name, headline, bio, links, portrait
src/data/eras.json           the five periods of the timeline
src/data/topics.json         the topic axis (id, title, short name, colour)
src/data/publications.json   all publications; `project` links an entry to a project page
src/data/funding.json        grants and the venues strip on the home page
src/data/affiliations.json   the "where the work was done" logo row
src/content/projects/*.md    one file per project (frontmatter + Markdown body)
src/content.config.ts        the frontmatter schema
src/components/demos/        interactive components (FormanDemo, FactoryDemo)
src/styles/global.css        the design system (tokens at the top)
public/images/projects/      hero images and figures, named <slug>-<name>.png
public/images/thumbs/        small card images, generated
public/explore/              stand-alone interactives (the TRIDENT atlas)
scripts/check_fm.py          validates project frontmatter and image paths
scripts/make_thumbs.py       regenerates the card images
CONTENT_GUIDE.md             how a project page is written
```

## Adding or changing a project

1. Write `src/content/projects/<slug>.md` following `CONTENT_GUIDE.md`. The fields that
   shape the page: `hero`, `stats` (up to four headline numbers), `findings` (the key
   findings, three to five), `figures`, `links`, `role`, `collaborators`, `funding`.
2. Put images in `public/images/projects/`.
3. `python3 scripts/check_fm.py src/content/projects/<slug>.md`
4. `python3 scripts/make_thumbs.py` (needs Pillow and PyYAML) to refresh the card images.
5. Point the matching entries in `src/data/publications.json` at the slug.

The project then appears in both views on the home page, on the publications page and at
`/context/<slug>.json`.

Equations are written in LaTeX (`$…$`, `$$…$$`) and rendered at build time with KaTeX.
Fonts (Newsreader, Geist, Geist Mono) are bundled with the site, so pages make no
third-party requests; the TRIDENT atlas under `public/explore/` still loads Google Fonts.

## Interactive components

A project page mounts a component when its frontmatter has `demo: <name>`; the mapping is
in `src/pages/projects/[slug].astro`. A full-page interactive goes into `public/explore/`
and is linked with the `explore` field.

## Planned: asking a project questions

Each project is also published as a context pack at `/context/<slug>.json` (summary,
findings, text, figures, publications). GitHub Pages is static, so a chat needs a small
proxy in front of the model API; the widget would send the pack and the visitor's question
to it.
