---
title: "Dense Video Captioning"
collection: projects
permalink: /projects/p5
excerpt: 'Academic Group Project, Jan 2023 – May 2023'
kind: Academic Group Project
dates: Jan 2023 – May 2023
teaser: /images/project_images/teasers/p5.mp4
poster: /images/project_images/teasers/p5.jpg
links:
  - label: Code
    url: https://github.com/ologandavid/DenseVideoCaptioning
tech_stack: Python, AWS, GCP
summary:
  - Improved dense video captioning by adding a tuner network that semantically aligns video features with a language model before the PDVC (Parallel Decoding for Dense Video Captioning) model.
  - On YouCook2, the Linear, Conv1 and Conv1 + Linear tuners beat the PDVC baseline, with Conv1 better on every metric (BLEU4, METEOR, CIDEr, SODA_c).
---

## Abstract

Dense video captioning has gained a lot of attention in areas such as autonomous driving, video surveillance and accessibility. This project improves dense video captioning by using language models to semantically align video features, and compares the approach with the baseline model, Parallel Decoding for Dense Video Captioning (PDVC), which has shown strong results. Because of compute limits we used the YouCook2 dataset. Semantic alignment comes from a tuner network placed before the PDVC framework, and we tried several tuner architectures. The modified PDVC with semantic alignment consistently outperforms the baseline across evaluation metrics.

{% include project-figure.html src="/images/project_images/DenseVideoCaptioning/caption_example.mp4" caption="Fig. 1: Dense captions generated for a video, with their time ranges" width="520" %}

## Method

We first established the baseline performance of PDVC on YouCook2. We then added a tuner network in front of PDVC, trained it with several architectures, and integrated each into PDVC for evaluation. We measured BLEU4, METEOR, CIDEr and SODA_c to assess both caption quality and how well the alignment works, and compared each tuner against the baseline and against each other.

## Results

Our baseline numbers closely match those reported in previous work. The tuner network has a large effect: the Linear, Conv1 and Conv1 + Linear tuners consistently beat the baseline PDVC on several metrics, and Conv1 is better on all of them. Conv2, on the other hand, scores notably lower on every metric, probably because its limited parameters become a bottleneck for semantic alignment.

## Discussion

Semantic alignment has a substantial impact: models that use it consistently score higher, which indicates better captions. The scores do vary, which we attribute to the relatively small YouCook2 dataset, so the size and quality of training data matter for consistent performance. A poorly trained tuner, like Conv2, hurts results, so tuner architectures need careful tuning.

## Future work

Training on larger and more diverse datasets such as ActivityNet could improve generalization and make the metrics more stable. Other directions are transformer- and attention-based tuners, different text encoders for better semantic alignment, and dimension-matching methods that preserve more information.
