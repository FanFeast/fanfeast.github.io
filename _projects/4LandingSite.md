---
header:
  og_image: og/p4.png
title: "Lunar PitProbe: Auto Landing & Efficient Rover Routing"
collection: projects
permalink: /projects/p4
description: "In a team of four students, built an algorithm that automates finding the best landing sites around pits on the lunar surface from mesh-grid data of the terrain."
excerpt: 'Academic Group Project, Sep 2022 – Dec 2022'
kind: Academic Group Project
dates: Sep 2022 – Dec 2022
teaser: /images/project_images/teasers/p4.mp4
poster: /images/project_images/teasers/p4.jpg
links:
  - label: Code
    url: https://github.com/FanFeast/Landing_Site_Navigation_and_Path_Planning
  - label: Slides
    url: https://docs.google.com/presentation/d/14eA6XsbJ2c8gRGJ7MdhdhHJT0oORI3D_/edit?usp=sharing&ouid=114350528429388663351&rtpof=true&sd=true
tech_stack: C/C++ (Eigen3, Embree 3, fmt)
summary:
  - In a team of four students, built an algorithm that automates finding the best landing sites around pits on the lunar surface from mesh-grid data of the terrain.
  - Implemented A* path planning to find entry points from which the rover can get close to the pit and collect samples and photos as efficiently as possible.
---

## Introduction

This project was done with the Planetary Robotics Lab at CMU, as part of a larger effort to explore the lunar surface, in particular low-light zones such as pits. Cameras on orbiting satellites can't see into these areas, and the rover can't simply drive in, because it must keep a line of sight with the lander at all times (Fig. 2) to send back photos and samples. We therefore developed an algorithm that finds the optimal landing site and generates an optimal path for the rover. Its input is a 3D model of the landing surface (Fig. 1).

{% include project-figure.html src="/images/project_images/LunarPitProbe/Lunar_project_pit_3d.png" caption="Fig. 1: 3D render of the Lacus Mortis pit" width="520" %}

{% include project-figure.html src="/images/project_images/LunarPitProbe/Lunar_project_LOS1.png, /images/project_images/LunarPitProbe/Lunar_project_LOS2.png" caption="Fig. 2: The rover's line of sight to the lander" %}

## Method

We used ray tracing, a computer-graphics technique that simulates how light rays interact with objects in a scene, to render the 3D model of the lunar surface. Ray tracing gives the distance from the camera to every point on the surface, which produces a depth map. From the depth map we generated a slope map and a line-of-sight (LOS) map.

### Depth and slope mapping

In the slope map, darker shades mean steeper or inaccessible ground. The rover has physical constraints: it must keep a line of sight with the lander, and it is limited in slope and distance. Every candidate landing site is evaluated against these constraints, and a G-score function ranks all possible landing sites and finds the best path for the rover.

{% include project-figure.html src="/images/project_images/LunarPitProbe/Lunar_project_output.png" caption="Fig. 3: Best landing site, vantage points and contour map analysis" width="560" %}

### Line-of-sight mapping

The LOS map marks every point where the lander can communicate with the rover. Because the lander can touch down anywhere inside the targeted landing circle, we also built an LOS aggregate map that combines all possible landing positions, so the chosen site covers the whole pit. In Fig. 3 and Fig. 5 the intensity of green shows how well each point is covered across landing positions. To explore the pit itself, thirty-six vantage points are generated around it at 10-degree intervals from its center (Fig. 4), and the best ones are found by overlaying the LOS map. The G-score function assigns penalties to each parameter to rank the paths.

{% include project-figure.html src="/images/project_images/LunarPitProbe/Lunar_project_Vantage_Point_generation.png" caption="Fig. 4: Vantage points are placed where the LOS coverage meets the pit's border" width="520" %}

Fig. 5 shows the algorithm stepping through candidate landing sites and evaluating which one is best for the rover.

{% include project-figure.html src="/images/project_images/LunarPitProbe/site_evaluator.mp4" caption="Fig. 5: Candidate landing sites (blue circle) and the resulting LOS map (green) over the depth map (red)" width="420" %}

## Results

The algorithm finds a ranked list of the best landing sites and generates an optimal path for the rover around the Lacus Mortis pit. The code is modular, so it can produce paths and landing sites for other requirements by changing the G-score function. We also built an overlay extension, mapWindow, that draws the generated path on top of real imagery of the Moon, which makes the result easy to visualize and check.

{% include project-figure.html src="/images/project_images/LunarPitProbe/Lunar_project_overlay.png" caption="Fig. 6: Generated path overlaid on satellite imagery" width="420" %}
