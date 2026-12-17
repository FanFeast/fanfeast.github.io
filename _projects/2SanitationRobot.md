---
header:
  og_image: og/p2.png
title: "Sanitation Robot"
collection: projects
permalink: /projects/p2
description: "Led a team of twelve students to design and prototype a modular sanitation robot that can be upgraded or downgraded by adding or removing blocks."
excerpt: 'Independent Group Project, Jun 2020 – Feb 2021'
kind: Independent Group Project
dates: Jun 2020 – Feb 2021
teaser: /images/project_images/teasers/p2.mp4
poster: /images/project_images/teasers/p2.jpg
links:
  - label: Report
    url: https://drive.google.com/file/d/1jr6RCCDWNcdROn00SAsmR9s1Q2w9nzuz/view?usp=share_link
tech_stack: Python, CoppeliaSim (V-REP), SolidWorks
summary:
  - Led a team of twelve students to design and prototype a modular sanitation robot that can be upgraded or downgraded by adding or removing blocks.
  - Designed the modules for control and power, sensing and camera, dry/wet mopping and vacuum, and UV-light sanitation.
  - Implemented two operating modes, a systematic A* coverage path for empty rooms and a random, obstacle-avoiding mode for when people are around, and simulated them in CoppeliaSim.
  - Sold nine prototypes to early customers, mainly libraries and gyms.
---

## Introduction

The goal of this project was a modular sanitation robot that can be easily upgraded or downgraded by adding or removing specific blocks. This is a cost-effective solution for customers, who don't have to buy an entirely new robot to change its features. The robot is built from specialized blocks for specific purposes: motor and sensor controllers, wiring for the camera and inputs, dry/wet mopping, vacuuming, and UV-light sanitation.

{% include project-figure.html src="/images/project_images/SanitationRobot/Sanitation_Robot_1.png" caption="Fig. 1: The Pioneer 3-DX robot" width="650" %}

## Mechanical design

We used the Pioneer 3-DX (Fig. 1) as the base for our sanitation robot and made significant upgrades to its design. We divided the robot into modular blocks (Fig. 2), each designed for a particular task: block 1 holds the motor and sensor controllers and the battery, block 2 the sensors and wiring for the camera and inputs, block 3 the dry mop, wet mop and vacuum, and block 0 is the UV-light sanitation module.

{% include project-figure.html src="/images/project_images/SanitationRobot/Sanitation_Robot_2.png" caption="Fig. 2: Render of the sanitation robot" width="480" %}

## How it works

The robot has two modes of operation: systematic clean-up (Fig. 3) and random (Video 1). Systematic clean-up runs when the room is empty: the robot follows a fixed path planned with A* while sanitizing and mopping the entire space. In random mode the robot moves around freely without colliding with objects, obstacles or people.

{% include project-figure.html src="/images/project_images/SanitationRobot/Sanitation_Robot_3.png" caption="Fig. 3: Systematic clean-up path" width="420" %}

{% include project-figure.html src="/images/project_images/SanitationRobot/Sanitation_Robot_Video_Simulation.mp4" caption="Video 1: Random motion in simulation" controls="true" width="700" %}

## Conclusion

We designed and built a modular sanitation robot that can be easily upgraded or downgraded by adding or removing blocks. We sold nine prototypes to initial investors, particularly owners of libraries and gyms, who benefit most from such a product. The two modes of operation make it flexible, reliable and effective for customers.
