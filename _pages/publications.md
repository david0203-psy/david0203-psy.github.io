---
layout: page
permalink: /publications/
title: Publications
description: Journal articles and book chapters, newest first.
nav: true
nav_order: 2
---

<!-- _pages/publications.md -->

<!-- Bibsearch Feature -->

{% include bib_search.liquid %}

<p class="role-legend">Badges mark Chul-Hyun Cho's authorship role (first, co-first, sole, corresponding, co-corresponding or co-author), checked against publisher full texts where available. · 배지는 조철현 교수의 저자 역할(제1·공동제1·단독·교신·공동교신·공동저자)입니다.</p>

<style>
.publications .cho-role { display: inline-block; font-style: normal; font-size: 0.72rem; font-weight: 600; line-height: 1.4;
  color: var(--global-theme-color); border: 1px solid var(--global-theme-color); border-radius: 3px; padding: 0 5px; margin-left: 4px; vertical-align: 1px; }
.publications .cho-role-co { color: var(--global-text-color-light); border-color: var(--global-text-color-light); font-weight: 500; }
.role-legend { font-size: 0.85rem; color: var(--global-text-color-light); }
</style>

<div class="publications">

{% bibliography %}

</div>
