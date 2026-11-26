---
title: "Supervising the supervisor — monitoring a deployed classifier"
subtitle: "An unsupervised monitor that reads a classifier's own feature embeddings to notice when new defect types are slipping through as 'good'"
start: 2021
end: 2022
era: fabforce
topics: [manufacturing-ml]
status: published
order: 62
hero:
  src: /images/projects/model-monitoring-fig1.png
  alt: "Left: the five steps of the framework, from training a defect classifier to testing each 'non-defect' prediction for being out of distribution. Right: the life cycle with the supervised classifier on top and the unsupervised surveillance framework below, which detects outliers in feature space and signals the need for new training data."
  caption: "The framework (left) closes the life cycle of the inspection model (right): it tracks the classifier's latent representations in production and reports when training data and model need an update (Banf & Steinhagen, EECSS 2022, Fig. 1)."
  fit: contain
thumb: /images/projects/model-monitoring-fig3.png
summary: "A visual inspection model trained on known surface defects keeps answering when a new defect type appears, and often answers 'no defect'. We put an unsupervised monitor on top of the classifier: an isolation forest trained on the classifier's penultimate-layer embeddings of its 'non-defect' training images. On two steel-surface benchmarks it flags 95% and 82% of these hidden false negatives on average, without any new labels."
stats:
  - { value: "95%", label: "of hidden false negatives flagged on NEU (mean of 5 experiments)" }
  - { value: "82%", label: "flagged on Xsteel (mean of 5 experiments)" }
  - { value: "31–82%", label: "of unseen defect types passed as 'non-defect' by the classifier alone" }
  - { value: "3.5 MAD", label: "drift threshold on the outlier score" }
findings:
  - title: "The failure is silent and frequent"
    text: "Binary classifiers with at least 98% training and validation accuracy labelled 36–82% (NEU) and 31–65% (Xsteel) of images from defect classes they had never seen as 'non-defect'."
  - title: "The classifier already holds the signal"
    text: "Outlier scores of unseen defect types, computed in the penultimate-layer embedding space, are distributed differently from those of the 'non-defect' training and test images (two-sample Kolmogorov–Smirnov test, Tables 1 and 2 of the paper)."
  - title: "A robust threshold is enough"
    text: "Flagging 'non-defect' predictions whose outlier score lies more than 3.5 median absolute deviations from the training median catches 77–100% of type II errors on NEU and 49–99% on Xsteel."
  - title: "The embedding must not be too small"
    text: "With 8 neurons in the penultimate layer the classifier still performs well but drift detection is poor; with 1024 neurons valid and invalid 'non-defect' predictions separate clearly."
  - title: "Light enough for the edge"
    text: "The monitor reuses the dimensionality reduction the classifier has already learned, so a non-parametric isolation forest with 100 trees does the job. No autoencoder has to be trained."
role: "First author. Developed the framework and ran the experiments."
collaborators: ["Gregor Steinhagen (fabforce)"]
links:
  - { label: "Preprint · arXiv 2201.06599", url: "https://arxiv.org/abs/2201.06599" }
  - { label: "Paper · EECSS 2022 (8th World Congress on Electrical Engineering and Computer Systems and Science), MVML 104", url: "" }
  - label: "Code · superVision on GitHub"
    url: https://github.com/mbanf/superVision
