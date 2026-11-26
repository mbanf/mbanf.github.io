---
title: "Dual Support Vector Fields"
subtitle: "A conditional random field with support vector machines in both potentials, built to find man-made structures in photographs"
start: 2012
end: 2013
era: siegen
topics: [vision-assistive]
status: published
order: 72
hero:
  src: /images/projects/dual-support-vector-fields-hero.png
  alt: "Four natural scenes shown twice, with white squares marking image patches labelled as man-made. The top row has fewer squares on bushes and trees than the bottom row."
  caption: "Dual Support Vector Fields (top) against the same classifier without the field (bottom). The field removes isolated false detections in vegetation (thesis, Fig. 11.10)."
  fit: contain
summary: "A blind user who explores a photo by sound needs to know where the buildings are, and cannot check a wrong label by eye. I built a conditional random field whose unary and pairwise potentials are both driven by a non-linear support vector machine, with a feature set made for man-made structure. A second classifier decides which object detections are safe to announce."
stats:
  - { value: "72.18%", label: "detection rate on Kumar's 129 test images" }
  - { value: "1.74", label: "false positives per image, down from 2.53 without the field" }
  - { value: "533 / 533", label: "incorrect object detections rejected" }
  - { value: "21 / 27", label: "correct object detections kept" }
findings:
  - title: "One scalar instead of a weight vector"
    text: "Because the pairwise potential reuses the SVM posteriors, training the field means training one SVM and then fitting a single scalar by gradient ascent on a convex penalised pseudo-likelihood."
  - title: "The features account for the gain in detections"
    text: "Without any field, my feature set with a non-linear SVM detects 72.58% of man-made patches. Kumar and Hebert's logistic classifier reaches 61.79% on the same data, at a similar false positive rate (2.28 against 2.53 per image)."
  - title: "The field removes false positives"
    text: "Adding the SVM-based interaction keeps the detection rate at 72.18% and lowers false positives from 2.53 to 1.74 per image. That matches Kumar's Discriminative Random Field (72.54%, 1.76) with a single interaction parameter instead of a weight vector."
  - title: "Nothing wrong gets announced"
    text: "On 560 object detections in 30 test images, the verification classifier rejected all 533 incorrect ones and kept 21 of the 27 correct ones. A plain threshold kept 13 and a two-feature SVM kept 18, and each let 4 false detections through."
  - title: "Fast enough for interactive use"
    text: "Features and labelling take 7 to 14 seconds per image, and verification about 3 seconds, on a 2.53 GHz Intel i5."
role: "I developed the model, the feature set and the verification algorithm as part of my doctoral research, and wrote the paper with my advisor Volker Blanz."
collaborators: ["Volker Blanz (University of Siegen)"]
figures:
  - src: /images/projects/dual-support-vector-fields-crf.png
    alt: "A photo of a farmhouse overlaid with a grid of label nodes, each connected to its neighbours and to an observation node below."
    caption: "The image as a conditional random field. Each site has a label and local data, and neighbouring labels interact (thesis, Fig. 11.6)."
  - src: /images/projects/dual-support-vector-fields-gabor.png
    alt: "Three edge maps of a street with houses: gradient strength, thinned edges, and edges coloured by orientation."
    caption: "Gabor voting: edge strength, thinned edges after non-maximum suppression, and edge orientation in colour (thesis, Fig. 11.7)."
  - src: /images/projects/dual-support-vector-fields-lines.png
    alt: "Two scenes, each shown with detected line segments, the orientation-coded edge map, and the line segments that remain after filtering."
    caption: "Line segments are grouped into 8 orientations and kept only if they lie on an edge of similar orientation (thesis, Fig. 11.8)."
  - src: /images/projects/dual-support-vector-fields-corners.png
    alt: "A lighthouse on rocks and a castle on a river, each shown with all detected corner points and with only the corner points on near right-angle junctions."
    caption: "From all Shi–Tomasi corners (left), only those on near right-angle junctions are counted (right) (thesis, Fig. 11.9)."
  - src: /images/projects/dual-support-vector-fields-results.png
    alt: "Thirteen photographs of houses, castles, a ship and a town with white squares over the detected man-made structures."
    caption: "Man-made structures detected by Dual Support Vector Fields (thesis, Fig. 11.11)."
  - src: /images/projects/dual-support-vector-fields-ambiguity.png
    alt: "A farmhouse photo with two small framed patches enlarged; both show a blurred vertical edge."
    caption: "Tree and building regions can look the same in a small patch. Context resolves the ambiguity (thesis, Fig. 11.5)."
  - src: /images/projects/dual-support-vector-fields-verification-pipeline.png
    alt: "Three boxes: categorization of object classes, detection of objects, and verification or falsification of object detections, with a dashed arrow from the first to the third."
    caption: "Categorisation and detection run first. Their results are then passed to a classifier that verifies or falsifies each detection (thesis, Fig. 11.14)."
  - src: /images/projects/dual-support-vector-fields-mst.png
    alt: "A photo of a jockey on a horse shown four times with the bounding boxes for car, cat, horse and person, connected by green lines."
    caption: "Minimum spanning trees over the detections of each class. Their edge lengths measure how clustered the detections are (thesis, Fig. 11.16)."
  - src: /images/projects/dual-support-vector-fields-verification-examples.png
    alt: "Five small photos with detection boxes: two false person detections on cars, one correct cat and two correct airplanes."
    caption: "Cases where the verification classifier is right and a classifier on the raw scores is not (thesis, Fig. 11.17)."
