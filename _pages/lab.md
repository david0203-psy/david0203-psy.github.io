---
layout: page
permalink: /dcsp-lab/
title: DCSP Lab
description: Digital Convergence & Social Psychiatry Lab (DCSP Lab), Korea University
nav: true
nav_order: 3
---

{% assign lab = site.data.lab %}

<div class="lab-hero">
  <img src="{{ lab.emblem | relative_url }}" alt="{{ lab.name }} emblem" class="lab-emblem">
</div>

The **{{ lab.name }}** at Korea University studies where digital technology and psychiatry meet. We turn everyday data from smartphones, wearables, speech, EEG and sleep into digital biomarkers; use AI to predict and prevent relapse; and develop and clinically test digital therapeutics and immersive (VR and metaverse) interventions. We also study the social side of the digital age — how these technologies change mental health, clinical work and training, and how they can widen access to care.

## Research areas

<div class="lab-areas">
{% for a in lab.research_areas %}
  <div class="lab-area">
    <div class="lab-area-key">{{ a.keyword }}</div>
    <div class="lab-area-text">{{ a.text }}</div>
    {% if a.papers %}<ul class="lab-area-papers">{% for d in a.papers %}{% assign p = site.data.research_overview.papers[d] %}{% if p %}<li><a href="https://doi.org/{{ d }}">{{ p.title }}</a> <span class="lab-muted">— <em>{{ p.journal }}</em>, {{ p.year }}</span></li>{% endif %}{% endfor %}</ul>{% endif %}
  </div>
{% endfor %}
</div>

Current projects and funding are listed in the [CV]({{ '/cv/' | relative_url }}); all papers are on the [publications]({{ '/publications/' | relative_url }}) page.

## Members

{% assign groups = "pi|Principal Investigator,faculty|Faculty,staff|Researchers,student|Student Researchers,alumni|Alumni" | split: "," %}
{% for g in groups %}{% assign gk = g | split: "|" %}{% assign ms = lab.members | where: "group", gk[0] | where: "show", true %}{% if ms.size > 0 %}
<h4 class="lab-group">{{ gk[1] }}</h4>
<ul class="lab-members{% if gk[0] == 'alumni' %} lab-alumni{% endif %}">
{% for m in ms %}  <li><strong>{{ m.name }}</strong>{% if m.name_ko %} <span class="lab-muted">({{ m.name_ko }})</span>{% endif %} · {{ m.role }}{% if m.position != "" %}<br><span class="lab-muted">{{ m.position }}</span>{% endif %}</li>
{% endfor %}</ul>
{% endif %}{% endfor %}

We welcome researchers and students who want to work at the intersection of psychiatry, data science, and digital health. Please contact us by e-mail.

## Research at a glance

{% include research_overview.liquid mode="full" %}

{% include research_profile.liquid mode="full" %}

## Collaborators

Our partners include academic institutions, nonprofit organizations, and industry.

<div class="lab-collab">
  <div>
    <h4>Academic</h4>
    <ul>
    {% for c in lab.collaborators.academic %}<li>{{ c.name }} <span class="lab-muted">— {{ c.affiliation }}</span></li>{% endfor %}
    </ul>
  </div>
  <div>
    <h4>Industry</h4>
    <ul>
    {% for c in lab.collaborators.industry %}<li>{{ c }}</li>{% endfor %}
    </ul>
  </div>
</div>

## Contact

<p>
{% for line in lab.address %}{{ line }}<br>{% endfor %}
<a href="mailto:{{ lab.email }}">{{ lab.email }}</a> ·
<a href="{{ lab.social.facebook }}">Facebook</a> ·
<a href="{{ lab.social.instagram }}">Instagram</a>
</p>

{% include affiliations.liquid %}

<style>
.lab-hero { text-align: center; margin: 0.5rem 0 1.5rem; }
.lab-emblem { max-width: 420px; width: 100%; }
html[data-theme="dark"] .lab-emblem { background: #fff; border-radius: 8px; padding: 6px 10px; }
.lab-areas { display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 12px; margin: 0.5rem 0 1rem; }
.lab-area { border: 1px solid var(--global-divider-color); border-radius: 8px; padding: 12px 14px; border-top: 3px solid transparent;
            border-image: linear-gradient(90deg,#e53950,#f5841f,#f6c818,#8cc63f,#26b9c9,#4f6fd8,#9b4fc4) 1 0 0 0; }
.lab-area-key { font-weight: 600; margin-bottom: 4px; }
.lab-area-papers { margin: 8px 0 0; padding-left: 1rem; font-size: 0.82rem; }
.lab-area-papers li { margin-bottom: 4px; }
.lab-area-text, .lab-muted { color: var(--global-text-color-light); font-size: 0.92rem; }
.lab-members { list-style: none; padding-left: 0; }
.lab-members li { margin-bottom: 10px; }
.lab-group { font-size: 1rem; font-weight: 600; margin: 1rem 0 0.4rem; }
.lab-alumni li { margin-bottom: 4px; }
.lab-collab { display: grid; grid-template-columns: 2fr 1fr; gap: 24px; }
@media (max-width: 640px) { .lab-collab { grid-template-columns: 1fr; } }
</style>
