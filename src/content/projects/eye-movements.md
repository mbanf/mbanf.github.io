---
title: "Example-based rendering of eye movements"
subtitle: "Photo-realistic gaze for 3D morphable face models, learned from scans and rendered without a separate eyeball"
start: 2008
end: 2009
era: siegen
topics: [vision-assistive]
status: published
order: 76
hero:
  src: /images/projects/eye-movements-hero.png
  alt: "Two portrait paintings, each shown twice: on the left with the original gaze reproduced, on the right with the eyes looking in a new direction."
  caption: "The eye region of a reconstructed 3D face rendered back into paintings by Dürer and Ingres: the original gaze (left) and a new one (right) (Banf & Blanz, Eurographics 2009, Fig. 1)."
  fit: contain
thumb: /images/projects/eye-movements-thumb.png
summary: "Facial animation usually puts a rotating sphere behind a hole in the face mesh, and the seam shows. In my diploma work the eye stays part of one continuous face mesh. Eyelids and skin deform as learned from 3D scans, and the iris moves because the texture coordinates are interpolated, not the texture or the vertices."
stats:
  - { value: "11", label: "3D scans of one person as training data" }
  - { value: "9", label: "gaze directions, plus a wink and closed eyes" }
  - { value: "75,972", label: "vertices in the single continuous face mesh" }
  - { value: "800 × 800", label: "texels in the face texture" }
findings:
  - title: "A morphable model of texture coordinates"
    text: "The eyeball region gets its own texture map and a set of texture coordinates per gaze direction. Intermediate gazes interpolate the coordinates of the four nearest samples, so the iris slides across fixed vertices and stays undistorted."
  - title: "Occlusion without a second mesh"
    text: "When the eye closes, the eyelid vertices converge to a line and the eyeball polygons collapse with them. An alpha mask in texture space blends skin and eyeball along the lid, so no gap or hard edge appears between two meshes."
  - title: "Eyelids and skin move with the eye"
    text: "The same four interpolation weights drive the shape of the lids and the surrounding skin and the shift of the eye texture. The bulge of the upper lid and the fold above it follow the gaze as they did in the scans."
  - title: "Gaze transfers to other faces"
    text: "Because all faces share the morphable model's mesh, the eye texture and the learned differences in shape and texture coordinates can be added to a new face. That includes faces reconstructed from a single photo or a painting."
role: "This was my diploma thesis at the University of Siegen (submitted August 2008), supervised by Volker Blanz, and my first paper. I developed and implemented the method."
collaborators: ["Volker Blanz (University of Siegen)"]
links:
  - { label: "Paper · Computer Graphics Forum 28(2), Eurographics 2009", url: "https://doi.org/10.1111/j.1467-8659.2009.01406.x" }
figures:
  - src: /images/projects/eye-movements-mesh-texcoords.png
    alt: "A wireframe of the face mesh passing continuously over the eye, and a diagram of three gaze directions that each map a different mesh vertex to the pupil of one eye texture."
    caption: "The eye is part of the continuous face mesh. Each sample gaze direction has its own texture coordinates, so that the vertex under the pupil receives the pupil texel (Figs. 2 and 3)."
  - src: /images/projects/eye-movements-scans.png
    alt: "Two structured-light scans of a face with white marker dots, one looking sideways and one with the eyes closed."
    caption: "Two of the 11 structured-light scans used for training. The colour dots helped to establish correspondence (Fig. 5)."
  - src: /images/projects/eye-movements-texture-map.png
    alt: "An unwrapped face texture in cylindrical coordinates with two separate eye textures placed in the top corners."
    caption: "The 800 × 800 texture in cylindrical coordinates. The eyeball textures sit in the corners and are blended in along the eyelids (Fig. 7)."
  - src: /images/projects/eye-movements-transfer.png
    alt: "A face reconstructed from a photo, shown four times: the original, with new eye textures, and with two different gaze directions."
    caption: "New eye textures inserted into a face reconstructed from a photo (top right) and animated (bottom row) (Fig. 11)."
---

## The problem with eyeballs

Parametric and physics-based face models place a textured sphere behind an opening in the skin mesh and rotate it. That is anatomically right and visually awkward. The edge between skin and sphere is sharp where the rest of a scanned face is slightly blurred and noisy. Gaps open when the lids move. Coupling the rotation to the deformation of the lids takes manual work.

Example-based models such as the 3D morphable model avoid hand-built anatomy. They represent every face by the same mesh and learn from scans. Eyes break that scheme, because the lids hide different parts of the eyeball in every scan. There is no consistent place for a vertex that is sometimes pupil and sometimes covered.

## Interpolating where the texture is read

A morphable model writes a new face shape as a combination of example shapes. For a gaze between the sampled directions I interpolate the shape vectors $\mathbf{S}_i$ of the four nearest gaze samples:

$$
\mathbf{S} = \sum_{i=1}^{4} a_i \, \mathbf{S}_i , \qquad \sum_{i=1}^{4} a_i = 1
$$

This moves the eyelids and the surrounding skin. The eyeball region keeps its vertices and gets a separate, constant texture. What changes with gaze is where each vertex $k$ looks up its colour:

$$
\tilde{u}_k = \sum_{i=1}^{4} a_i \, \tilde{u}_{k,i} , \qquad \tilde{v}_k = \sum_{i=1}^{4} a_i \, \tilde{v}_{k,i}
$$

The weights $a_i$ are the same in both equations. The texture slides over the mesh while the mesh opens and closes underneath it. The paper compares this with three alternatives. A rotating sphere leaves seams. Cross-fading textures makes the iris fade out in one place and fade in at another. Interpolating vertex positions squeezes and stretches triangles at the lid.

## From scans to animation

The training data are 11 structured-light scans of one person at about 0.5 mm resolution: nine gaze directions, one wink and one with both eyes closed. Correspondence with the morphable model of 200 individuals is found by model fitting from five clicked points, and then refined along the eyelids with splines through six clicked points per eye. Scanners produce errors on the pupil and iris, so the eyeball vertices are moved onto a fitted sphere of 11 mm radius.

Rendering needs two texture lookups per fragment and a blend by the alpha mask, plus a specular map that makes the eyes glossier than the skin. With the eyes in the model, faces reconstructed from photographs and paintings can look somewhere else.

## Limits

Eyelashes are part of the texture, so they are only right for near-frontal poses and cast no shadow on the eyeball. Refraction at the cornea is not modelled.
