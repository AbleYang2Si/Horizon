---
layout: default
title: Netflix 全球与香港、韩国周榜
permalink: /weekly/
---

# Netflix 全球与香港、韩国电影及电视剧周榜

全球英语、非英语电影和电视剧，以及香港、韩国地区榜，每周一更新。

[返回每日日报]({{ '/' | relative_url }})

<ul>
{%- assign weekly_posts = site.pages | where: "weekly", true | sort: "date" | reverse -%}
{%- for page in weekly_posts %}
  <li><a href="{{ page.url | relative_url }}">{{ page.date | date: "%Y-%m-%d" }} Netflix 全球与香港、韩国周榜</a></li>
{%- else %}
  <li>暂无周报</li>
{%- endfor %}
</ul>