---

## Why another random field

The [sonification system](/projects/sonification/) tells a blind user whether the patch under the finger is man-made or natural. A classifier that looks at each patch alone makes scattered mistakes. A branch against the sky can look like the edge of a roof. Labels of neighbouring patches should support each other where the image data agrees.

Kumar and Hebert's Discriminative Random Field does this. The image is divided into sites $s_i$ with labels $x_i \in \{-1, 1\}$ for natural and man-made, and the posterior over all labels $\mathbf{x}$ given the image data $\mathbf{y}$ is

$$
p(\mathbf{x} \mid \mathbf{y}) = \frac{1}{Z} \exp\Big( \sum_{i \in V} A(x_i, \mathbf{y}) + \sum_{i \in V} \sum_{j \in N_i} I(x_i, x_j, \mathbf{y}) \Big)
$$

with an association potential $A$ for each site, an interaction potential $I$ for each pair of neighbours, and the partition function $Z$. In their model $A$ is a logistic classifier on transformed features, and $I(x_i, x_j, \mathbf{y}) = x_i x_j \, \mathbf{v}^{T} \boldsymbol{\mu}_{ij}(\mathbf{y})$ has its own weight vector $\mathbf{v}$ over the concatenated features of both sites.

## The model

I use a non-linear support vector machine for the association potential. Its decision values are converted into posterior probabilities:

$$
A(x_i, \mathbf{y}) = \log p_{\mathrm{svm}}(x_i \mid \mathbf{y}_i)
$$

The interaction potential is built from the same SVM:

$$
I(x_i, x_j, \mathbf{y}) = v \, x_i x_j \, \big( 1 - \lVert\, p_{\mathrm{svm}}(x_i{=}1 \mid \mathbf{y}_i) - p_{\mathrm{svm}}(x_j{=}1 \mid \mathbf{y}_j) \,\rVert \big)
$$

Two neighbours are pushed towards the same label in proportion to how similar the SVM finds them. Where the SVM responses differ, the smoothing weakens, so a real boundary between a house and a tree survives. Support vector machines appear in both potentials, which gives the model its name.

## Learning and inference

Only the scalar $v$ remains to be learned once the SVM is trained. It maximises the penalised log pseudo-likelihood over $M$ training images:

$$
\hat{v} = \arg\max_{v} \sum_{m=1}^{M} \sum_{i \in V} \Big\{ \log p_{\mathrm{svm}}(x_i \mid \mathbf{y}_i) + \sum_{j \in N_i} I(x_i, x_j, \mathbf{y}) - \log z_i \Big\} - \frac{1}{2\tau^{2}} v^{2}
$$

where $z_i$ sums the exponentiated potentials of site $i$ over $x_i \in \{-1, 1\}$. For a given $\tau$ the objective is convex in $v$ and is maximised by gradient ascent. The labels of a new image are the exact maximum a posteriori estimate, computed with a max-flow/min-cut algorithm.

## Features made for buildings

Earlier work on man-made structure detection all used Kumar and Hebert's features. I replaced most of them:

- **Smoothed histograms of gradient orientations** from Gabor wavelets in 32 orientations, at five window sizes from 16 × 16 to 64 × 64 pixels. Counts are not weighted by gradient magnitude, because strong edges also occur in nature.
- **Line patterns.** The number of parallel horizontal and vertical line segments in a window, the number of dominant orientations, and the average angle between them.
- **Corner point patterns.** The number of corner points on near right-angle junctions.

Colour is left out on purpose, so the detector also works on grey-scale images.

## Checking object detections before they are heard

An object detector that reports a person where there is a car is an annoyance for a sighted user. A blind user cannot see the mistake. The second algorithm takes the output of an object categoriser and a part-based detector and decides for each detection whether to pass it on. The detection score alone is not enough, so I describe each detection by 16 features that relate it to the other detections in the image: its size, how many detections of its class there are and how clustered they are, whether several overlapping detections were fused into it, and how its scores compare within its class and across classes. The features are projected with principal component analysis and classified by an SVM. The strategy is conservative. It would rather drop a correct detection than announce a wrong one.

## Where it was published

Both algorithms appeared at MIRAGE 2013 and are chapters of my [doctoral thesis](/projects/sonification/). They do not depend on the sonification system and can be used in any labelling task with spatial dependencies.
