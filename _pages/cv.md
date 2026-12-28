---
layout: page
permalink: /cv/
title: CV
description: Curriculum vitae · 이력서
nav: true
nav_order: 5
---

<!-- 이 페이지의 본문(_includes/cv/*.html)과 PDF는 research-hub 저장소에서 자동으로 만들어집니다. 직접 고치지 마세요. -->

<div class="cv-switch">
  <a href="#en" class="cv-tab" data-lang="en">English</a>
  <a href="#ko" class="cv-tab" data-lang="ko">국문</a>
  <span class="cv-pdf">
    PDF: <a href="{{ '/assets/pdf/CV_Chul-Hyun_Cho_EN.pdf' | relative_url }}">English</a> ·
    <a href="{{ '/assets/pdf/CV_Chul-Hyun_Cho_KO.pdf' | relative_url }}">국문</a>
  </span>
</div>

<div id="cv-en" class="cv-lang">{% include cv/en.html %}</div>
<div id="cv-ko" class="cv-lang" lang="ko" style="display:none">{% include cv/ko.html %}</div>

<script>
  (function () {
    function show(lang) {
      document.getElementById("cv-en").style.display = lang === "ko" ? "none" : "";
      document.getElementById("cv-ko").style.display = lang === "ko" ? "" : "none";
      document.querySelectorAll(".cv-tab").forEach(function (a) { a.classList.toggle("active", a.dataset.lang === lang); });
    }
    function fromHash() { show(location.hash === "#ko" ? "ko" : "en"); }
    window.addEventListener("hashchange", fromHash);
    fromHash();
  })();
</script>

<style>
.cv-switch { display: flex; gap: 12px; align-items: center; margin-bottom: 1rem; flex-wrap: wrap; }
.cv-tab { padding: 4px 12px; border: 1px solid var(--global-divider-color); border-radius: 16px; }
.cv-tab.active { border-color: var(--global-theme-color); color: var(--global-theme-color); }
.cv-pdf { margin-left: auto; font-size: 0.9rem; }
.cv-body h2 { font-size: 1.25rem; margin-top: 1.8rem; padding-bottom: 4px; border-bottom: 1px solid var(--global-divider-color); }
.cv-body .row { display: grid; grid-template-columns: 9rem 1fr; gap: 12px; margin: 0 0 6px; }
.cv-body .row.nowhen { display: block; }
.cv-body .when { color: var(--global-text-color-light); font-size: 0.9rem; }
.cv-body .role { font-size: 0.78rem; color: var(--global-text-color-light); border: 1px solid var(--global-divider-color); border-radius: 3px; padding: 0 4px; }
.cv-body .au { display: inline-block; font-size: 0.74rem; font-weight: 600; border-radius: 3px; padding: 0 5px; margin-left: 3px; white-space: nowrap; }
.cv-body .au-first { background: var(--global-theme-color); color: #fff; border: 1px solid var(--global-theme-color); }
.cv-body .au-corr { color: var(--global-theme-color); border: 1px solid var(--global-theme-color); }
.cv-body .au-co { color: var(--global-text-color-light); border: 1px solid var(--global-text-color-light); font-weight: 500; }
.cv-body .auth-sum { color: var(--global-text-color-light); font-size: 0.85rem; margin: -0.2rem 0 0.5rem; }
.cv-body ol.pubs li { margin-bottom: 6px; }
.cv-body .count { color: var(--global-text-color-light); font-weight: 400; font-size: 0.95rem; }
.cv-stamp { color: var(--global-text-color-light); font-size: 0.85rem; margin-top: 2rem; }
@media (max-width: 640px) { .cv-body .row { grid-template-columns: 1fr; gap: 0; } }
</style>
