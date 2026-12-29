---
layout: default
title: Netflix 电影与电视剧周榜
permalink: /weekly/
---

# Netflix 电影与电视剧周榜

美国、香港、韩国电影与电视剧 Top 10，每周一更新。

[返回每日日报]({{ '/' | relative_url }})

<ul>
{%- assign weekly_posts = site.pages | where: "weekly", true | sort: "date" | reverse -%}
{%- for page in weekly_posts %}
  <li><a href="{{ page.url | relative_url }}">{{ page.date | date: "%Y-%m-%d" }} Netflix 电影与电视剧周榜</a></li>
{%- else %}
  <li>暂无周报</li>
{%- endfor %}
</ul>
