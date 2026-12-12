---
layout: archive
title: "Projects"
permalink: /projects/
author_profile: true
---

{% comment %}
  Every project shows as the same card. Each _projects/*.md sets in its front matter:
  kind, dates, teaser (a short 640x360 muted clip), poster (its first frame) and,
  optionally, links (label + url), which also show on the card.
{% endcomment %}

<style>
  .project-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 1.5rem;
    margin-top: 1rem;
  }
  .project-card {
    display: flex;
    flex-direction: column;
    border: 1px solid var(--global-border-color);
    border-radius: 10px;
    overflow: hidden;
    background: var(--global-bg-color);
    transition: box-shadow 0.2s, transform 0.2s;
  }
  .project-card:hover { box-shadow: 0 4px 16px rgba(0, 0, 0, 0.12); transform: translateY(-2px); }
  .project-card__media { display: block; aspect-ratio: 16 / 9; background: #000; }
  .project-card__media video { display: block; width: 100%; height: 100%; object-fit: cover; }
  .project-card__body { display: flex; flex-direction: column; flex: 1; padding: 0.9rem 1rem 1rem; }
  .project-card__title { margin: 0 0 0.35rem; font-size: 1.05em; line-height: 1.3; }
  .project-card__title a { color: inherit; text-decoration: none; }
  .project-card__title a:hover { text-decoration: underline; }
  .project-card__meta { margin: 0; color: var(--global-text-color-light); font-size: 0.8em; }
  .project-card__links { display: flex; flex-wrap: wrap; gap: 0.25rem 1rem; margin-top: auto; padding-top: 0.75rem; font-size: 0.85em; }
</style>

<div class="project-grid">
{% for project in site.projects reversed %}
  <article class="project-card">
    <a class="project-card__media" href="{{ project.url | relative_url }}" aria-label="{{ project.title }}">
      <video src="{{ project.teaser | relative_url }}" poster="{{ project.poster | relative_url }}" autoplay loop muted playsinline preload="metadata"></video>
    </a>
    <div class="project-card__body">
      <h2 class="project-card__title"><a href="{{ project.url | relative_url }}">{{ project.title }}</a></h2>
      <p class="project-card__meta">{{ project.kind }} · {{ project.dates }}</p>
      <div class="project-card__links">
        <a href="{{ project.url | relative_url }}">Read more</a>
        {% for link in project.links %}<a href="{{ link.url }}" target="_blank" rel="noopener">{{ link.label }} ↗</a>
        {% endfor %}
      </div>
    </div>
  </article>
{% endfor %}
</div>
