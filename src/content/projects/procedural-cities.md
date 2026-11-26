---
title: "On-demand creation of procedural cities"
subtitle: "A student project that generates streets, terrain and buildings at run time as the viewer moves through an endless city"
start: 2010
end: 2010
era: siegen
topics: [vision-assistive]
status: published
order: 78
hero:
  src: /images/projects/procedural-cities-hero.png
  alt: "A rendered city seen from above: blocks of buildings with orange roofs and blue windows, round towers, grey streets and green lots."
  caption: "A city generated on the fly, with streets, parcels and buildings (Banf et al. 2010, from Fig. 1)."
  fit: contain
summary: "Level designers model game cities by hand. In this project a city is computed while the user walks through it. Only the part around the viewer exists at any time, and a pseudo-random seed tied to position rebuilds every street and house exactly as it was when the user comes back."
findings:
  - title: "Generated around the viewer"
    text: "Streets are created only within a radius of the user's position. Parts left behind are discarded and rebuilt identically on return, because every object draws its random numbers from its position coordinates."
  - title: "Streets from recursive subdivision"
    text: "A base polygon is split recursively by straight or orthogonal lines and stored as a tree. Leaf polygons become building lots. A minimum street length, adjustable per area, yields a dense centre and looser suburbs."
  - title: "Terrain from a fluid simulation"
    text: "A height field starts as random numbers and is smoothed by fluid equations. More iterations give gentler landscapes. Streets and lots are sampled onto the grid so the mesh stays watertight."
  - title: "Buildings from grammars and lot shape"
    text: "Houses come from an XML split grammar or from area-dependent random shapes that adapt to the lot: round towers on triangular lots, and L, T, H and U shapes from basic blocks."
role: "First author of the paper. The work was done by a student project group at the Institute for Vision and Graphics, University of Siegen."
collaborators: ["M. Barth, H. Schulze, J. Koch, A. Pritzkau, M. Schmidt, A. Daraban, S. Meister, R. Sandhöfer, V. Sotke (student project group)", "C. Rezk-Salama and A. Kolb (University of Siegen)"]
figures:
  - src: /images/projects/procedural-cities-streets.png
    alt: "Two generated street networks, one irregular and one grid-like, and a diagram of a polygon being subdivided step by step with the matching tree."
    caption: "Free and orthogonal street division, and the tree that stores the subdivided polygons (Fig. 2)."
  - src: /images/projects/procedural-cities-terrain.png
    alt: "Four grey-scale height fields from noisy to smooth, labelled i = 1, 10, 100 and 1000, and three renderings of terrain with and without streets."
    caption: "The height field after 1, 10, 100 and 1000 iterations of the fluid simulation, and streets embedded in the resulting terrain (Fig. 7)."
  - src: /images/projects/procedural-cities-shapes.png
    alt: "Lot outlines filled with a circle, a square and a polygon, and L-, T-, H- and U-shaped building footprints with their 3D blocks."
    caption: "Lot subdivisions and area-dependent building shapes (Fig. 8)."
  - src: /images/projects/procedural-cities-city.png
    alt: "A wider aerial view of the generated city with shadows on streets and roofs."
    caption: "The generated city with shadow mapping (Fig. 10)."
---

## The idea

Cities in games and films are expensive to model, and they keep getting bigger. Our student project group built a framework that needs no modelled city at all. The road network, the landscape and the houses are computed at run time for the region the user is about to enter.

## How it works

The pipeline has three stages. The street module subdivides a base area into polygons and samples the visible part on a regular grid. The terrain module supplies a height for every sampling point. The building module fills each lot using shape grammars or randomised rules. Each polygon edge is half a street, and the other half comes from the neighbouring polygon. Sidewalks and rounded corners are derived from the same outlines.

The base area wraps around, so a user who walks out on one side enters another part of the city on the other. With a fixed seed the city looks the same on every visit.

Terrain and city are computed on the CPU. Environment mapping, shadow mapping, normal mapping, distance fog and a shader-controlled day and night cycle are added as rendering effects. A plugin interface lets other elements, such as vegetation, be placed on lots that stay free.

## Limits

Streets are straight and have one width. Polygons do not share information, so heights along shared edges are computed twice. Houses can intersect the terrain at their base.
