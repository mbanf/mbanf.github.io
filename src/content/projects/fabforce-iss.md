---
title: "Integrated System Solution — on-premises analytics for the shop floor"
subtitle: "A modular stack that connects a machine, stores its data, analyses it and shows the result, built for small and medium manufacturers"
start: 2019
end: 2022
era: fabforce
topics: [manufacturing-ml]
status: published
order: 60
hero:
  src: /images/projects/fabforce-iss-hero.jpg
  alt: "A laptop showing the fabforce web dashboard: run evaluations of a press per machine and per sensor group, with the five module icons of the Integrated System Solution around it."
  caption: "The fabforce Integrated System Solution: run evaluations of a press, from the whole machine down to sensor groups, in the browser."
  fit: cover
summary: "Small and medium manufacturers have mixed machine parks, little in-house data engineering and good reasons to keep process data on site. At fabforce we built the Integrated System Solution for them: five modules, from machine connection to visualisation, running as containerised microservices on a local server. The analyses were chosen to work without a cloud and without labelled data."
stats:
  - { value: "5", label: "modules, combined as needed" }
  - { value: "4", label: "drill-down levels: machine, sensor group, sensor, raw signal" }
  - { value: "On-prem", label: "Docker microservices; data stays in the plant" }
findings:
  - title: "Microservices instead of a monolith"
    text: "Data collector, router, integration, analysis, visualisation, configuration, meta-information and persistence each run as a container behind uniform interfaces. A new machine interface or analysis is added without touching the rest."
  - title: "Percentiles of a batch show instability before a part fails"
    text: "Plotting the percentile bands of each sensor signal over a production batch separates phases of the cycle with wide scatter from stable ones. New runs can be compared with the bands after a few cycles, in real time and without labels or a large server."
  - title: "One score per run makes a drill-down possible"
    text: "Each production run is scored by its deviation from the mean run of the batch. Scores aggregate from sensors to sensor groups to the machine, so an engineer goes from a conspicuous batch to the deviating force curve in a few clicks."
  - title: "Some analysis belongs at the machine"
    text: "For step bending of large pipes a laser profile is matched against a digital template at the press. For milling, 10 kHz vibration data is reduced to statistical features at the edge before anything is sent to the server."
role: "Co-developed the Integrated System Solution approach and fabforce's machine-learning offering. My work covered machine connection via OPC UA, retrofitted press machines and the data analysis. Co-author of the VDI paper."
collaborators: ["Gregor Steinhagen (fabforce)"]
links:
  - { label: "Paper · Flexible On-Premises Datenanalyse für KMU, VDI-Berichte 2392 (Automation 2021), pp. 637–648", url: "" }
  - { label: "fabforce", url: "https://www.fabforce.com" }
