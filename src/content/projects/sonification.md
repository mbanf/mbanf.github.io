---
title: "Making the visual world audible"
subtitle: "My doctoral thesis: a modular computer-vision sonification model that lets blind people explore images by touch and sound"
start: 2010
end: 2013
era: siegen
topics: [vision-assistive]
status: published
order: 70
hero:
  src: /images/projects/sonification-hero.png
  alt: "A participant wearing headphones explores an image on a touch screen with one finger; a second photo shows the hand on the screen from above."
  caption: "The adult participant exploring a scene on the touch screen. The sound describes the image at the fingertip (thesis, Fig. 13.5)."
  fit: contain
summary: "The user moves a finger over an image on a touch screen and hears what is under it. Colour, edges and roughness are turned into sound directly; machine learning adds man-made structures and recognised objects. Congenitally blind participants used it to name objects and to describe whole scenes they had never been told about."
stats:
  - { value: "4", label: "congenitally blind participants, one adult and three teenagers" }
  - { value: "91.6–100%", label: "objects named from colour alone, chance 25%" }
  - { value: "8 of 10", label: "scenes whose important content was found and interpreted" }
  - { value: "7 of 10", label: "building types identified from sound" }
findings:
  - title: "Exploration instead of description"
    text: "The system does not describe the picture. Every result stays tied to the pixel it came from, so the user learns what is where and builds the interpretation herself. The model has four exchangeable stages: sensorics, exploration, computation and sonification."
  - title: "Colour can be taught to people who have never seen it"
    text: "The audible colour space assigns a sound to each of the four opponent colours and mixes them for everything in between. After 4 to 5 hours of training, all four participants named one of four equally shaped fruits from colour alone in 91.6 to 100% of 60 trials, with median times of 1.3 to 2.2 seconds."
  - title: "Shape adds to colour"
    text: "With edge orientation sonified as well, participants named one of seven objects shown in eight orientations in 88.8 to 93.3% of 45 trials. Chance level was 14%."
  - title: "The skill lasts"
    text: "Nine months later, with no practice in between and about 15 minutes of introduction to a new colour sonification, three participants scored 97.5% (39 of 40) on the colour test."
  - title: "From objects to scenes"
    text: "With man-made structures and natural regions sonified, the adult participant found and interpreted the important content in 8 of 10 photographs within 2 minutes each, and identified the building type in 7 of 10 images."
role: "Doctoral research at the Media Systems Group, University of Siegen, advised by Volker Blanz. I designed the model, wrote the software and ran the user studies."
collaborators: ["Volker Blanz (University of Siegen)", "Rheinischer Blindenfürsorgeverein, Düren (study participants)"]
links:
  - { label: "Paper · Augmented Human 2013", url: "https://doi.org/10.1145/2459236.2459264" }
