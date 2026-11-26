---
title: "PictureSensation"
subtitle: "The image sonification system as an Android app that a blind person can learn and use without sighted help"
start: 2014
end: 2016
era: siegen
topics: [vision-assistive]
status: published
order: 74
hero:
  src: /images/projects/picturesensation-hero.png
  alt: "A finger exploring a landscape photo on a smartphone, a finger on a colour training screen, and the earlier desktop prototype with a participant at a touch screen."
  caption: "PictureSensation in exploration mode (a) and colour training mode (b), next to the desktop research prototype it grew out of (c) (Banf et al., JRATE 2016, Fig. 2)."
  fit: contain
summary: "My doctoral prototype needed a desktop PC and a sighted person to operate it. PictureSensation puts the same exploration principle on a phone: the user takes a picture, moves a finger over it and hears colours, structures and objects at that position. Two-finger swipes, spoken guidance and a built-in tutorial replace every on-screen button."
stats:
  - { value: "10 min", label: "of self-guided tutorial and training before the test" }
  - { value: "5 of 5", label: "scenes plausibly interpreted by a congenitally blind participant" }
  - { value: "3 of 5", label: "interpretations per image plausible among five blindfolded sighted novices" }
  - { value: "≈ 20 s", label: "image pre-processing on a Samsung Galaxy S6" }
findings:
  - title: "No buttons, no menus"
    text: "The app has four modes: camera, gallery, exploration and training. Two-finger swipes anywhere on the screen switch between them in a fixed order, and speech output reports the current state and the gestures available."
  - title: "Learned without a sighted helper"
    text: "A congenitally blind 55-year-old who had last used the desktop prototype 1.5 years earlier got 10 minutes with the tutorial and training modes. He then gave a plausible interpretation of all five test scenes after 3 to 4 minutes of exploration each."
  - title: "A phone screen is large enough"
    text: "Five blindfolded sighted participants trained for about 15 minutes. Three of the five interpretations given for each image were plausible, and all but one participant reported no difficulty caused by the small screen."
  - title: "Colour sonification needs personal tuning"
    text: "Yellow and blue were easy to tell apart. One participant confused magenta and cyan, and another noted that green takes a moment until its pattern of beats is established. A way to adjust the volume per colour is the next step."
role: "Lead and corresponding author. The app carries the exploration paradigm, the audible colour space and the image analysis of my doctoral work to Android, and was built with Ruben Mikalay and Baris Watzke in Volker Blanz's group."
collaborators: ["Ruben Mikalay (University of Siegen)", "Baris Watzke (University of Siegen)", "Volker Blanz (University of Siegen)"]
links:
  - { label: "Paper · Journal of Rehabilitation and Assistive Technologies Engineering 2016", url: "https://doi.org/10.1177/2055668316674582" }
  - label: "Code · PictureSensation on GitHub"
    url: https://github.com/mbanf/PictureSensation
figures:
  - src: /images/projects/picturesensation-interface.png
    alt: "Diagram of the four modes Camera, Gallery, Exploration and Training, connected by arrows with coloured dots that stand for two-finger swipe directions."
    caption: "The barrier-free interface. Two-finger swipes move between camera, gallery, exploration and training (Fig. 1)."
  - src: /images/projects/picturesensation-colour-space.png
    alt: "Two colour wheels: one with instruments at the opponent colours, one with sound characteristics such as tremolo, beats and thirds, even harmonics and bass, and a wind instrument."
    caption: "The audible colour space with MIDI instruments (a) and the version used in the app, built from complementary sound characteristics (b) (Fig. 3)."
  - src: /images/projects/picturesensation-structures.png
    alt: "A photo of a church in a meadow with white squares over the building, and the same scene as edges coloured by orientation."
    caption: "Predicted man-made structures as white squares (a) and the sonified edge orientations in colour (b) (Fig. 4)."
  - src: /images/projects/picturesensation-test-set.png
    alt: "Five photographs: a red building in a street, autumn trees around a white house, a long building by the water, a lighthouse on a coast, a house on a hill."
    caption: "The five scenes used in both user studies (Fig. 6)."
---

## From research prototype to phone

The [desktop system](/projects/sonification/) proved that congenitally blind people can interpret photographs by touch and sound. It also had to be started and controlled by someone who could see the screen. PictureSensation removes that dependency and runs on a device that people already carry.

## How it is used

Pressing the screen for about a second in camera mode takes a picture. The app announces when feature extraction is finished, tells the user whether to rotate the phone, and switches to exploration. From then on the finger position determines the sound. Colours follow the audible colour space: a sine wave whose pitch follows lightness for grey, a tremolo for red, slow beats for green, a warm bass for yellow and a wind-like flute sound for blue. Man-made structures and recognised objects are added on top, using the detectors from my doctoral work, including the [Dual Support Vector Field](/projects/dual-support-vector-fields/). The image analysis runs in C/C++ with OpenCV on several cores.

A training mode lets the user learn and recall how colours sound. A live mode sonifies the camera stream directly, which turns the phone into a colour recognition aid, for example when choosing clothes. A gallery stores pictures for later; in this version it still needs a sighted helper. Double-tapping the screen repeats the current status and the available gestures, and the language follows the system settings.

## What the studies showed

The congenitally blind participant described the first test image like this after a few minutes:

> A lot of blue around the top of the image with a very large building in the middle that has a spire on top as well as a lot of windows. The big building is surrounded by other smaller buildings close by.

He paid more attention to small details than the blindfolded sighted participants and was the only one with plausible interpretations for all five images. Knowing which way is up helped everyone tell sky from water, which is why assisting blind users in taking well-oriented photos is listed as future work.
