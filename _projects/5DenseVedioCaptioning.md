---
header:
  og_image: og/p5.png
title: "Dense Video Captioning with Semantic Alignment"
collection: projects
permalink: /projects/p5
description: "Proposed semantic alignment for dense video captioning, a video feature tuner trained with a contrastive loss against CLIP caption embeddings so that video features carry caption semantics."
excerpt: 'CMU 11-785 Course Project, Jan 2023 – May 2023'
kind: CMU 11-785 Course Project
dates: Jan 2023 – May 2023
teaser: /images/project_images/teasers/p5.mp4
poster: /images/project_images/teasers/p5.jpg
links:
  - label: Paper
    url: https://github.com/ologandavid/DenseVideoCaptioning/blob/main/Documents/FinalReport.pdf
  - label: Slides
    url: https://drive.google.com/file/d/1g1ZROmPymD6KIVm93VkstF0N0rlmR2c0/view?usp=sharing
  - label: Code
    url: https://github.com/ologandavid/DenseVideoCaptioning
team: "Srikumar Brundavanam, Mukul Ganwal, David Ologan, Shang Shi, Carnegie Mellon University (11-785 Introduction to Deep Learning)"
tech_stack: Python, PyTorch, CLIP, PDVC, YouCook2, AWS, GCP
summary:
  - Proposed **semantic alignment** for dense video captioning, a video feature tuner trained with a contrastive loss against CLIP caption embeddings so that video features carry caption semantics.
  - Plugged the frozen tuner into PDVC (End-to-End Dense Video Captioning with Parallel Decoding, ICCV 2021) and retrained it on YouCook2.
  - Compared four tuner architectures. The Conv1 tuner beat the baseline on all four metrics (CIDEr 22.32 vs. 20.68, BLEU4 0.90 vs. 0.76), and the Linear tuner gave the best METEOR (4.74 vs. 4.39).
---

## Overview

Dense video captioning finds every event in a video and describes each one in a sentence. It is useful for accessibility, autonomous driving, video surveillance and automatic data labeling. Strong models like PDVC see only video features during training and inference, so nothing ties those features to the language they are supposed to produce. We proposed **semantic alignment**: inject caption information from a pretrained language model into the video features, so that a video and its caption end up close together in embedding space, an idea similar to CLIP.

## Baseline: PDVC

PDVC treats dense captioning as a set prediction problem. Earlier methods use a two-stage "localize, then describe" pipeline, where caption quality depends on the event proposals. PDVC instead encodes multi-scale frame features with a deformable transformer and decodes a set of event queries that feed three heads in parallel: a **localization head** that predicts each event's boundaries and confidence, a **captioning head** (an LSTM with deformable soft attention), and an **event counter** that predicts how many events the video contains. We chose it because it is competitive with the state of the art and, unlike SwinBERT, does not already use captions during training, which leaves room for semantic alignment.

{% include project-figure.html src="/images/project_images/DenseVideoCaptioning/pdvc_framework.jpg" caption="Fig. 1: The PDVC framework (figure from Wang et al., ICCV 2021)" %}

## Method: a video feature tuner

We first train a **video feature tuner** on its own (Fig. 2). Captions go through CLIP's frozen, pretrained text encoder, while the extracted video features go through the tuner. A cosine similarity loss between the two outputs updates the tuner. The embeddings have different shapes: caption embeddings are B×W×768 (W words) and video embeddings are B×200×3072 (200 time steps). We therefore average the caption embeddings over words, and pass the video embeddings through a one-layer **dimension matcher** before averaging over time, so both become B×768.

{% include project-figure.html src="/images/project_images/DenseVideoCaptioning/tuner_training.png" caption="Fig. 2: Training the tuner against frozen CLIP caption embeddings" width="720" %}

The trained tuner is then frozen and inserted into PDVC right after the video feature extractor (Fig. 3), and the rest of PDVC is trained from scratch on YouCook2. The idea is that the tuner brings some of CLIP's language knowledge into the features of videos it has never seen.

{% include project-figure.html src="/images/project_images/DenseVideoCaptioning/tuner_integration.png" caption="Fig. 3: The frozen tuner inside the PDVC pipeline" width="760" %}

We tried four tuner architectures. Conv1 convolves along the feature dimension and Conv2 along the time dimension.

| Tuner | Architecture |
| --- | --- |
| Linear | 2 × Linear(3072, 3072), with BatchNorm and GELU |
| Conv1 | 2 × depthwise Conv1d(3072, 3072, 5, 2), with BatchNorm and GELU |
| Conv1 + Linear | Conv1, then BatchNorm and Linear(3072, 3072) |
| Conv2 | depthwise Conv1d(200, 200, 5, 2) layers, with BatchNorm and GELU |

## Dataset and metrics

PDVC was originally trained on ActivityNet Captions and YouCook2. Because of compute limits we used only **YouCook2**, about 2,000 cooking videos of roughly five minutes each with around eight annotated sentences per video, split 75/25 into train and test. We report the same metrics as the PDVC paper: **BLEU4**, **METEOR** and **CIDEr**, which measure how well generated captions match the references, and **SODA_c**, which measures how well the captions tell the story of the whole video.

## Results

| Model | BLEU4 | METEOR | CIDEr | SODA_c |
| --- | --- | --- | --- | --- |
| PDVC baseline | 0.76 ± 0.05 | 4.39 ± 0.07 | 20.68 ± 0.21 | 4.47 ± 0.87 |
| + Linear tuner | 0.87 ± 0.06 | **4.74 ± 0.09** | 21.76 ± 0.04 | 4.45 ± 1.13 |
| + Conv1 tuner | **0.90 ± 0.02** | 4.53 ± 0.07 | **22.32 ± 0.05** | **4.50 ± 1.48** |
| + Conv1 + Linear tuner | 0.77 ± 0.15 | 4.48 ± 0.02 | 21.07 ± 0.92 | 4.47 ± 1.49 |
| + Conv2 tuner | 0.40 ± 0.08 | 3.35 ± 0.01 | 14.34 ± 0.02 | 3.53 ± 0.71 |

Our baseline numbers are close to those reported for PDVC. The Linear, Conv1 and Conv1 + Linear tuners each beat the baseline on at least three of the four metrics, and **Conv1 beats it on all four**, improving precision, recall and storytelling together. Conv2 scores lowest everywhere: with far fewer parameters it cannot align the features and becomes a bottleneck.

## Discussion and future work

Semantic alignment clearly helps dense video captioning, but the scores vary noticeably between training runs, which we attribute to YouCook2's small size. A badly designed tuner (Conv2) can also hurt performance, so the tuner architecture matters. Next steps would be training on larger datasets such as ActivityNet, trying transformer- or attention-based tuners and other text encoders, and a dimension-matching method that does not average away the temporal information.
