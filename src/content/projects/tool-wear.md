---
title: "Tool wear from a retrofitted vibration sensor"
subtitle: "Condition monitoring for a special-purpose milling machine with a low-cost acceleration sensor and classifiers small enough to run at the machine"
start: 2021
end: 2022
era: fabforce
topics: [manufacturing-ml]
status: preprint
order: 64
hero:
  src: /images/projects/tool-wear-hero.png
  alt: "Three photos: a round-seam milling machine in front of a large steel tube on a turning device; the milling tool with circular and lateral blades; the acceleration sensor mounted on the machine housing with its X, Y and Z axes drawn in."
  caption: "The round-seam milling machine with milling tool (1), workpiece (2) and turning device (3); the tool with circular (1) and lateral (2) blades; the position and axes of the acceleration sensor (Kheir-Eddine, Banf & Steinhagen, arXiv 2022, Figs. 1–3)."
  fit: contain
thumb: /images/projects/tool-wear-thumb.png
summary: "A round-seam milling machine prepares weld seams on large tubular structures. Machines like it run for decades and were never built to report their own condition. We mounted one acceleration sensor on the machine and showed that blade wear and breakage, an unstable machine mounting and a loose toothed belt can be told apart from the vibration signal, with classical classifiers trained on little data."
findings:
  - title: "One retrofitted sensor covers three kinds of fault"
    text: "Wear and breakage of the blades, improper mounting of the machine and insufficient tension of the toothed belt each leave a distinct trace in the acceleration signal."
  - title: "Time-frequency views show where to look"
    text: "Short-time Fourier and continuous wavelet transforms of the signal separate the conditions visibly and identify the frequency ranges that matter, before any model is trained."
  - title: "Small models are sufficient"
    text: "Support vector machines and random forests on statistical features or wavelet-packet features classify the conditions from limited training data. Models of this size run on an edge device at the machine."
  - title: "Reduce the data where it is produced"
    text: "The sensor delivers around 10 kHz. Root mean square and crest factor computed locally keep the detection reliable while only a fraction of the data goes to the server."
role: "Co-author, with Mahmoud Kheir-Eddine as first author."
collaborators: ["Mahmoud Kheir-Eddine (fabforce, TU Dortmund University)", "Gregor Steinhagen (fabforce)"]
links:
  - { label: "Preprint · arXiv 2202.03068", url: "https://arxiv.org/abs/2202.03068" }
figures:
  - src: /images/projects/tool-wear-stft.png
    alt: "Three spectrograms from 0 to 3000 Hz over one second, labelled non-defect, 2-blades-defect and 6-blades-defect; the energy bands shift and strengthen around 1000 Hz as more blades are defective."
    caption: "Short-time Fourier transforms of one-second segments from the sensor's y-axis: intact tool, two defective blades, six defective blades."
  - src: /images/projects/tool-wear-wavelets.png
    alt: "Left: two wavelet scalograms, a nearly empty one for a stable machine and one with regular bursts at low scales for an unstable machine. Right: three scalograms for a fixed, a partly loosened and a fully loosened belt, the strong band of the fixed belt fading as the belt loosens."
    caption: "Left: Morlet wavelet transforms of the y-axis signal for a stable (top) and an unstable (bottom) machine mounting. Right: Shannon wavelet transforms of the z-axis signal for a fixed, a partly loosened and an extremely loosened belt."
  - src: /images/projects/tool-wear-mqtt.png
    alt: "Chain of pictures and arrows: sensors installed on a milling head, a small wireless sensor device, an MQTT broker, a laptop for data mining and machine learning, and the resulting machine state."
    caption: "The plug-and-play setup used for prototyping: wireless sensor, MQTT broker, analysis, machine state."
---

## Why retrofit

Special-purpose machinery is built in small numbers and kept in service for a very long time. Replacing it to gain condition monitoring is not an option; adding a sensor is. The question was how little is needed: one acceleration sensor on the housing, mounted so that the rotation axes of the machine's rotating elements lie along its z-axis.

## Experiments

We recorded the machine under controlled conditions: an intact tool and tools with two and with six defective blades; a stable and an unstable mounting; a fixed, a partly loosened and a fully loosened belt. Time-frequency representations of the recordings make the differences visible and show which frequency ranges carry them.

For classification we compared support vector machines and random forests, each on two kinds of input: statistical features of the signal and wavelet-packet features. Both work with the small amount of labelled data such an experiment yields.

## Towards deployment

The work continued in two directions at fabforce. Under the working title deepVipes we evaluated deep network architectures for anomaly and defect detection on labelled and unlabelled acceleration data. And we compared a fixed laboratory-grade triaxial accelerometer (0.3 Hz to 10 kHz) with a mobile low-cost sensor kit at roughly an eighth of the price, whose usable band ended at 500 to 1000 Hz in our experiments. For prototyping, a wireless sensor sends its signal to an MQTT broker, which makes a multi-sensor setup quick to install and move.

In the [Integrated System Solution](/projects/fabforce-iss/), this is the edge-computing case: features are computed at the machine, a model trained on the server is played back to the edge, and events are classified live. Keeping an eye on such deployed models is the topic of [Supervising the supervisor](/projects/model-monitoring/).