figures:
  - src: /images/projects/sonification-model.png
    alt: "Flow diagram from a scene through sensorics, exploration, computation and sonification to sound."
    caption: "The Modular Computer Vision Sonification Model. Each pixel is analysed in advance, and the finger position selects which results are turned into sound (thesis, Fig. 4.1)."
  - src: /images/projects/sonification-interfaces.png
    alt: "A pen tablet and a touch screen, each showing a photo of fruit and vegetables being explored."
    caption: "Two exploration interfaces: a pen tablet with absolute coordinates and a touch screen (thesis, Fig. 5.2)."
  - src: /images/projects/sonification-colour-instruments.png
    alt: "A colour wheel with a different instrument placed at each opponent colour and a pan flute at the grey centre, next to a musical scale mapped to lightness."
    caption: "First audible colour space. Complementary instruments sit at the opponent colours of the HSL model, and lightness sets the pitch (thesis, Fig. 8.2)."
  - src: /images/projects/sonification-orientation-instruments.png
    alt: "A half circle of edge orientations from 0 to 180 degrees in steps of 22.5 degrees, with a different instrument on each direction and volume growing outwards."
    caption: "Instruments for the orientation maps. Each edge orientation has its own instrument (thesis, Fig. 8.6)."
  - src: /images/projects/sonification-audible-colour-space.png
    alt: "Six hues at their HSL angles on the left; on the right the same hues rearranged so that red, yellow, green and blue are 90 degrees apart."
    caption: "The volume interpolation stretches and compresses HSL so that the four opponent colours are equally far apart, as in CIELab (thesis, Fig. 8.5)."
  - src: /images/projects/sonification-colour-sound.png
    alt: "Five tiles for grey, green, yellow, red and blue with their sound characteristics, and a colour wheel carrying the same sounds."
    caption: "Second audible colour space, built from sound characteristics instead of instruments: a sine wave for grey, tremolo for red, beats and thirds for green, bass and even harmonics for yellow, a wind sound for blue (thesis, Fig. 12.6)."
  - src: /images/projects/sonification-features.png
    alt: "A photo of a pavilion by a pond with arrows from image regions to a hi-hat, bongo drums and a brown-noise curve."
    caption: "Feature sonification in action. Bongo drums mark man-made structure, reverb grows with the number of parallel lines, the hi-hat speeds up towards vertical edges, and brown noise conveys roughness in natural regions (thesis, Fig. 12.13)."
  - src: /images/projects/sonification-test-objects.png
    alt: "Seven fruits and vegetables on a dark background, and a carrot shown in eight orientations from 0 to 157.5 degrees."
    caption: "Test objects for the recognition experiments and the eight orientations used in experiment III (thesis, Fig. 9.3)."
  - src: /images/projects/sonification-study-histograms.png
    alt: "Two histograms of recognition times for the adult and the three teenagers."
    caption: "Recognition times per participant: colour only (left) and colour plus orientation (right) (thesis, Fig. 9.4)."
  - src: /images/projects/sonification-scene-understanding.png
    alt: "Three landscape photos with buildings, and below each the regions a participant named: coloured trees, meadow, building, sky, river, lawn."
    caption: "Scenes as participants described them. The regions in the bottom row are labelled from their spoken descriptions (thesis, Fig. 11.3)."
  - src: /images/projects/sonification-tablet.png
    alt: "A tablet PC showing a camera image with detected structures marked and a colour bar on the left; a finger touches the screen."
    caption: "The stand-alone version on a tablet PC, with a captured and processed camera image (thesis, Fig. 14.2)."
---

## The idea

A blind person can read a relief with a fingertip and learn where the mountain is and where the sky begins. I wanted the same for photographs. The image sits on a touch screen, the finger moves across it, and the sound that plays describes the pixel under the finger. The software never says what the picture shows. It reports local properties, and the user puts them together. The thesis calls this auditory image understanding, and treats the user's brain as part of the system.

## One pipeline, exchangeable modules

Before exploration starts, computer vision algorithms compute everything that could be sonified for every pixel and store it as an augmented visual pixel $\mathbf{v}(x,y)$. During exploration the finger position and the user's choice of features select a sonification descriptor $\mathbf{s}(x,y)$, which goes into a queue and is synthesised as an audible pixel $\mathbf{a}(x,y)$:

$$
I(x,y) \;\rightarrow\; \mathbf{v}(x,y) \;\rightarrow\; \mathbf{s}(x,y) \;\rightarrow\; \text{queue} \;\rightarrow\; \mathbf{a}(x,y)
$$

The queue makes sure that no pixel is skipped when the finger moves fast. Sensorics, exploration, computation and sonification are separate modules, so a new feature or a new sound scheme can be added without touching the rest.

## Sound for colour, edges and texture

The first version (ICAD 2012) used MIDI instruments. The four opponent colours each get an instrument, and intermediate hues are mixtures whose volumes are interpolated with thin plate splines. Lightness sets the pitch. Edges are grouped into orientation maps, each with its own instrument, and a local entropy measure gives roughness.

The second version (Augmented Human 2013) replaces the instruments with sound characteristics that mirror how colours are perceived: red is a vibrant tremolo, green a calm pattern of beats, yellow a warm bass with even harmonics, blue a cold wind sound, grey a plain sine wave. All of it is produced by additive synthesis inside the program, so no external synthesizer is needed. Participants found it more comfortable and easier to tell apart.

## Machine learning where it helps

Low-level features reach a limit with complex scenes. The final system labels image regions as man-made or natural with a graphical model I developed for this purpose, the [Dual Support Vector Field](/projects/dual-support-vector-fields/), and filters object detections before they are announced. Users then take a detected building or a stretch of sky as a reference point and work out the rest from position, colour and texture.

## What the participants said

I worked with a congenitally blind academic and three congenitally blind teenagers from a residential school in Düren. The adult participant put it this way:

> What amazes me is that I start to develop some sort of a spatial imagination of the scene within my mind which really corresponds with what is shown in the image.

The work later became a phone app, [PictureSensation](/projects/picturesensation/).
