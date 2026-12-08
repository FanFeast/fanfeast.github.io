---
layout: archive
title: "Industry Experience"
permalink: /industry-experience/
author_profile: true
---

{% comment %} Jobs live in _data/experience.yml; edit that file to add or change one. {% endcomment %}

<style>
  .xp { border-top: 1px solid var(--global-border-color); padding: 1.75rem 0 0.5rem; }
  .xp:first-of-type { border-top: 0; padding-top: 0.5rem; }

  .xp__head {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1.5rem;
    margin-bottom: 1rem;
  }
  .xp__company { margin: 0; font-size: 1.35em; }
  .xp__company a { color: inherit; text-decoration: none; }
  .xp__company a:hover { text-decoration: underline; }

  /* Every logo gets the same slot and is scaled to fit it, whatever its shape. */
  .xp__logo {
    flex: 0 0 auto;
    display: flex;
    align-items: center;
    justify-content: center;
    width: 160px;
    height: 64px;
    padding: 8px 12px;
    box-sizing: border-box;
    background: #fff; /* logos are made for white backgrounds, also in dark mode */
    border: 1px solid var(--global-border-color);
    border-radius: 10px;
  }
  .xp__logo img { max-width: 100%; max-height: 100%; object-fit: contain; }

  .xp__role { margin-top: 1.1rem; }
  .xp__head + .xp__role { margin-top: 0; }
  .xp__role-head {
    display: flex;
    flex-wrap: wrap;
    justify-content: space-between;
    align-items: baseline;
    column-gap: 1rem;
  }
  .xp__title { font-weight: bold; }
  .xp__dates { color: var(--global-text-color-light); font-size: 0.9em; white-space: nowrap; }
  .xp__stack { margin: 0.35rem 0 0; color: var(--global-text-color-light); font-size: 0.9em; }
  .xp__role ul { margin: 0.6rem 0 0; }
  .xp__role li { margin-bottom: 0.35rem; }
  .xp__role li p { margin: 0; }

  @media (max-width: 600px) {
    .xp__head { flex-direction: column-reverse; align-items: flex-start; gap: 0.75rem; }
    .xp__logo { width: 128px; height: 52px; }
    .xp__role ul { padding-left: 1.1rem; }
  }
</style>

{% for job in site.data.experience %}
<section class="xp">
  <div class="xp__head">
    <h2 class="xp__company"><a href="{{ job.url }}" target="_blank" rel="noopener">{{ job.company }}</a></h2>
    <div class="xp__logo"><img src="{{ job.logo | relative_url }}" alt="{{ job.company }} logo" loading="lazy"></div>
  </div>
  {% for role in job.roles %}
  <div class="xp__role">
    <div class="xp__role-head">
      <span class="xp__title">{{ role.title }}</span>
      <span class="xp__dates">{{ role.dates }}</span>
    </div>
    {% if role.stack %}<p class="xp__stack"><strong>Tech stack:</strong> {{ role.stack }}</p>{% endif %}
    <ul>
      {% for b in role.bullets %}<li>{{ b | markdownify | remove: '<p>' | remove: '</p>' | strip }}</li>
      {% endfor %}
    </ul>
  </div>
  {% endfor %}
</section>
{% endfor %}