figures:
  - src: /images/projects/model-monitoring-fig2.png
    alt: "a) a convolutional network with backbone and classification head, the penultimate layer marked for feature extraction; b) a point isolated by few random splits in 2D and the corresponding short tree path; c) outlier scores per instance, with scores above a band marked as potential data drift."
    caption: "a) The embedding is taken from the penultimate layer of the classification head. b) An isolation forest isolates an anomalous point with few splits. c) Outlier scores flag 'non-defect' predictions as potentially invalid (Fig. 2)."
  - src: /images/projects/model-monitoring-fig3.png
    alt: "Six example images of steel surface defects (rolled-in scale, patches, crazing, pitted surface, inclusion, scratches) and two histograms of outlier scores for training, test and out-of-distribution images with a dashed threshold line."
    caption: "NEU dataset, classifier trained on inclusion ('non-defect') vs scratches ('defect'). Outlier scores with an 8-neuron (a) and a 1024-neuron (b) penultimate layer; the dashed line is the 3.5 MAD threshold. Only the larger embedding separates the out-of-distribution images (Fig. 3)."
  - src: /images/projects/model-monitoring-fig4.png
    alt: "Seven example images of defects in the Xsteel dataset and five histograms of outlier scores for training, test and out-of-distribution images, each with a dashed threshold line."
    caption: "Xsteel dataset: the seven defect types and the outlier-score distributions of the five experiments, each with its 3.5 MAD threshold (Fig. 4)."
---

## The problem

A supervised classifier assumes that production data looks like its training data. In surface inspection this breaks when a new kind of defect appears: the model was never asked about it, and it tends to answer "non-defect". Nobody is told. Labels that would reveal the drop in accuracy do not exist at that point.

## The monitor

The classifier is a feed-forward network. For every training image we take the activations of its penultimate layer as a feature embedding, and train an isolation forest on the embeddings of the "non-defect" class. In production, every image the classifier calls "non-defect" is scored by the forest:

$$
S(x, m) = 2^{-\frac{E(h(x))}{c(m)}}, \qquad c(m) = 2H(m-1) - \frac{2(m-1)}{m}, \qquad H(i) = \ln(i) + \gamma
$$

$E(h(x))$ is the mean path length needed to isolate $x$ across the trees, $m$ the number of training instances, and $\gamma$ Euler's constant. Scores near 1 mark outliers, scores near 0.5 normal instances.

The alarm threshold comes from the training scores $X_1, \dots, X_n$ themselves, with no assumption about their distribution:

$$
\mathrm{MAD} = \operatorname{median}_i \left| X_i - \tilde{X} \right|, \qquad \text{flag } x \text{ if } S(x) > \tilde{X} + 3.5\,\mathrm{MAD}
$$

where $\tilde{X}$ is the median. Flagged samples go to manual inspection. If they turn out to be a new defect type, they are added to the training data and the classifier is retrained, either with an extended "defect" class or as a multi-class model.

## Experiments

The classifier is a MobileNet pre-trained on ImageNet, with a frozen backbone and a new head whose penultimate layer has 1024 neurons. For each dataset we formed five class pairs, trained a binary classifier on each, and presented the test images of the remaining classes as out-of-distribution data.

**NEU** (six defect types of hot-rolled steel strip, 1800 images)

| Non-defect : defect | Unseen defects passed as "non-defect" | Threshold | Of these, flagged |
| --- | --- | --- | --- |
| Inclusion : scratches | 58% | 0.46 | 99% |
| Patches : crazing | 62% | 0.48 | 77% |
| Inclusion : crazing | 36% | 0.44 | 99% |
| Inclusion : patches | 62% | 0.46 | 100% |
| Rolled-in scale : crazing | 82% | 0.47 | 100% |

**Xsteel** (seven defect types, 1360 images)

| Non-defect : defect | Unseen defects passed as "non-defect" | Threshold | Of these, flagged |
| --- | --- | --- | --- |
| Finishing roll printing : iron sheet ash | 48% | 0.47 | 89% |
| Finishing roll printing : inclusion | 31% | 0.45 | 76% |
| Red iron sheet : scratches | 65% | 0.47 | 49% |
| Oxide scale of temperature system : of plate system | 41% | 0.44 | 99% |
| Iron sheet ash : oxide scale of plate system | 58% | 0.48 | 97% |

The experiments cover the binary case; the same rationale extends to multi-class setups. This is the monitoring counterpart to the analyses in the [Integrated System Solution](/projects/fabforce-iss/).
