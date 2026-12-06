---
title: "CutScene: Active Vision for Next Best View Planning"
collection: projects
permalink: /projects/p7
redirect_from:
  - /projects/7CutSceneAugmentation/
excerpt: '(CMU 16824 Course Project [January 2023 - May 2023]) <a href="https://github.com/FanFeast/cutscene.github.io" target="_blank">Visit Project</a><br/><video src="/images/project_images/CutScene/cutscene_augmentation.mp4" autoplay loop muted playsinline controls="controls" style="max-height: 300px;">Your browser does not support the video tag.</video>'
---
[[Project Page]](https://github.com/FanFeast/cutscene.github.io) [[Code]](https://github.com/FanFeast/NeU-NBV-prediction)

* <b>Team:</b> [Mukul Ganwal](https://www.linkedin.com/in/mukul-ganwal/), [Aditya Rauniyar](https://adityarauniyar.com/), [Omar Alama](https://www.linkedin.com/in/omaralama/), [Yuechuan Hou](https://yuechuanhou.com/), Carnegie Mellon University (16824 Visual Learning and Recognition)
* <b>Tech Stack:</b> Python, PyTorch, PixelNeRF / NeU-NBV, Blender, UrbanScene3D
* <b> Summary </b>
  * Extended next best view (NBV) planning with uncertainty-aware neural rendering (NeU-NBV) from small indoor objects to large outdoor scenes
  * Built a Blender pipeline that renders UrbanScene3D environments into DTU-style datasets with camera poses, and ran a viewing range sensitivity analysis (30°, 60°, 90°)
  * Introduced <b>cutscene augmentation</b>: semantically dividing a large scene into smaller subscenes to increase data variation, which improved novel view quality and let the model generalize to a 90° viewing range despite never training on more than 60°
  * Our planner outperformed both the DTU-pretrained baseline and a maximum view distance heuristic in reconstruction quality (PSNR and SSIM)
  <br><br>
* <b> In-Depth </b>

  * <p style="text-align: justify;"><b>Introduction</b><br>Embodied robotic intelligence relies on active perception: deciding where to look next to understand a scene. Next best view planning chooses the camera pose that adds the most information, which matters for inspection, manipulation and vision-based navigation. The NeU-NBV framework by Jin et al. does this with an image-based neural renderer that predicts both color and its own uncertainty for any candidate view, but it was trained and evaluated on small, object-centric DTU scenes. This project asks how well that approach carries over to large outdoor scenes, and how to train it when such scenes are scarce.</p>

  * <p style="text-align: justify;"><b>Approach</b><br>NeU-NBV adapts PixelNeRF to planning in two ways: it speeds up volumetric rendering with LSTM-based ray marching, and it predicts uncertainty by modelling each pixel's color as a log-normal distribution. Given two starting reference views, the planner samples candidate views within a limited viewing range, renders RGB and uncertainty for each, and moves to the view with the highest predicted uncertainty (the largest information gain). It repeats until the view budget is spent.</p>

  <div style="text-align:center">
    <img src="/images/project_images/CutScene/network_architecture.png" alt="Uncertainty prediction network architecture" style="max-width:100%;width:650px;">
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-1 Uncertainty prediction network architecture</em></u></figcaption>
  <br>
  <div style="text-align:center">
    <img src="/images/project_images/CutScene/nbv_planning_architecture.png" alt="NBV planning architecture" style="max-width:100%;width:650px;">
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-2 Next best view planning loop</em></u></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Training on larger outdoor scenes</b><br>Models pretrained on DTU struggle on large outdoor navigation scenes they were never trained on. We imported the UrbanScene3D environment (.obj) into Blender and wrote a script that renders a dataset emulating DTU's camera poses and image format, so the same training pipeline could be used on outdoor data.</p>

  <div style="text-align:center">
    <video src="/images/project_images/CutScene/dataset_renders.mp4" autoplay loop muted playsinline style="max-width:100%;width:550px;"></video>
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-3 Capturing training views of an UrbanScene3D scene in Blender</em></u></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Viewing range sensitivity analysis</b><br>Using a double-dome camera setup around the scene, we generated datasets with different viewing ranges (30°, 60° and 90°) and trained a model on each. Smaller ranges gave clearly better reconstruction (PSNR and SSIM), but a range that is too small limits how far the model can predict novel views, while one that is too large destabilises training. The framework turned out to be very sensitive to this parameter.</p>

  <div style="text-align:center">
    <video src="/images/project_images/CutScene/viewing_ranges.mp4" autoplay loop muted playsinline style="max-width:100%;width:550px;"></video>
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-4 Selecting camera views for different viewing ranges</em></u></figcaption>
  <br>
  <div style="display: flex; flex-direction: row; justify-content: center; align-items: center;">
    <div style="width: 50%; text-align: center;">
      <img src="/images/project_images/CutScene/viewing_range_psnr.png" alt="PSNR by viewing range" style="width: 100%;" />
    </div>
    <div style="width: 50%; text-align: center;">
      <img src="/images/project_images/CutScene/viewing_range_ssim.png" alt="SSIM by viewing range" style="width: 100%;" />
    </div>
  </div>
  <figcaption style="text-align: center;"><em><u>Fig-5 PSNR (left) and SSIM (right) during training for each viewing range</u></em></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Cutscene augmentation</b><br>Inspired by simple 2D augmentations such as cutout and cutmix, and by the observation that large outdoor scenes are scarce but are made of many smaller subscenes, we introduced cutscene augmentation: the scene is semantically divided into smaller pieces, and each piece becomes its own training scene. This multiplies the amount and variety of training data and reduces overfitting.</p>

  <div style="text-align:center">
    <video src="/images/project_images/CutScene/how_to_cutscene.mp4" autoplay loop muted playsinline style="max-width:100%;width:550px;"></video>
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-6 Cutting a large scene into subscenes</em></u></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Results</b><br>Models were trained for 200 epochs on an NVIDIA 3090 Ti. To test generalization, we swept the camera 90° in x and y (from -45°,-45° to +45°,+45° around the bird's eye view) with fixed reference views. The model trained with cutscene augmentation produced sharper renders and much cleaner uncertainty than the plain 60° model, even though it never saw more than 60° of viewing range in a single sample.</p>

  <div style="display: flex; flex-direction: row; justify-content: center; align-items: flex-start; gap: 8px;">
    <div style="width: 33%; text-align: center;">
      <video src="/images/project_images/CutScene/town_ground_truth.mp4" autoplay loop muted playsinline style="width: 100%;"></video>
      <small>Ground truth</small>
    </div>
    <div style="width: 33%; text-align: center;">
      <video src="/images/project_images/CutScene/town_60deg_uncertainty.mp4" autoplay loop muted playsinline style="width: 100%;"></video>
      <small>Uncertainty, 60°</small>
    </div>
    <div style="width: 33%; text-align: center;">
      <video src="/images/project_images/CutScene/town_60deg_ca_uncertainty.mp4" autoplay loop muted playsinline style="width: 100%;"></video>
      <small>Uncertainty, 60° + cutscene</small>
    </div>
  </div>
  <figcaption style="text-align: center;"><em><u>Fig-7 A 90° camera sweep: predicted uncertainty without and with cutscene augmentation</u></em></figcaption>
  <br>
  <div style="display: flex; flex-direction: row; justify-content: center; align-items: center;">
    <div style="width: 50%; text-align: center;">
      <img src="/images/project_images/CutScene/cutscene_psnr.png" alt="PSNR with and without cutscene" style="width: 100%;" />
    </div>
    <div style="width: 50%; text-align: center;">
      <img src="/images/project_images/CutScene/cutscene_ssim.png" alt="SSIM with and without cutscene" style="width: 100%;" />
    </div>
  </div>
  <figcaption style="text-align: center;"><em><u>Fig-8 PSNR (left) and SSIM (right) during training, with and without cutscene augmentation</u></em></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Next best view planning</b><br>Finally, we ran planning with the trained model: starting from two random views, each policy picks the next view from all available ground-truth views. We compared our model (cutscene + uncertainty-guided) against the DTU-pretrained model and a maximum view distance heuristic. Ours reached higher reconstruction quality at every step, extending the NeU-NBV framework to large outdoor scenes.</p>

  <div style="text-align:center">
    <img src="/images/project_images/CutScene/nbv_planning_results.png" alt="NBV planning results" style="max-width:100%;width:700px;">
  </div>
  <figcaption style="text-align: center;"><u><em>Fig-9 Reconstruction quality as views are collected: ours vs. DTU baseline vs. maximum view distance</em></u></figcaption>
  <br>

  * <p style="text-align: justify;"><b>Future work</b><br>Automate the semantic division with bird's eye view detectors or geometric clustering; rearrange cut-out subscenes into new configurations for even more variety; schedule the viewing range to grow during training for stability and generalization; and explore collaborative data collection with multiple UAVs.</p>

<br>

**Citation:**
```bibtex
@article{2023cutscene,
  title={Cutscene: Active vision for Next Best View Planning in outdoor scenes},
  author={Rauniyar, Aditya and Alama, Omar and Hou, Yuechuan and Ganwal, Mukul},
  year={2023}
}
```
