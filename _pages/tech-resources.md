---
title: "Resources"
permalink: /resources/
layout: editorial-page
nav_section: Resources
kicker: 02 / Curated references
description: Recent reading, useful learning materials, and technical resources worth revisiting.
---

<section class="section" aria-labelledby="recent-reading">
  <div class="section-heading">
    <div class="section-identity"><h2 id="recent-reading">Recent Reading<span class="period">.</span></h2></div>
    <a class="text-link" href="{{ '/resources/reading/' | relative_url }}">View all reading ↗</a>
  </div>
  {% assign reading_items = site.data.recent_reading | sort: 'read_date' | reverse %}
  {% include reading-list.html items=reading_items limit=5 %}
</section>

<section class="section" aria-labelledby="curated-resources">
  <div class="section-heading"><div class="section-identity"><h2 id="curated-resources">Curated Resources<span class="period">.</span></h2></div></div>
  <div class="prose">
    <p>这里整理我常用和长期关注的技术资源，持续更新。</p>
    <h3>Development &amp; tools</h3>
    <ul><li><a href="https://www.dbkuaizi.com/archives/465.html">Docker 极简入门笔记 — 两双筷子</a></li></ul>
  </div>
</section>
