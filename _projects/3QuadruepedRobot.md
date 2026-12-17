---
header:
  og_image: og/p3.png
title: "Quadruped Robot"
collection: projects
permalink: /projects/p3
description: "Led a team of four students to design and prototype a quadruped walking robot with yaw, pitch and roll control, and implemented trot, canter and pace gaits to compare the performance and stability of each."
excerpt: 'Independent Group Project, Oct 2019 – Dec 2021'
kind: Independent Group Project
dates: Oct 2019 – Dec 2021
teaser: /images/project_images/teasers/p3.mp4
poster: /images/project_images/teasers/p3.jpg
links:
  - label: Code
    url: https://github.com/FanFeast/Quadruped_Robot
  - label: Notion
    url: https://common-bathtub-ada.notion.site/Quadrupled-Project-5025fb31b81147499df83d656a3e7b42
tech_stack: Python (PyBullet), ROS, SolidWorks, MATLAB, Simulink (Robotics Toolbox)
summary:
  - Led a team of four students to design and prototype a quadruped walking robot with yaw, pitch and roll control, and implemented trot, canter and pace gaits to compare the performance and stability of each.
  - Redesigned the legs so the robot can perform backflips, and analyzed the leg workspace using the kinematics and equations of motion, with Simulink and PyBullet for animation.
---

## Introduction

The idea behind the project was to create a new leg design for quadruped robots. Four-legged robots can navigate terrain that is inaccessible to wheeled or bipedal robots, which makes them useful for search and rescue, exploring rough terrain, inspecting industrial equipment and infrastructure, and agricultural tasks such as herding livestock or monitoring crops. The stability of four legs also suits tasks that need high precision, such as carrying and manipulating heavy objects.

{% include project-figure.html src="/images/project_images/QuadrupedRobot/Quad_project_render_1.png" caption="Fig. 1: Render of the robot" width="650" %}

## Motivation

The goal was to redesign the leg to increase its workspace. Legged robots have become increasingly important because they can handle complex and uneven terrain, such as rocky or steep ground or disaster areas full of debris, where wheeled vehicles cannot operate. They are also suited to tasks that need more dexterity and mobility, such as manipulating objects or interacting with people.

{% include project-figure.html src="/images/project_images/QuadrupedRobot/Quad_project_Leg_Redesign.png" caption="Fig. 2: Redesigned leg with out-of-plane joints" width="520" %}

## Mechanical design

Fig. 2 shows the new leg design, which gives the robot a larger workspace while keeping the capabilities of the previous design. The kinematic analysis and the math behind the robot are on the [Notion page](https://common-bathtub-ada.notion.site/Quadrupled-Project-5025fb31b81147499df83d656a3e7b42).

{% include project-figure.html src="/images/project_images/QuadrupedRobot/Quad_project_simulation_1.mp4" caption="Video 1: Movement while standing still" controls="true" width="700" %}

{% include project-figure.html src="/images/project_images/QuadrupedRobot/Quad_project_simulation_2.mp4" caption="Video 2: Locomotion" controls="true" width="700" %}

## Results

The simulations show the final capabilities of the robot. Because the limbs are out of plane, the robot can drop down to a much lower height, which improves its mobility in cramped quarters and low-lying areas. It keeps all of its previous functionality, and the redesigned legs add no new constraints.
