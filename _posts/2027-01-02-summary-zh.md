---
layout: default
title: "Horizon Summary: 2027-01-02 (ZH)"
date: 2027-01-02
lang: "zh"
---

{% raw %}
> 从 66 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [nv-uefi-unlocker：UEFI 预驱动解锁 NVIDIA GPU](#item-tech-news-1) ⭐️ 8.0/10
2. [英伟达开源 SkillEvaluator：多层级评估智能体技能与插件](#item-tech-news-2) ⭐️ 7.0/10
3. [微软 TRELLIS.3 3D 生成模型页面亮相，权重尚未发布](#item-tech-news-3) ⭐️ 7.0/10
4. [Anthropic 承认误将 Claude 聊天标题与位置数据发给 Sift](#item-tech-news-4) ⭐️ 7.0/10

**财经新闻**
1. [比亚迪 2026 年销量 460.6 万辆创新高，海外销量 185.3 万辆](#item-finance-news-1) ⭐️ 7.0/10

**体育**
1. [安东尼·戴维斯加盟勇士，德雷蒙德·格林转投奇才](#item-sports-news-1) ⭐️ 8.0/10
2. [猛虎加时胜乌鸦锁定 NFL 季后赛席位](#item-sports-news-2) ⭐️ 8.0/10
3. [利特勒晋级世界飞镖锦标赛四强，半决赛将对阵汉弗莱斯](#item-sports-news-3) ⭐️ 7.0/10
4. [巴西前锋阿图尔·萨莱斯因训练中头部受伤去世，年仅 24 岁](#item-sports-news-4) ⭐️ 7.0/10
5. [MVP 裁减数百选手并弃用 PFL 品牌](#item-sports-news-5) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [nv-uefi-unlocker：UEFI 预驱动解锁 NVIDIA GPU](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

GitHub 每日趋势榜上的开源项目 physicsdolphin/nv-uefi-unlocker 提供一款用 Rust 编写的 UEFI 预驱动工具，面向 Windows、Linux、Hackintosh 及其他可 EFI 启动的系统，用于解锁 NVIDIA 显卡的 SS、ReBAR、GPC/TPC 等功能。项目描述将其机制概括为“SEC2 scrubber → FWSEC/WPR2 → 签名 Booter → 通用任意 PLM 攻击 falcgen-payload”的多阶段链条，并称已在大多数 RTX 20/30/40 与 GTX 16 系列显卡上验证；这些兼容性说法来自项目自述，现有材料没有提供独立测试结果。

github · physicsdolphin · 1月2日 00:30

**「背景」** 这里的 ReBAR（Resizable BAR）是让 CPU 访问更大 GPU 显存窗口的机制，GPC/TPC 则对应 NVIDIA GPU 的图形处理簇和纹理处理簇；相关资源配置通常在操作系统启动前的 GPU 初始化阶段确定。UEFI 预驱动组件在这一更早阶段执行，须接入 EFI 启动链，而不是作为操作系统内的普通显卡驱动运行。

**「影响」** 项目定位为操作系统驱动加载前的设置，因此目标上可在同一台机器的 Windows、Linux 和 Hackintosh 等 EFI 启动系统间共用，而不依赖某一系统的显卡驱动。实际使用前应确认显卡属于项目声称支持的 RTX 20/30/40 或 GTX 16 系列，并按项目提供的 FAQ 文档核对条件。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/physicsdolphin/nv-uefi-unlocker/blob/main/docs/faq.en.md">nv- uefi - unlocker /docs/faq.en.md at main...</a></li>

</ul>
</details>

**标签**: `#UEFI firmware`, `#NVIDIA GPUs`, `#hardware unlocking`, `#firmware security`, `#Rust`

---

<a id="item-tech-news-2"></a>
### [英伟达开源 SkillEvaluator：多层级评估智能体技能与插件](https://github.com/NVIDIA/SkillEvaluator) ⭐️ 7.0/10

NVIDIA 在 GitHub 发布了用 Python 编写的 SkillEvaluator，面向需要评估 AI 智能体技能与插件的开发者。该框架提供质量门禁、安全扫描、harness 兼容性检查、语义重叠检测、合成评测数据集生成，以及衡量技能如何影响智能体行为的实机评估，并附带可将各项检查接入任意仓库的可复用 CI 模板。GitHub 日趋势信息显示该仓库受到关注（总计 5,867 星、当日新增 177 星），但现有材料未提供独立采用情况或实际评估效果数据。

github · NVIDIA · 1月2日 00:30

**「背景」** 根据 NVIDIA 的说明，SkillEvaluator 评估技能时先做质量检查，再比较启用与不启用该技能的任务运行结果，以衡量技能对任务表现的影响。NVIDIA 文档中心将其描述为从智能体技能开始的开源多层级框架，包含确定性质量门禁、语义重叠检测、合成评估数据集生成和实机智能体评估。

**「影响」** 对维护智能体技能或插件仓库的团队，SkillEvaluator 的 CI 模板可在合并前自动运行质量与安全检查，从而不必为每个仓库自行维护评估代码；不过，要确认技能确实改善任务结果，仍需在自身任务上对照启用与不启用技能的真实运行。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/NVIDIA/SkillEvaluator">NVIDIA / SkillEvaluator : Multi-tier framework for evaluating AI agent ...</a></li>
<li><a href="https://github.com/NVIDIA/SkillEvaluator/blob/main/README.md">SkillEvaluator /README.md at main · NVIDIA / SkillEvaluator · GitHub</a></li>
<li><a href="https://docs.nvidia.com/skills/skillevaluator">SkillEvaluator - NVIDIA Documentation Hub</a></li>
<li><a href="https://developer.nvidia.com/blog/evaluating-ai-agent-skill-performance-with-nvidia-skillevaluator/">Evaluating AI Agent Skill Performance with NVIDIA SkillEvaluator</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#evaluation framework`, `#security scanning`, `#CI/CD`, `#Python`

---

<a id="item-tech-news-3"></a>
### [微软 TRELLIS.3 3D 生成模型页面亮相，权重尚未发布](https://microsoft.github.io/TRELLIS.3/) ⭐️ 7.0/10

微软上线了 TRELLIS.3 的项目页面，将其呈现为新一代 3D 生成模型；但目前没有公开模型权重，因此这更像是一则公告和展示，而不是可直接复现的发布。对于已经用 TRELLIS 2 搭建游戏皮肤、角色绑定或动画流程的开发者，现阶段尚无法下载新模型进行本地测试或生产集成。其实际能力、性能与版本兼容性仍要等权重开放后才能确认。

hackernews · lasajar · 1月1日 17:06 · [社区讨论](https://news.ycombinator.com/item?id=51148915)

**「背景」** TRELLIS 系列早期基于结构化 3D 潜变量（SLAT），在文本或图像条件下采用两阶段流程：先生成稀疏结构，再为其中非空单元格生成潜向量 \[tool-2-2\]。TRELLIS.2 则先把网格转换为 O-Voxel，再由稀疏压缩 VAE 编码为紧凑的结构化潜空间 \[tool-2-1\]。这一表示与流程的演变，是理解 TRELLIS.3 页面所宣称变化的基线。

**「影响」** 第三方项目 TRELLIS-Studio 已经把 TRELLIS 2 用于游戏资产、角色部件，并支持向选定绑定追加已保存的动作 \[tool-3-2\]；在 TRELLIS.3 权重缺失期间，依赖这一路线的工作流无法直接切换到新版本，需等待权重及配套工具才能评估替换。

**「社区讨论」** 有开发者报告，他用 TRELLIS 2 为游戏生成可自定义皮肤：流程是先由图像生成，再经 TRELLIS 2 重建，随后制作约 45 段不同动画的视频并据此做骨骼映射；他称该方法可适配不同身体结构，但同时指出 TRELLIS.3 目前没有权重。另一位开发者则提醒，这类 3D 生成模型远看尚可，若没有良好工作流，结果常偏离目标或面数过高，难以直接作为游戏就绪资产，并分享了自己的低面数混合工作流。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://microsoft.github.io/TRELLIS.2/">TRELLIS . 2 : Native and Compact Structured Latents for 3 D Generation</a></li>
<li><a href="https://microsoft.github.io/TRELLIS/">TRELLIS: Structured 3D Latents for Scalable and Versatile 3D ...</a></li>
<li><a href="https://github.com/yoslo59/TRELLIS-Studio">GitHub - yoslo59/ TRELLIS -Studio: Local 3 D asset studio powered by...</a></li>

</ul>
</details>

**标签**: `#3D generation`, `#generative AI`, `#open source models`, `#computer graphics`, `#game development`

---

<a id="item-tech-news-4"></a>
### [Anthropic 承认误将 Claude 聊天标题与位置数据发给 Sift](https://telegram.me/zaihuapd/46140) ⭐️ 7.0/10

Anthropic 更新官方支持页面，承认无意中把用户的聊天、项目和 Artifacts 标题发送给反欺诈供应商 Sift，并在部分情况下共享了移动设备位置数据；公司称“Sift 不需要这些数据，我们本不应发送”，目前正修复问题并协调 Sift 删除相关数据。受影响范围包括 Claude 网页版和桌面版（2024 年 6 月至 2026 年 12 月）以及 Claude Code 等，Claude API 等入口未涉及；移动端用户被要求升级到 1.260709 或更高版本。Sift 表示不会用这些标题训练模型。Anthropic 首席技术官 Rahul Patil 就过去一周披露的两起隐私事件公开道歉，承认在用户隐私保护、反欺诈系统及及时通报方面存在失误，并承诺发布隐私工作原则、全面审查所有供应商合作并公布结果、删除不必要数据、透明披露数据收集范围，以及增加人员和基础设施投入。

telegram · zaihuapd · 1月1日 03:23

**「背景」** Anthropic 通过外部供应商 Sift 检测虚假账户和欺诈行为。The Hacker News 报道指出，被发送的聊天标题可能暴露提示词原文，但 Anthropic 强调完整对话没有被共享。

**「影响」** Tom's Hardware 报道称，Anthropic 在近期的 Claude Desktop 更新中才阻止向 Sift 发送明文聊天标题；此前遥测通过一个隐蔽子域发送，包含硬件细节、时间戳和聊天 URL，企业客户也没有豁免。对标题中含敏感信息的用户而言，这意味着需要检查相关会话并关注数据删除进度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thehackernews.com/2027/01/anthropic-admits-sharing-claude-chat.html">Anthropic Admits Sharing Claude Chat Titles With Fraud Detection...</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to third-party tracker Sift ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#Anthropic`, `#data-sharing-incident`, `#AI-industry`, `#anti-fraud`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [比亚迪 2026 年销量 460.6 万辆创新高，海外销量 185.3 万辆](https://telegram.me/zaihuapd/46147) ⭐️ 7.0/10

比亚迪 1 月 1 日公布，2026 年累计销量 4,605,774 辆，同比增长 0.073%，创历史新高；其中乘用车及皮卡海外销量 1,852,552 辆，同比增长 76.5%，首次突破 180 万辆。

telegram · zaihuapd · 1月1日 11:44

**「背景」** 据行业媒体报道，比亚迪在 2026 年 1 月最初设定的海外销量目标是 130 万辆，较 2025 年的约 104 万辆增长约 25%，后来该公司将目标上调至 180 万辆。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.autonext.co/news/byd-2026-sales-flat-overseas-growth">BYD stood still in 2026, but beat its overseas goal by 42%</a></li>

</ul>
</details>

**标签**: `#BYD`, `#electric vehicles`, `#China`, `#automotive exports`, `#company sales`

---

## 体育

<a id="item-sports-news-1"></a>
### [安东尼·戴维斯加盟勇士，德雷蒙德·格林转投奇才](https://www.bbc.co.uk/sport/basketball/articles/cwz00d4850kmo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

据 BBC 体育 2027 年 1 月 1 日报道，十次入选 NBA 全明星的安东尼·戴维斯从华盛顿奇才转投金州勇士，四届 NBA 总冠军德雷蒙德·格林则作为交易的一部分前往奇才。这笔交易涉及两名知名球员，将改变勇士和奇才两队的阵容构成。

rss · BBC Sport · 1月1日 09:32

**「交易背景」** 据 Bleacher Report 报道，奇才曾在 2026 年 2 月交易截止日前从达拉斯独行侠换来戴维斯，但他因左手韧带损伤未代表奇才出战任何一场比赛，奇才该赛季以 17 胜 65 负的联盟最差战绩收官。ESPN 指出，戴维斯 2025 年曾被交易换取卢卡·东契奇，其交易回报几经起伏。

**「后续影响」** 据 NBA.com 和《纽约邮报》报道，奇才在这笔交易中还得到克里斯塔普斯·波尔津吉斯、摩西·穆迪以及一个不受保护的 2032 年首轮签。ESPN 援引联盟消息人士称，奇才在 2 月 11 日交易截止日前就送走戴维斯，此前已与数支球队讨论过方案，相关谈判在过去 24 小时内升温。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.espn.com/nba/story/_/id/50911348/nba-trade-grades-warriors-wizards-davis-green-porzingis">NBA trade grades: Davis to Warriors , Green to Wizards - ESPN</a></li>
<li><a href="https://bleacherreport.com/articles/25412461-anthony-davis-traded-draymond-green-warriors-wizards-full-deal-revealed-nba-rumors">Anthony Davis Traded for Draymond Green , Warriors &amp; Wizards ...</a></li>
<li><a href="https://www.espn.com/nba/story/_/id/50911589/warriors-wizards-trade-questions-anthony-davis-draymond">Anthony Davis traded from Wizards to Warriors : Big questions - ESPN</a></li>
<li><a href="https://nypost.com/2026/12/29/sports/warriors-get-anthony-davis-dump-draymond-green-in-blockbuster-nba-trade/">Warriors get Anthony Davis , dump Draymond Green in blockbuster...</a></li>
<li><a href="https://www.nba.com/news/reports-wizards-trade-anthony-davis-to-warriors">Wizards deal All-Star big man Anthony Davis to Warriors | NBA.com</a></li>

</ul>
</details>

**标签**: `#NBA`, `#Golden State Warriors`, `#Washington Wizards`, `#Anthony Davis`, `#Draymond Green`

---

<a id="item-sports-news-2"></a>
### [猛虎加时胜乌鸦锁定 NFL 季后赛席位](https://www.bbc.co.uk/sport/american-football/articles/cqwyynl9z030o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

辛辛那提猛虎在 NFL 比赛中加时击败巴尔的摩乌鸦，锁定季后赛席位。在乔·伯罗的带动下，猛虎取得这场关键胜利。

rss · BBC Sport · 1月1日 09:36

**「背景」** 两队同属美联北区，这场直接交锋关系到分区冠军归属。据 BBC 报道，猛虎以 37-30 取胜，伯罗传出 410 码并取得 4 次达阵；NFL.com 称这场胜利让辛辛那提夺得美联北区冠军。

**「后续」** 锁定美联北区冠军后，猛虎已确保 2027 年 NFL 季后赛席位。第 17 周的其他赛果还将决定其余季后赛席位和种子排位。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/sport/american-football/articles/cqwyynl9z030o">NFL: Cincinnati Bengals beat Baltimore Ravens in overtime to claim...</a></li>
<li><a href="https://www.nfl.com/news/bengals-clinch-afc-north-title-win-ravens">Bengals clinch AFC North title with win over Ravens ... | NFL.com</a></li>
<li><a href="https://www.bengals.com/news/cincinnati-bengals-win-clinch-2026-afc-north-title">Bengals Clinch AFC North</a></li>
<li><a href="https://www.profootballnetwork.com/nfl-hq/playoff-scenarios">NFL Playoff Scenarios Week 17: Who Can Clinch and Who&#x27;s Out</a></li>

</ul>
</details>

**标签**: `#NFL`, `#Cincinnati Bengals`, `#Baltimore Ravens`, `#Joe Burrow`, `#NFL playoffs`

---

<a id="item-sports-news-3"></a>
### [利特勒晋级世界飞镖锦标赛四强，半决赛将对阵汉弗莱斯](https://www.bbc.co.uk/sport/darts/articles/cqdjj9g7pgg3o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 BBC 体育 2027 年 1 月 2 日报道，卢克·利特勒在世界飞镖锦标赛中击败罗布·克罗斯，晋级半决赛。他将在四强战中对阵卢克·汉弗莱斯；另一场半决赛则由罗斯·史密斯对阵瑞安·乔伊斯。至此，本届赛事的半决赛对阵全部确定。

rss · BBC Sport · 1月2日 00:03

**「背景」** 世界飞镖锦标赛是飞镖项目的顶级赛事，半决赛的胜者将进入决赛，因此这一轮结果将直接决定利特勒、汉弗莱斯、史密斯和乔伊斯中谁能进入决赛。

**「后续」** 利特勒与汉弗莱斯、史密斯与乔伊斯的两场半决赛将决定决赛对阵。据报道，具体的比赛时间和场地安排尚未给出。

**标签**: `#Darts`, `#World Darts Championship`, `#Luke Littler`, `#Luke Humphries`, `#Rob Cross`

---

<a id="item-sports-news-4"></a>
### [巴西前锋阿图尔·萨莱斯因训练中头部受伤去世，年仅 24 岁](https://www.bbc.co.uk/sport/football/articles/cwm223yggr3no?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

巴西足球前锋阿图尔·萨莱斯（Arthur Sales）去世，年仅 24 岁。BBC 体育报道称，他上月在一次训练中遭遇严重头部受伤，随后死亡。报道未披露其所属俱乐部、受伤的具体日期或其他细节。

rss · BBC Sport · 1月1日 19:08

**标签**: `#football`, `#Brazil`, `#Arthur Sales`, `#head injury`, `#player death`

---

<a id="item-sports-news-5"></a>
### [MVP 裁减数百选手并弃用 PFL 品牌](https://www.bbc.co.uk/sport/mixed-martial-arts/articles/cw622vrdng14o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

综合格斗推广公司 Most Valuable Promotions（MVP）在弃用 PFL 品牌后重塑阵容，正在释放数百名选手。报道称，MVP 以“重塑阵容”为由推进这一人员调整。

rss · BBC Sport · 1月1日 10:53

**「背景」** MVP 成立于 2021 年，由拳击手杰克·保罗（Jake Paul）及其顾问纳基萨·比达里安（Nakisa Bidarian）创办，业务涵盖拳击和综合格斗推广。该组织在 7 月与 PFL 完成合并，此后决定不再保留 PFL 品牌。

**「后续」** 根据合并后的安排，MVP 将从 2027 年起以单一品牌运营拳击和 MMA 业务。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Most_Valuable_Promotions">Most Valuable Promotions - Wikipedia</a></li>
<li><a href="https://www.bbc.com/sport/mixed-martial-arts/articles/cw622vrdng14o">MVP release &#x27; hundreds &#x27; of fighters , including AJ McKee... - BBC Sport</a></li>
<li><a href="https://betimate.com/en/news/mma-news/mvp-pfl-fighter-release-brand-unification-2027-3068990">MVP releases hundreds of fighters ahead of 2027 brand unification</a></li>

</ul>
</details>

**标签**: `#MMA`, `#Most Valuable Promotions`, `#PFL`, `#roster moves`, `#combat sports`

---
{% endraw %}