figures:
  - src: /images/projects/fabforce-iss-modules.jpg
    alt: "Diagram of the modular system: your machine, module 1 connection (data collector), module 2 data handling (raw-data database), module 3 analysis by algorithm, module 2 again for analysed data, module 4 reporting and visualisation, module 5 process and machine optimisation; each stage can be swapped for an external system."
    caption: "The building blocks. Each stage can also be an existing external system, so a customer who already records data starts at module 3."
  - src: /images/projects/fabforce-iss-architecture.png
    alt: "Architecture diagram: a machine feeds a data collector; a router connects data collector, analysis service, integration service, visualisation and the browser front end; configuration, meta-information and persistence services each have their own database."
    caption: "The multi-container microservice architecture (Steinhagen & Banf, VDI Automation 2021, Fig. 2)."
  - src: /images/projects/fabforce-iss-percentiles.png
    alt: "Percentile curves of a valve set-point over one production batch; early in the cycle the bands are far apart (large scatter), later they coincide (small scatter)."
    caption: "Percentiles of a valve set-point across a production batch: regions with large and with small signal scatter (Fig. 3)."
  - src: /images/projects/fabforce-iss-distribution.png
    alt: "Density plot of a valve signal over time; the signal runs as one band and splits into two distinct stable paths towards the end of the cycle."
    caption: "A non-parametric distribution of a valve signal. Percentiles assume one dominant course; here the process splits into two stable patterns at the end (Fig. 4)."
  - src: /images/projects/fabforce-iss-drilldown.png
    alt: "Three panels: a) run evaluations per sensor group over time, with the first four workpieces deviating; b) the same for the individual force sensors on the press columns; c) raw force curves of two sensors against their percentile bands."
    caption: "Drill-down for a hydraulic press: a) the first four workpieces deviate in the groups ram, force and system pressure; b) the force group resolved into single sensors; c) raw force curves (red) against the batch percentiles (Fig. 5)."
  - src: /images/projects/fabforce-iss-dashboard.png
    alt: "Screenshot of the web front end with stacked panels: machine overview, overall run evaluation, sensor-group evaluation, and sensor signals with mean and quantiles."
    caption: "The same hierarchy in the front end: process evaluation for the machine, for sensor groups and for sensors, then sensor data with mean and quantiles."
  - src: /images/projects/fabforce-iss-press.jpg
    alt: "A large hydroforming press with four white columns and a yellow frame in a production hall."
    caption: "Reference installation: data recording and analysis on a hydroforming press at Graebener Maschinentechnik."
  - src: /images/projects/fabforce-iss-step-bending.png
    alt: "Measured outer contour of a pipe section in the bending tool, overlaid with a red digital template for the left, middle and right step; three insets show the maximum deviation in the overlap zones, 0.34 mm, 0.06 mm and 0.18 mm."
    caption: "Edge visualisation for step bending of pipes: the laser-measured contour is matched to a digital template per section, with the maximum deviation shown (Fig. 6)."
  - src: /images/projects/fabforce-iss-trend.png
    alt: "Scatter of run evaluation values over about 300 runs; flat around zero for 200 runs, then a steady decline fitted with a line."
    caption: "Trend recognition on run evaluations: the onset and slope of a decline are fitted and extrapolated to raise an alarm."
---

## The setting

A typical customer has machines from several decades, sensors that are only used for control, and nobody whose job is databases. Cloud offers are cheap but put process data on someone else's servers, and a monolithic product from one vendor is hard to leave. The Integrated System Solution answers both: the hardware stays on the premises, and the software is a set of microservices in Docker containers that can be combined, extended or replaced one at a time.

## Five modules

1. **Connection.** A data collector attaches to the machine and its IT interfaces; single sensors are retrofitted where needed.
2. **Data handling.** Time-series data, images and metadata go into databases chosen for their structure. Retention is configurable, and raw data can be down-sampled in the database before it is transferred.
3. **Analysis.** Statistics and machine learning for quality inspection, condition monitoring and predictive maintenance. Generic analyses are configured; customer-specific ones stay the customer's know-how.
4. **Reporting and visualisation.** A web front end, from the machine as a whole down to a single sensor.
5. **Process and machine optimisation.** Turning the findings into control recommendations, information for downstream steps or hardware changes.

A digital logbook lets operators document product and machine status at the machine. Its consistent labels are the basis for supervised models later on.

## Analyses that run on a small server

Unsupervised methods need no training phase, so they pay off from the first batch. Percentile bands show the scatter of a process. Non-parametric distributions show when a process has more than one stable course. A scalar run evaluation, the deviation of a run from the batch's mean run, gives a compact view per sensor, per sensor group and per machine, in the manner of OLAP in business intelligence. On top of the run evaluations, trend recognition fits the onset and slope of a decline, for example of a failing internal seal, and raises an alarm.

In hydroforming, the position of the pressure intensifier turned out to be a good single indicator of quality and of disturbances in the process.

## At the edge

Two cases are better handled next to the machine. In step bending of large pipes, a laser sensor measures the outer contour in the tool; the inner radius is computed and shown to the operator as a match against a digital template, replacing the hand-held template. The local curvature is computed as well, which helps to estimate spring-back and to choose the step width. fabforce offers this as the RadiiPro measuring system, developed together with Graebener Maschinentechnik.

In milling, acceleration sensors deliver data at around 10 kHz. Root mean square and crest factor of the raw signal are computed locally, and a decision tree trained on the server is played back to the machine to classify events live. That line of work continued in the [tool-wear study](/projects/tool-wear/); monitoring the deployed classifiers themselves is the subject of [Supervising the supervisor](/projects/model-monitoring/).
