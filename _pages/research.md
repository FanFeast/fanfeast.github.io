---
header:
  og_image: og/research.png
layout: archive
title: "Research"
permalink: /research/
author_profile: true
excerpt: "Mukul Ganwal's research: robot learning that holds up on real robots. VLA policies, learning from video, world models, policy evaluation and 3D perception."
---

<style>
  .rs { border-top: 1px solid var(--global-border-color); padding: 1.5rem 0 0.5rem; }
  h2 + .rs { border-top: 0; padding-top: 0.5rem; }
  .rs__head { display: flex; flex-wrap: wrap; justify-content: space-between; align-items: baseline; column-gap: 1rem; }
  .rs__title { margin: 0; font-size: 1.35em; }
  .rs__dates { color: var(--global-text-color-light); font-size: 0.9em; white-space: nowrap; }
  .rs__sub { margin: 0.3rem 0 0.75rem; font-weight: bold; }
  .rs__sub span { font-weight: normal; color: var(--global-text-color-light); }
  .rs__links { margin: 0.25rem 0 0.75rem; }
  .rs__links a { margin-right: 1rem; white-space: nowrap; }
  .rs ul { margin: 0; }
  .rs li { margin-bottom: 0.35rem; }
</style>

I'm interested in **robot learning that holds up on real robots**: policies that keep working outside the lab, and the evidence that shows when they don't. Most of my work sits where learned models meet deployed systems in warehouses.

## Interests

- **Vision-language-action (VLA) policies:** how the vision backbone, language conditioning and action representation shape what a policy can do, and what it takes to run one in real time.
- **Learning from video:** inverse dynamics models that recover robot actions from video, so footage without action labels can become training data.
- **World models:** predictive models of the scene that a policy can plan against or be evaluated in.
- **Policy evaluation and failure analysis:** measuring policies honestly, including the cases where offline metrics and real success disagree.
- **3D perception:** the geometry and scene understanding that manipulation depends on.

## Independent research

<section class="rs">
  <div class="rs__head">
    <h3 class="rs__title"><a href="/projects/p8">VLA From Scratch</a></h3>
    <span class="rs__dates">Apr 2026 – Aug 2026</span>
  </div>
  <p class="rs__links"><a href="/blog/">Blog series ↗</a><a href="https://github.com/FanFeast/vla-from-scratch">Code ↗</a></p>
  <ul>
    <li>A ten-chapter tutorial that builds a Vision-Language-Action model one concept at a time, from a 3-layer CNN on a toy task to a SmolVLA-style policy (frozen SigLIP + SmolLM2 with a flow-matching action expert) trained on real SO100 robot data.</li>
    <li>Every design choice is measured, failures included: a frozen CLIP encoder beats a scratch CNN 68% to 0%, flow matching is 5× better than DDPM at half the latency, and a policy can reach 0.05 MAE offline while succeeding 0% of the time.</li>
  </ul>
</section>

## Graduate research

<section class="rs">
  <div class="rs__head">
    <h3 class="rs__title"><a href="http://biorobotics.ri.cmu.edu/index.php">Biorobotics Lab, Carnegie Mellon University</a></h3>
    <span class="rs__dates">Apr 2023 – Dec 2023</span>
  </div>
  <p class="rs__sub">Graduate Research Assistant <span>· Advisors: <a href="https://www.ri.cmu.edu/ri-faculty/matthew-j-travers/">Prof. Matthew J. Travers</a>, <a href="https://www.ri.cmu.edu/ri-faculty/howie-choset/">Prof. Howie Choset</a></span></p>
  <ul>
    <li><strong><a href="https://www.cmu.edu/news/stories/archives/2021/july/device-recycling.html">E-waste recycling</a>:</strong> built autonomous battery-extraction systems, using computer vision to close the loop on a UR3 arm that removes components.</li>
    <li>Developed real-time instance segmentation for e-waste recycling, and designed systems for several stages of recycling and recovering rare earth materials.</li>
    <li>Built a Blender pipeline that generates photo-realistic synthetic training images with real-world variation (broken glass, stickers, other deformations) to make the vision models more robust.</li>
    <li><strong>Tools:</strong> ROS, Python, C++, computer vision, CAN bus / CANopen, Blender, CVAT, SolidWorks, MATLAB.</li>
  </ul>
</section>

## Course research projects

<section class="rs">
  <div class="rs__head">
    <h3 class="rs__title"><a href="/projects/p5">Dense Video Captioning with Semantic Alignment</a></h3>
    <span class="rs__dates">Jan 2023 – May 2023</span>
  </div>
  <p class="rs__sub">CMU 11-785 Introduction to Deep Learning</p>
  <p class="rs__links"><a href="https://github.com/ologandavid/DenseVideoCaptioning/blob/main/Documents/FinalReport.pdf">Paper ↗</a><a href="https://drive.google.com/file/d/1g1ZROmPymD6KIVm93VkstF0N0rlmR2c0/view?usp=sharing">Slides ↗</a><a href="https://github.com/ologandavid/DenseVideoCaptioning">Code ↗</a></p>
  <ul>
    <li>Aligned video features with CLIP caption embeddings through a contrastive video feature tuner, then plugged it into PDVC. The best tuner beat the baseline on all four metrics on YouCook2 (CIDEr 22.32 vs. 20.68).</li>
  </ul>
</section>

<section class="rs">
  <div class="rs__head">
    <h3 class="rs__title"><a href="/projects/p7">CutScene: Active Vision for Next Best View Planning</a></h3>
    <span class="rs__dates">Jan 2023 – May 2023</span>
  </div>
  <p class="rs__sub">CMU 16-824 Visual Learning and Recognition</p>
  <p class="rs__links"><a href="https://fanfeast.github.io/cutscene/">Project Page ↗</a><a href="https://github.com/FanFeast/NeU-NBV-prediction">Code ↗</a></p>
  <ul>
    <li>Extended uncertainty-aware next best view planning (NeU-NBV) from small objects to large outdoor scenes, with a scene-splitting augmentation that let the planner generalize to a 90° viewing range despite training on at most 60°.</li>
  </ul>
</section>
