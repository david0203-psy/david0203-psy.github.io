---
layout: about
title: Home
permalink: /
subtitle: Psychiatrist · Professor, Korea University College of Medicine · Director, Smart Healthcare Research Group

profile:
  align: right
  image: prof_pic.jpg
  image_circular: false
  more_info: >
    <p>Department of Psychiatry</p>
    <p>Korea University Anam Hospital</p>
    <p>Seoul, Republic of Korea</p>

selected_papers: false # 대표 논문을 papers.bib에서 selected = {true}로 표시한 뒤 true로
social: true

announcements:
  enabled: false # 소식은 본문의 home_news.liquid에서 표시

latest_posts:
  enabled: false
---

I am a psychiatrist and professor at **Korea University College of Medicine** and **Korea University Anam Hospital**, with joint appointments in the Departments of Psychiatry, Biomedical Informatics, and Medical Education. I direct the **Smart Healthcare Research Group** at Anam Hospital and lead the [DCSP Lab]({{ '/dcsp-lab/' | relative_url }}) (Digital Convergence & Social Psychiatry Lab).

My research asks how the data people generate every day — from phones, wearables, speech and sleep — can make psychiatric care earlier, more precise and more accessible, and how to turn those signals into tools that patients and clinicians can actually use.

- **Digital phenotyping & digital biomarkers** — smartphone, wearable, speech and EEG-lifelog signals that detect and forecast depression, anxiety, panic, insomnia, ADHD and sleep apnea; multimodal deep-phenotyping cohorts and open datasets
- **Sleep, circadian rhythms & chronobiology** — circadian phase and rhythm stability in mood disorders, light at night, sleep-health measurement, and neuromodulation and sound-based approaches to insomnia
- **AI for mental health care** — interpretable machine and deep learning for early warning, and the safe use of large language models and chatbots in psychiatric practice
- **Digital therapeutics & immersive interventions** — clinical development of digital therapeutics for panic disorder, insomnia and mood-episode prevention; VR exposure therapy; avatar- and metaverse-based psychotherapy; neurofeedback
- **Mood, anxiety & suicide across populations** — early-onset mood disorder cohorts, suicide risk, occupational mental health and nationwide population data
- **Medical education** — interprofessional education and AI in clinical training

### Research at a glance

{% include research_overview.liquid mode="kpi" %}

<p class="see-more"><a href="{{ '/dcsp-lab/' | relative_url }}#research-at-a-glance">See the full overview — themes, journals, collaborations and most cited papers</a></p>

### News

{% include home_news.liquid limit=4 %}

### Service

I serve on the editorial boards of *BMC Psychiatry* and the *Journal of the Korean Medical Association*, and advise the Ministry of Food and Drug Safety and the Ministry of Health and Welfare on digital therapeutics and digital health.

[한국어 소개]({{ '/ko/' | relative_url }}) · [CV]({{ '/cv/' | relative_url }})

{% include affiliations.liquid %}
