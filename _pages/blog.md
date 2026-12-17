---
excerpt: "VLA From Scratch: a ten-part series that builds a Vision-Language-Action model from a toy CNN to a SmolVLA-style policy, with every result measured."
header:
  og_image: og/blog.png
layout: archive
title: "Blog"
permalink: /blog/
author_profile: true
---

## VLA From Scratch

A ten-part series that builds a Vision-Language-Action model one concept at a time: from a 3-layer CNN on a toy pushing task to a SmolVLA-style model (SigLIP vision, SmolLM2 language, a flow-matching action expert) trained on real robot data, LoRA fine-tuned, and run in real time. Every number is measured, and the failures are reported as plainly as the wins. Each part has runnable code, a Colab notebook and tests in [FanFeast/vla-from-scratch](https://github.com/FanFeast/vla-from-scratch).

{% assign series = site.posts | where: "series", "vla-from-scratch" | sort: "part" %}
<ol class="series-list" start="0">
{% for post in series %}
  <li>
    <a href="{{ post.url | relative_url }}">{{ post.title | remove_first: "VLA From Scratch, " | split: ": " | shift | join: ": " }}</a>
    <span class="series-list__result">{{ post.excerpt | strip_html | strip }}</span>
  </li>
{% endfor %}
</ol>

<style>
  .series-list { padding-left: 1.6em; }
  .series-list li { margin-bottom: 0.7em; }
  .series-list a { font-weight: bold; }
  .series-list__result { display: block; color: var(--global-text-color-light); font-size: 0.85em; }
</style>
