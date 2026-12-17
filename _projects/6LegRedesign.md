---
header:
  og_image: og/p6.png
title: "Passive Energy Saving Robot Leg Design"
collection: projects
permalink: /projects/p6
description: "Designed and built a robot leg that uses springs in place of tendons to store kinetic energy, and a control system that exploits the elastic energy stored in the springs."
excerpt: 'Academic Group Project, Jan 2023 – May 2023'
kind: Academic Group Project
dates: Jan 2023 – May 2023
teaser: /images/project_images/teasers/p6.mp4
poster: /images/project_images/teasers/p6.jpg
links:
  - label: Code
    url: https://github.com/zixinz990/tmotor_control.git
  - label: Slides
    url: https://drive.google.com/file/d/1YH2SXor0f9zLILvrttu8ooUXfFZA1RXS/view?usp=sharing
  - label: Report
    url: https://drive.google.com/file/d/10C_aoFh_Ykzs-RlOpSs_AOkqbiSgTQIf/view?usp=sharing
tech_stack: Python, C/C++
summary:
  - Designed and built a robot leg that uses springs in place of tendons to store kinetic energy, and a control system that exploits the elastic energy stored in the springs.
  - Ran experiments comparing the energy efficiency and dynamic performance of different spring configurations against a standard two-link leg, to inform the design and control of more energy-efficient legged robots.
---

## Introduction

Legged robots can traverse uneven terrain that is hard for wheeled robots. As legged robots get more complex, they need new designs that improve performance, especially energy efficiency. This project proposes a mechanical add-on, inspired by the legs of the ostrich, that lets legged robots recover energy. More efficient legged robots are useful in fields such as search and rescue, exploration and agriculture.

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/Leg_Design_1.png" caption="Fig. 1: Hypothesis and expected energy transfer (assuming no losses)" width="600" %}

## Electronics

Two brushless DC (BLDC) motors, chosen for their durability and efficiency, drive the leg. They connect to a Teensy 4.1 microcontroller through a CAN bus module that handles communication, and the microcontroller is programmed with the Arduino IDE for faster, simpler development. A PC supplies 5 V and uploads code to the Teensy, and a power supply delivers 24 V to the motors.

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/Leg_Design_2.png" caption="Fig. 2: System design" width="600" %}

## Control

To detect a jump, a contact sensor at the end of the leg triggers when the leg touches the ground. A state estimator tracks the position and state of the leg and makes sure it always returns to its initial position, so the robot can jump again.

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/Leg_Design_3.png" caption="Fig. 3: Controller design" width="600" %}

## Experiment

To make the jumping motion more efficient, we added passive dynamics: springs installed between the thigh and the calf, inspired by the tendons in animal legs. To measure their effect, the leg is fixed onto a track and set to jump to the same height each time, with a weight on top to simulate the rest of a robot dog. We measure the energy consumed by the motor, which runs on 24 V, and compute the total power used over a cycle of jumps, then compare configurations.

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/Leg_Design_4.png" caption="Fig. 4: Experimental setup" width="560" %}

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/Leg_Design_5.png" caption="Fig. 5: Jump height with and without the spring" width="600" %}

{% include project-figure.html src="/images/project_images/PassiveEnergySavingRobotLeg/leg_jumping.mp4" caption="Video 1: The leg jumping" controls="true" width="480" %}

## Result

The experiments confirmed our initial hypothesis. Future work includes trying different springs and orientations to study how position and Hooke's law affect the efficiency gain.
