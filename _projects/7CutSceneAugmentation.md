---
header:
  og_image: og/p7.png
title: "CutScene: Active Vision for Next Best View Planning"
collection: projects
permalink: /projects/p7
redirect_from:
  - /projects/7CutSceneAugmentation/
description: "Extended next best view (NBV) planning with uncertainty-aware neural rendering (NeU-NBV) from small indoor objects to large outdoor scenes."
excerpt: 'CMU 16824 Course Project, Jan 2023 – May 2023'
kind: CMU 16824 Course Project
dates: Jan 2023 – May 2023
teaser: /images/project_images/teasers/p7.mp4
poster: /images/project_images/teasers/p7.jpg
links:
  - label: Project Page
    url: https://fanfeast.github.io/cutscene/
  - label: Code
    url: https://github.com/FanFeast/NeU-NBV-prediction
team: "[Mukul Ganwal](https://www.linkedin.com/in/mukul-ganwal/), [Aditya Rauniyar](https://adityarauniyar.com/), [Omar Alama](https://www.linkedin.com/in/omaralama/), [Yuechuan Hou](https://yuechuanhou.com/), Carnegie Mellon University (16-824 Visual Learning and Recognition)"
tech_stack: Python, PyTorch, PixelNeRF / NeU-NBV, Blender, UrbanScene3D
summary:
  - Extended next best view (NBV) planning with uncertainty-aware neural rendering (NeU-NBV) from small indoor objects to large outdoor scenes.
  - Built a Blender pipeline that renders UrbanScene3D environments into DTU-style datasets with camera poses, and ran a viewing range sensitivity analysis (30°, 60°, 90°).
  - Introduced **cutscene augmentation**, semantically dividing a large scene into smaller subscenes to increase data variation, which improved novel view quality and let the model generalize to a 90° viewing range despite never training on more than 60°.
  - Our planner outperformed both the DTU-pretrained baseline and a maximum view distance heuristic in reconstruction quality (PSNR and SSIM).
---

## Introduction

Embodied robotic intelligence relies on active perception: deciding where to look next to understand a scene. Next best view planning chooses the camera pose that adds the most information, which matters for inspection, manipulation and vision-based navigation. The NeU-NBV framework by Jin et al. does this with an image-based neural renderer that predicts both color and its own uncertainty for any candidate view, but it was trained and evaluated on small, object-centric DTU scenes. This project asks how well that approach carries over to large outdoor scenes, and how to train it when such scenes are scarce.

## Approach

NeU-NBV adapts PixelNeRF to planning in two ways: it speeds up volumetric rendering with LSTM-based ray marching, and it predicts uncertainty by modelling each pixel's color as a log-normal distribution. Given two starting reference views, the planner samples candidate views within a limited viewing range, renders RGB and uncertainty for each, and moves to the view with the highest predicted uncertainty (the largest information gain). It repeats until the view budget is spent.

{% include project-figure.html src="/images/project_images/CutScene/network_architecture.png" caption="Fig. 1: Uncertainty prediction network architecture" width="650" %}

{% include project-figure.html src="/images/project_images/CutScene/nbv_planning_architecture.png" caption="Fig. 2: Next best view planning loop" width="650" %}

## Training on larger outdoor scenes

Models pretrained on DTU struggle on large outdoor navigation scenes they were never trained on. We imported the UrbanScene3D environment (.obj) into Blender and wrote a script that renders a dataset emulating DTU's camera poses and image format, so the same training pipeline could be used on outdoor data.

{% include project-figure.html src="/images/project_images/CutScene/dataset_renders.mp4" caption="Fig. 3: Capturing training views of an UrbanScene3D scene in Blender" width="550" %}

## Viewing range sensitivity analysis

Using a double-dome camera setup around the scene, we generated datasets with different viewing ranges (30°, 60° and 90°) and trained a model on each. Smaller ranges gave clearly better reconstruction (PSNR and SSIM), but a range that is too small limits how far the model can predict novel views, while one that is too large destabilises training. The framework turned out to be very sensitive to this parameter.

{% include project-figure.html src="/images/project_images/CutScene/viewing_ranges.mp4" caption="Fig. 4: Selecting camera views for different viewing ranges" width="550" %}

{% include project-figure.html src="/images/project_images/CutScene/viewing_range_psnr.png, /images/project_images/CutScene/viewing_range_ssim.png" caption="Fig. 5: PSNR (left) and SSIM (right) during training for each viewing range" %}

## Cutscene augmentation

Inspired by simple 2D augmentations such as cutout and cutmix, and by the observation that large outdoor scenes are scarce but are made of many smaller subscenes, we introduced cutscene augmentation: the scene is semantically divided into smaller pieces, and each piece becomes its own training scene. This multiplies the amount and variety of training data and reduces overfitting.

{% include project-figure.html src="/images/project_images/CutScene/how_to_cutscene.mp4" caption="Fig. 6: Cutting a large scene into subscenes" width="550" %}

## Results

Models were trained for 200 epochs on an NVIDIA 3090 Ti. To test generalization, we swept the camera 90° in x and y (from -45°,-45° to +45°,+45° around the bird's eye view) with fixed reference views. The model trained with cutscene augmentation produced sharper renders and much cleaner uncertainty than the plain 60° model, even though it never saw more than 60° of viewing range in a single sample.

{% include project-figure.html src="/images/project_images/CutScene/town_ground_truth.mp4, /images/project_images/CutScene/town_60deg_uncertainty.mp4, /images/project_images/CutScene/town_60deg_ca_uncertainty.mp4" caption="Fig. 7: A 90° camera sweep. Left to right: ground truth, uncertainty at 60°, uncertainty at 60° with cutscene augmentation" %}

{% include project-figure.html src="/images/project_images/CutScene/cutscene_psnr.png, /images/project_images/CutScene/cutscene_ssim.png" caption="Fig. 8: PSNR (left) and SSIM (right) during training, with and without cutscene augmentation" %}

## Next best view planning

Finally, we ran planning with the trained model: starting from two random views, each policy picks the next view from all available ground-truth views. We compared our model (cutscene + uncertainty-guided) against the DTU-pretrained model and a maximum view distance heuristic. Ours reached higher reconstruction quality at every step, extending the NeU-NBV framework to large outdoor scenes.

{% include project-figure.html src="/images/project_images/CutScene/nbv_planning_results.png" caption="Fig. 9: Reconstruction quality as views are collected: ours vs. DTU baseline vs. maximum view distance" width="700" %}

## Future work

Automate the semantic division with bird's eye view detectors or geometric clustering; rearrange cut-out subscenes into new configurations for even more variety; schedule the viewing range to grow during training for stability and generalization; and explore collaborative data collection with multiple UAVs.

## Citation

```bibtex
@article{2023cutscene,
  title={Cutscene: Active vision for Next Best View Planning in outdoor scenes},
  author={Rauniyar, Aditya and Alama, Omar and Hou, Yuechuan and Ganwal, Mukul},
  year={2023}
}
```
