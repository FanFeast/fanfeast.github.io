---
header:
  og_image: og/p8.png
title: "VLA From Scratch"
collection: projects
permalink: /projects/p8
description: "A ten-chapter, build-it-yourself tutorial for Vision-Language-Action models: each chapter adds exactly one concept, with runnable code, a Colab notebook, tests and a locked environment."
excerpt: 'Personal Project, Apr 2026 – Aug 2026'
kind: Personal Project
dates: Apr 2026 – Aug 2026
teaser: /images/project_images/teasers/p8.mp4
poster: /images/project_images/teasers/p8.jpg
links:
  - label: Code
    url: https://github.com/FanFeast/vla-from-scratch
  - label: Blog series
    url: /blog/
tech_stack: Python, PyTorch, SigLIP, CLIP, SmolLM2 / SmolVLM2, LeRobot, flow matching, LoRA (from scratch and peft)
summary:
  - "A ten-chapter, build-it-yourself tutorial for Vision-Language-Action models: each chapter adds exactly one concept, with runnable code, a Colab notebook, tests and a locked environment."
  - Ends at a SmolVLA-style model (frozen SigLIP + SmolLM2, trainable flow-matching action expert) trained on real SO100 robot data, 323.7M parameters of which 20.8M train.
  - Every result is measured, failures included, and written up as a ten-part blog series.
---

## What it is

nanoGPT showed how to build an LLM in a few hundred readable lines. This project does the same for **Vision-Language-Action (VLA)** models: start with a 3-layer CNN on a toy pushing task and finish with a SmolVLA-like architecture trained on real robot data, LoRA fine-tuned, and run in real time with asynchronous action chunking. It is written for ML and robotics engineers who know PyTorch and basic transformers but have never built a VLA.

{% include project-figure.html src="/images/blog/vla/vla_anatomy.svg" caption="Fig. 1: The anatomy of a VLA. Every chapter changes one box." width="760" %}

## The chapters

Each chapter's result is the argument for the next chapter's design.

| # | Chapter | Adds | Key result |
| --- | --- | --- | --- |
| 0 | [What a VLA actually is](/blog/vla-from-scratch/00-what-is-a-vla/) | VLA taxonomy and the three design axes | |
| 1 | [A VLA in 200 lines](/blog/vla-from-scratch/01-tiny-vla/) | 3-layer CNN + MLP head on a toy task | 70–80% success, nothing pretrained |
| 2 | [Borrowing a vision encoder](/blog/vla-from-scratch/02-vision-backbone/) | Frozen CLIP / SigLIP | Frozen CLIP 68% vs scratch CNN 0% |
| 3 | [Teaching it to read](/blog/vla-from-scratch/03-language-conditioning/) | SmolLM2 + cross-attention fusion | Cross-attention loses to concat at 40× the cost |
| 4 | [How do you represent an action?](/blog/vla-from-scratch/04-action-representations/) | Discrete, regression, diffusion heads; chunking | Chunking is the biggest lever: 95% |
| 5 | [Real robots break everything](/blog/vla-from-scratch/05-scaling-up/) | Real data (PushT, ALOHA) via LeRobot | 0.05 MAE and 0% success at once |
| 6 | [Flow matching](/blog/vla-from-scratch/06-flow-matching/) | Transformer action expert | 5× DDPM's coverage at half the latency |
| 7 | [Assembling the whole thing](/blog/vla-from-scratch/07-full-vla/) | SigLIP + SmolLM2 + flow-matching expert | 20.8M of 323.7M parameters train |
| 8 | [LoRA, from the adapter up](/blog/vla-from-scratch/08-lora-finetuning/) | LoRA from scratch + the OpenVLA-7B recipe | +5.3% from 0.13% of the parameters |
| 9 | [Latency is the last boss](/blog/vla-from-scratch/09-eval-and-deploy/) | Closed-loop eval + async inference | Async overhead +5.1% vs sync's +22.8% |

## The final model

The Chapter 7 model takes a 512×512 image, an instruction and the robot's joint state, and outputs a chunk of 10 actions for a 6-DOF SO100 arm. SigLIP and SmolLM2 stay frozen. Pixel shuffle cuts 1024 vision tokens to 64, and the language model is truncated at layer 16 of 32 because the later layers only exist to produce text. Only the action expert and the state projector train, 20.8M of 323.7M parameters, on 158 episodes (78,300 frames) of pick-and-place, stacking and sorting.

{% include project-figure.html src="/images/blog/vla/ch07_smolvla.svg" caption="Fig. 2: The assembled SmolVLA-style model" width="760" %}

## What it teaches

The through-line is a chain of honest failures rather than a demo that works:

- A pretrained vision encoder is worth more than a bigger policy.
- Sophisticated fusion is not free: cross-attention lost to concatenation on a task with nothing to ground.
- Low offline loss is not task success. A policy can match human actions to 0.05 MAE and still fail every rollout, and MSE averages multi-modal demonstrations into paths nobody drove.
- Model capacity has to match the data: a 96.3M denoiser overfit, and 12.4M worked.
- Check before believing: the LoRA gain is verified over 8 paired seeds.
- When a 73 ms policy has to drive a 33 ms control loop, change the architecture, not the kernel.

The [blog series](/blog/) walks through every chapter with its numbers.
