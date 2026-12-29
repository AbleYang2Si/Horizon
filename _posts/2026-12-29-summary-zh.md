---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 74 条内容中筛选出 21 条重要资讯。

---

**科技新闻**
1. [Ansible Galaxy 官方注册表被曝遭入侵](#item-tech-news-1) ⭐️ 8.0/10
2. [OpenSSH 10.7 发布：大量安全修复与密码学初步回应](#item-tech-news-2) ⭐️ 8.0/10
3. [agent-sprite-forge：智能体技能生成可玩 2D 游戏](#item-tech-news-3) ⭐️ 7.0/10
4. [莫里斯蠕虫原始源代码在 38 年后被找回](#item-tech-news-4) ⭐️ 7.0/10
5. [Umber-Finch-check 核查 Claude Desktop 隐藏设备检查](#item-tech-news-5) ⭐️ 7.0/10
6. [40C3：Starlink 用户终端安全研究与快速加固](#item-tech-news-6) ⭐️ 7.0/10
7. [Linux man-pages 因缺乏资金停止维护](#item-tech-news-7) ⭐️ 7.0/10
8. [宇树开源 Dex5-S 转笔与视觉遥操作技能](#item-tech-news-8) ⭐️ 7.0/10
9. [Cacti 严重漏洞：特定 nginx 配置可免登录创建管理员](#item-tech-news-9) ⭐️ 7.0/10
10. [OpenAI 称 Codex Cloud 可在 iPhone 上构建并预览 iOS 应用](#item-tech-news-10) ⭐️ 7.0/10
11. [摩尔线程发布夸娥 3.0 十万卡集群](#item-tech-news-11) ⭐️ 7.0/10

**科技博客**
1. [MAGI-2 的 vLLM-Omni 首日支持](#item-tech-blog-1) ⭐️ 8.0/10
2. [vime v0.4.0：跨硬件的 RL 训练加速与可靠性](#item-tech-blog-2) ⭐️ 7.0/10

**财经新闻**
1. [首部《人工智能法（草案）》初次提请全国人大常委会审议](#item-finance-news-1) ⭐️ 9.0/10

**体育**
1. [凯杰尔查马拉松首秀破二，慢 11 秒落后首位破二者](#item-sports-news-1) ⭐️ 8.0/10
2. [33-1 冷门 Fishery Lane 胜出威尔士国家大赛](#item-sports-news-2) ⭐️ 8.0/10
3. [二号种子范芬遭逆转，止步 PDC 世界锦标赛](#item-sports-news-3) ⭐️ 7.0/10
4. [法拉利接触霍纳，商讨领队空缺](#item-sports-news-4) ⭐️ 7.0/10
5. [贝丁厄姆 182 分助南非掌控第二场测试赛](#item-sports-news-5) ⭐️ 7.0/10
6. [杰克·保罗被杜姆贝 KO 后考虑退役](#item-sports-news-6) ⭐️ 7.0/10
7. [Final Demand 赢得萨维尔 Chase，颠覆赛前预期](#item-sports-news-7) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Ansible Galaxy 官方注册表被曝遭入侵](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

Ansible 官方 Galaxy 注册表被曝遭到入侵；Hacker News 上的帖子链接至 Lava Security 的博客，分析称这让通过下载 collection 和 role 使用该注册表的团队面临供应链安全风险。由于提供的源内容为空，帖子和分析摘要均未给出攻击机制、受影响版本或修复措施，相关说法目前仍停留在单一博客披露层面。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是 Ansible 的官方内容注册表，团队从中获取 collection 和 role，并在自动化任务中运行其中的代码。Lava Security 的博客称，其于 2026 年 12 月 26 日发现攻击者利用一个零日漏洞入侵了 Galaxy 的生产基础设施。这些说法来自安全厂商的披露，提供的材料中没有 Ansible 官方确认。

**「影响」** Lava 的博客称，该入侵使攻击者可能通过受信任 collection 的恶意更新发动软件供应链攻击；对已从 Galaxy 下载 collection 或 role 的团队而言，这意味着需要在官方确认前核对已安装内容的来源与完整性，并审查自动拉取更新的流程。

**「社区讨论」** 评论中最实用的是 andreashaerter 提供的核查线索：其称原评论中的命令因不明原因失效，已在 Ansible 论坛重新发布如何列出已安装 collection 和 role 的版本、路径、来源和日期，并引述称自 12 月 7 日以来通过直接、镜像或缓存下载过 Galaxy collection 的组织应验证完整性。多位评论者则把这起事件放在更广泛的供应链风险下讨论：frostbyte64 认为包管理器仓库当前风险最高，bognition 担心 AI 让攻击者绕过既有防护，devsda 则考虑用 VPN 和减少暴露面来收紧自托管服务。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>

</ul>
</details>

**标签**: `#supply-chain security`, `#Ansible`, `#security breach`, `#open source`, `#package registry`

---

<a id="item-tech-news-2"></a>
### [OpenSSH 10.7 发布：大量安全修复与密码学初步回应](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已面向 SSH 服务端和客户端部署者发布；项目称其包含“前所未有数量”的缺陷修复，其中部分具有安全影响，而且从 10.6 到 10.7 的约 2.5 个月内提交的改动量已超过 2025 年全年。该版本也是对经典密码学不确定性上升的首次回应，重点关注有限域密码学和 256 位素数域椭圆曲线密码学。所给发布说明摘录在说明具体重点处截断，因此无法从现有材料确认这一回应的具体算法或默认配置变化。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 10.7 接续 10.6 系列；据 Atlasum 的报道，10.6p2 于 11 月 5 日作为紧急安全缓解版本发布，用于修复 musl 环境下可让远程攻击者无需密码登录的密码认证绕过问题。Phoronix 还报道，10.7 是在大量由 AI 模型发现或借助 AI 提交的安全漏洞报告之后推出的，OpenSSH 团队预计近期至少还会有更多版本发布。

**「影响」** 运维团队需要将 10.7 作为安全相关更新尽快评估部署，并预期更密集的发布节奏：Phoronix 报道，AI 相关的漏洞报告激增已促使 OpenSSH 团队预计近期至少还会有更多版本。该版本作为对经典密码学不确定性的首次回应，若涉及算法或策略调整，现有客户端和自动化配置需要在全面上线前进行兼容性测试。

**「社区讨论」** 有评论者表示，OpenSSH 终于要在 SSH 层放弃压缩，并对此表示支持，认为这更符合关注点分离原则，也有助于规避密码学风险；另有评论者询问，在重新采用 ECDSA 的背景下是否仍需防范 nonce 重用，以及虚拟机是否应配置 virtio-rng 等并不直观的熵源运维要求。还有评论者希望获得一个只保留现代密码学与认证协议、放弃向后兼容的精简 OpenSSH 版本，以缩小暴露面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openssh.org/txt/release-10.7">openssh .org/txt/ release - 10 . 7</a></li>
<li><a href="https://www.phoronix.com/news/OpenSSH-10.7-Released">OpenSSH 10 . 7 Released , More Frequent Releases ... - Phoronix</a></li>
<li><a href="https://atlasum.net/blog/openssh-10-6p2-musl-password-bypass">OpenSSH &#x27;s November 2026 Password Authentication Bypass on musl...</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#security`, `#cryptography`, `#open source`

---

<a id="item-tech-news-3"></a>
### [agent-sprite-forge：智能体技能生成可玩 2D 游戏](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 7.0/10

开源 Python 项目 0x0funky/agent-sprite-forge 登上 GitHub 每日趋势榜。项目说明称，该项目可用 agent skills 把请求转为角色、动作、地图等 2D 游戏美术，并把范围扩展到可在浏览器中游玩的完整游戏。仓库元数据显示，它已有 11,243 颗星，单日新增 1,492 颗，表明 AI 智能体和 2D 游戏开发实践者正快速关注该项目。不过，现有材料只给出项目简介和热度数据，未提供安装方法、依赖、兼容环境、生成质量或许可证等技术细节，相关能力应视为项目方描述，而非已独立验证的结果。

github · 0x0funky · 12月29日 04:30

**「背景」** 该项目把 2D 美术生成流程封装为可供 AI 编程代理调用的 agent skills。搜索结果显示，项目标签涉及 Claude Code、Codex、Gemini 等环境（tool-2-1）。它此前已获得关注：Ai Lately 在 2026 年 11 月 7 日的收录中记录该仓库有 5,361 颗星，并把功能概括为依据文字描述绘制精灵图和动画帧（tool-2-3）。本次趋势榜中的简介则将范围扩展到地图和可在浏览器游玩的完整游戏，总星数也增至 11,243。

**「影响」** 对希望把生成式 2D 美术接入工作流的开发者而言，按项目描述，它提供了一条从文字请求到精灵、地图乃至浏览器可玩游戏的路径；但在生产使用前，仍需核实许可证、依赖、与所用智能体环境的兼容性和输出质量，现有材料未给出这些信息。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/0x0funky/agent-sprite-forge">GitHub - 0 x 0 funky / agent - sprite - forge : Agent skills that turn...</a></li>
<li><a href="https://ailately.com/skills/agent-sprite-forge">agent - sprite - forge : an AI skill with 5,361 GitHub stars</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#generative game art`, `#2D game development`, `#open source`, `#Python`

---

<a id="item-tech-news-4"></a>
### [莫里斯蠕虫原始源代码在 38 年后被找回](https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm) ⭐️ 7.0/10

Stratosphere IPS 的一篇调查文章称，莫里斯蠕虫的原始源代码在 1988 年事件发生 38 年后被找回，并记述了寻找经过。评论中引用的文章段落说，作者列出了 30 多名与当年蠕虫分析有关的人并逐一联系，结论是这段历史被讲错了 38 年。一位评论者贴出 Internet Archive 上的“Morris Worm source code release”链接，称之为实际源代码；但档案来自谁、作者为何“无权”披露，以及是否联系过罗伯特·莫里斯，现有材料都没有回答。由于未提供文章正文，源代码的鉴定与获取过程仍需查证。

hackernews · WaluigiBSOD · 12月28日 22:13 · [社区讨论](https://news.ycombinator.com/item?id=51095312)

**「背景」** 莫里斯蠕虫是 1988 年 11 月 2 日出现的自我复制程序，影响了运行 4.2 和 4.3 Berkeley UNIX 的 VAX 计算机与 SUN-3 工作站。该博客文章将这次工作描述为一场寻访：作者从“设想某处仍有人保存着它”出发，最终找到的是人、脆弱的过去，以及一个被讲了 38 年的错误故事。

**「影响」** 对研究这段历史的人而言，找回的源代码提供了核对依据：该文章称，此前关于莫里斯蠕虫的认知都来自反编译版本，而其中一个反编译版本无法运行。这使既有技术叙述能够对照原始实现来检验。

**「社区讨论」** 评论质疑这些档案的来源与透明度：sgnelson 追问作者从谁那里取得档案、为何称自己“无权”透露，ielillo 则问是否尝试向三个字母缩写的机构提交 FOIA 申请。bentley 指出作者联系了 30 多名与当年分析有关的人，却明显遗漏了罗伯特·莫里斯，并批评文章充斥着“AI 膨胀”内容；ssel 则贴出了 Internet Archive 上的源代码发布链接。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Morris_worm">Morris worm - Wikipedia</a></li>
<li><a href="https://www.stratosphereips.org/blog/2026/12/26/hunting-for-the-worm">The recovery of the Morris Worm &#x27;s original source code , after 38 ...</a></li>

</ul>
</details>

**标签**: `#cybersecurity`, `#malware history`, `#digital preservation`, `#internet history`, `#source code`

---

<a id="item-tech-news-5"></a>
### [Umber-Finch-check 核查 Claude Desktop 隐藏设备检查](https://github.com/LayoutXML/Umber-Finch-check) ⭐️ 7.0/10

GitHub 上的 Umber-Finch-check 项目提供了一个检测脚本，让用户核查 Claude Desktop 是否在自己的电脑上运行过隐藏的设备检查。该项目被描述为审计工具，而 Hacker News 上的讨论集中在这是否属于可接受的遥测、厂商是否需要更透明，以及此类行为是否合法。评论者对这些问题的看法并不一致。

hackernews · prototo3 · 12月28日 20:36 · [社区讨论](https://news.ycombinator.com/item?id=51093851)

**「背景」** 据外部报道，Anthropic 先关闭、后在 Claude Desktop 20.3155.2 中移除了名为 umber-finch 的隐藏设备检查；该模块据称可扫描部分用户电脑的硬件、网络与安全设置。该 GitHub 项目的名称与这一模块名一致。

**「影响」** 对需要确认该检查是否发生过的用户来说，这个第三方脚本提供了自行核验的途径，但用户必须下载并运行脚本，这意味着仍需信任项目代码；它也只能做事后判断。

**「社区讨论」** 评论者对如何定性这一隐藏检查分歧明显：有人认为未在隐私政策中披露可能违法，也有人反问它与常见的应用回传遥测有何区别，另有观点认为许多应用都能这样做。还有评论者主张公开检查步骤和受影响路径，而不是让用户自行下载并审查脚本。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thenextweb.com/news/claude-desktop-hidden-device-check-umber-finch-anthropic">Anthropic removes hidden Claude Desktop device check after criticism</a></li>
<li><a href="https://shiftdelete.net/en/claude-desktop-umber-finch-device-check-removed">Claude Desktop update removes hidden &#x27; umber - finch &#x27; device check</a></li>

</ul>
</details>

**标签**: `#privacy`, `#telemetry`, `#security`, `#Claude Desktop`, `#AI`

---

<a id="item-tech-news-6"></a>
### [40C3：Starlink 用户终端安全研究与快速加固](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

在 40C3 大会上，一场演讲介绍了针对 Starlink 用户终端的安全研究，以及漏洞披露后的快速修补与加固。现有条目主要提供演讲录像链接，未给出漏洞编号、受影响版本或修复版本；更具体的同日修复和加固细节目前来自社区评论，尚待独立核实。

hackernews · ersinesen · 12月28日 13:07 · [社区讨论](https://news.ycombinator.com/item?id=51086990)

**「背景」** Starlink 用户终端（常称 Dish）是接入卫星星座的入口；根据演讲页面，SpaceX 使用带硬件支持客户端凭据的 mTLS，阻止未授权设备连接。研究因此聚焦终端固件与本地服务：有外部报道称，相关漏洞可通过本地网络触发远程代码执行，且 SpaceX 已部署修复。

**「影响」** 既然社区讨论指向终端上的 TFTP 守护进程，Starlink 终端持有者应确认固件已更新到包含修复的版本，并避免将本地服务暴露给不可信网络。

**「社区讨论」** 有评论者称，SpaceX 当天修复了 TFTP 守护进程，并支付 10 万美元、邀请两名学生赴 Redmond 协助以 PAC、MDWE 和 seccomp 加固。另有评论者质疑为何向 SpaceX 而不是乌克兰方面披露；这些均为社区说法，未经独立核实。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://media.ccc.de/v/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal">A SpaceX Odyssey : Hacking the Starlink User Terminal</a></li>
<li><a href="https://techora.ru/news/starlink-udalennoe-vypolnenie-koda-cherez-lokalnuyu-2026-11-07">Starlink : удаленное выполнение кода через локальную сеть...</a></li>

</ul>
</details>

**标签**: `#security research`, `#vulnerability disclosure`, `#Starlink`, `#embedded systems`, `#conference talk`

---

<a id="item-tech-news-7"></a>
### [Linux man-pages 因缺乏资金停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 7.0/10

Linux man-pages 项目因缺乏资金已不再维护。该项目为内核和用户空间 API 提供手册页，是开发者查阅接口行为的重要参考；停止维护后，相关文档的质量与时效性将取决于是否有人接手。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** Linux man-pages 项目长期提供系统调用和用户空间 API 的手册页。根据 Hacker News 相关讨论，Michael Kerrisk 曾在 2004 年至 2021 年间维护该项目，之后移交给后续维护者，而如今该项目已停止维护。

**「影响」** 依赖 man-pages 查阅系统调用和用户空间 API 细节的开发者，可能面对手册页逐渐落后于内核和其他用户空间实现的情况；在出现新的维护安排前，关键接口行为需要结合源码、内核文档或上游变更记录交叉核对。

**「社区讨论」** 针对“AI 可以接手文档工作”的说法，评论者 wqtz 认为文档工程岗位已受到 AI 的严重冲击；NordSteve 则分享使用 Claude 编写文档的体验，称输出混杂有用信息、冗余和问题，且需要比编写功能本身更多的人工指导。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.ycombinator.com/item?id=51093501">Linux man - pages are no longer maintained due to lack of funding</a></li>

</ul>
</details>

**标签**: `#linux`, `#open-source`, `#documentation`, `#maintainership`, `#funding`

---

<a id="item-tech-news-8"></a>
### [宇树开源 Dex5-S 转笔与视觉遥操作技能](https://x.com/UnitreeRobotics/status/2137506962111955271) ⭐️ 7.0/10

12 月 28 日，宇树（Unitree）在 X 宣布，已完全开源 Dex5-S 灵巧手的转笔与视觉遥操作技能，代码分别托管在两个 GitHub 仓库中。宇树称这两项技能上手简单、效果不错；其演示画面显示，视觉遥操作会通过摄像头捕捉手部骨架，并实时映射到 22 自由度机械手，反馈延迟为 2 至 3 毫秒，还支持校准、暂停、录制和切换摄像头。上述延迟与效果来自宇树的演示和说法，尚未经过独立评测。

telegram · zaihuapd · 12月28日 13:37

**「背景」** 相关仓库信息显示，本次转笔代码使用强化学习训练 22 关节的 Dex5-S 右手转动一支 250 毫米长的笔，训练构建在 Hybrid Robotics 实验室提出的 SuperMimic 世界模型方法之上；另一个仓库则是面向该手的单目视觉遥操作实现。

**「影响」** 研究者和开发者可以基于公开的两个仓库，在 Dex5-S 上复现单目视觉遥操作并参考转笔的强化学习训练流程；但现有说明限定转笔示例针对 22 关节右手和 250 毫米笔，换用其他手型、尺寸或左手配置时的兼容性并未得到说明。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/unitreerobotics">Unitree Robotics · GitHub</a></li>
<li><a href="https://www.robotlar.org/en/news/unitree-dex5-s-insansi-robot-eli-kalem-cevirme">Unitree Dex 5 - S Humanoid Robot Hand Pen Spinning Code</a></li>

</ul>
</details>

**标签**: `#open source`, `#robotics`, `#dexterous manipulation`, `#teleoperation`, `#computer vision`

---

<a id="item-tech-news-9"></a>
### [Cacti 严重漏洞：特定 nginx 配置可免登录创建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 7.0/10

Cacti 网络监控工具被披露存在一个严重漏洞：当 nginx 在把请求交给 PHP-FPM 前未检查目标文件是否存在时，未认证攻击者可以创建永久管理员账户。公告将 1.2.0 至 1.2.31 列为受影响版本，CVSS 评分为 9.8；目前尚无修复版本，但概念验证代码已公开，研究人员也已在实验室复现。当前没有确认的利用事件，也尚未分配 CVE 编号，该漏洞以 GHSA-qpc4-4j9q-wc9g 跟踪。

telegram · zaihuapd · 12月28日 13:57

**「背景」** 该漏洞只在特定部署配置下成立：nginx 的 PHP 处理位置在把请求交给 PHP-FPM 前未检查目标脚本文件是否存在，使构造的请求仍会进入 PHP 执行流程。因此，受影响范围取决于反向代理的配置方式，而不是所有 Cacti 部署都会暴露。

**「影响与应对」** 未认证攻击者可借此创建永久管理员账户，因此暴露在该配置下的实例应先限制访问，并在 nginx 的 PHP location 中加入文件存在检查，或设置 cgi.fix\_pathinfo=0 作为缓解措施。公告还建议审查现有管理员账户和 SNMP 字符串，以检查是否出现未授权改动；在修复版本发布前，该漏洞只能通过 GHSA-qpc4-4j9q-wc9g 跟踪，公开报告尚未确认有实际利用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html">Critical Cacti Flaw Lets Attackers Create Admin Accounts Without...</a></li>

</ul>
</details>

**标签**: `#security-vulnerability`, `#Cacti`, `#nginx-PHP-FPM`, `#privilege-escalation`, `#open-source`

---

<a id="item-tech-news-10"></a>
### [OpenAI 称 Codex Cloud 可在 iPhone 上构建并预览 iOS 应用](https://x.com/OpenAIDevs/status/2137619257206976604) ⭐️ 7.0/10

OpenAI Developers 于 12 月 28 日宣布，用户现可通过 Codex Cloud 在 iPhone 上构建并预览 iOS 应用，无需配置 Xcode。用户无论使用桌面端还是移动端，只需描述想做的应用，就能在对话旁查看实时预览并持续迭代。演示中，输入“给 iOS 游戏加上后空翻”后，模型修改了 Tricks.swift，并新增可在半空中点按的 Flip 按钮。

telegram · zaihuapd · 12月29日 02:35

**「背景」** 传统 iOS 开发通常需要在 Mac 上安装并配置 Xcode 等工具，才能构建和预览应用。Codex Cloud 的这项能力将描述、构建与实时预览集中在同一对话界面中。

**「影响」** 据搜索结果，ChatGPT Plus、Pro 和 Business 订阅者可在桌面端或 iPhone 上试用并修改应用，而不必搭建 Xcode 环境。对缺少本地 Mac/Xcode 工具链的用户，这降低了试用和迭代门槛，但现有公告与演示未说明构建产物的导出、签名或上架流程。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://wiremine.ai/ai/storylines/29307-openai-expands-codex-clouds-browser-desktop-and-app-preview">OpenAI expands Codex Cloud ’s browser, desktop and app - preview ...</a></li>

</ul>
</details>

**标签**: `#OpenAI`, `#Codex Cloud`, `#iOS development`, `#AI coding agents`, `#mobile development`

---

<a id="item-tech-news-11"></a>
### [摩尔线程发布夸娥 3.0 十万卡集群](https://tech.ifeng.com/c/8zFKuWqdsfW) ⭐️ 7.0/10

12 月 29 日，摩尔线程在 MUSA 开发者大会·2026 上发布夸娥 3.0 十万卡超级智算集群，称其可支持 10 万亿参数以上 AI 训练，AI 算力 240 EFLOPS，系统内存 25PB、存储 350PB。该集群采用十万卡单体液冷超节点设计，官方称运行稳定性在 95% 以上、系统功率 185MW。摩尔线程同时发布 AI 训练套件，包含训练诊断工具 KUAE Insight、性能仿真工具 SimuMax 等，并称支持强化学习常用框架；上述规模与性能数据均为厂商宣称，未附独立基准或详细配置。

telegram · zaihuapd · 12月29日 04:22

**「背景」** 夸娥是摩尔线程面向 AI 训练的智算集群产品线，此次发布的是 3.0 版本。超大规模模型训练需要将大量加速卡与统一内存、存储及训练软件协同起来，集群规模越大，训练诊断、性能仿真和稳定性验证越关键。

**「影响」** 对于计划采用国产算力开展大模型训练的机构，夸娥 3.0 提供了一个十万卡规模的选项，但 10 万亿参数支持、240 EFLOPS 和 95% 稳定性目前都只是厂商数据，采购或迁移前仍需独立基准与兼容性验证。此前有报道称夸娥万卡集群的 AI 算力为 10 EFLOPS，此次公布的 3.0 将规模与算力分别提高到十万卡和 240 EFLOPS；不过来源没有说明新集群能否兼容现有夸娥部署或第三方软件栈，实际可用性仍待确认。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://post.smzdm.com/p/a5rkvo03/">夸 娥 万 亿 大模型集群亮相WAIC 2026， 摩 尔 线 程 亮出三大AI工厂矩阵_IT...</a></li>
<li><a href="https://www.eefocus.com/article/1932334.html">摩 尔 线 程 技 术 路 线 图全面公开！ 刷新国产GPU...</a></li>
<li><a href="https://www.163.com/dy/article/KH8OMHN2051180F7.html">摩 尔 线 程 技 术 路 线 图全面公开！ 刷新国产GPU...</a></li>

</ul>
</details>

**标签**: `#Moore Threads`, `#AI clusters`, `#GPU computing`, `#large model training`, `#liquid cooling`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [MAGI-2 的 vLLM-Omni 首日支持](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** Sand.ai 的 MAGI-2 是 482B 参数扩散 Transformer，可在同一序列中联合去噪视频与立体声音频；463.86B 路由专家参数和长视频序列让显存、专家通信与注意力成为服务瓶颈。

**「方案」** vLLM-Omni 按架构协同优化：40 层中有 36 层 MoE，16 个路由头各从 256 个专家中选 top-8，每 token 激活 128 个专家。系统按路由头切分专家，8 路 Ulysses 下每卡持有 2 个头和 512 个专家，并在专家选择前、归约后各做一次 all-to-all，使每 token 每头只传一个 512 维向量。8 张 B300 上，路由专家从 FlashInfer BF16 换为 NVFP4 后，峰值显存由 173.42 GiB 降至 89.41 GiB（减少 48.4%），生成时间 113.36→111.58 秒，但单次计时不足以确认加速；MXFP8/NVFP4 的 RGB 平均绝对误差为 2.37/7.23，音频与口型同步未评估。Sol-Attn 块稀疏注意力在约 9.4 万 token 算子测试中较稠密路径快 3.55×/3.31×（RTX PRO 6000/5090），但 B300 视频基准仍用稠密注意力。B200 上常驻层 8→22 使每步权重传输 70.52→39.80 GiB，但 40 层仅快 16.9 ms、初始拷贝多 608.7 ms，且只剖析 3 步。

**「启示」** 作者的核心结论是，大 MoE 扩散模型的服务优化必须把路由头切分、专家量化、稀疏注意力与层卸载放在一起权衡：显存和传输收益很突出，但速度、像素误差与完整请求时延需要分别验证。

**标签**: `#MoE inference`, `#diffusion transformers`, `#NVFP4 quantization`, `#expert parallelism`, `#GPU offloading`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：跨硬件的 RL 训练加速与可靠性](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 7.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 异步强化学习训练在推理集群扩大后，单个 worker 容易成为请求调度和结果处理的瓶颈；分离式部署每次策略更新都全量同步权重，通信开销高，且训练与推理的数值不一致和长任务中断也影响可靠性。

**「方案」** vime v0.4.0 将请求调度、评分和样本过滤分散到多个 Ray 节点，由全局调度器汇总样本组，并用 PipelineRL 在同步权重时暂停解码、保留请求状态与 KV cache。作者在 2×16 NPU 上运行 Qwen3.5-35B-A3B 的 GRPO 实验，单步 rollout 时间从 451.65 秒降至 383.24 秒（-15.15%），端到端吞吐提升 19.22% 至 6,648 tokens/s。权重更新接入 vLLM 原生 Weight Transfer 框架，将协调与张量传输解耦；稀疏 delta 同步按位比对本地分片快照，只发送变化值和索引，在 Qwen3-30B-A3B 上把每次更新的平均载荷从 56.87 GiB 降至 0.38 GiB（-99.33%），未启用打包时同步时间从 31.63 秒降至 12.58 秒。在线投机解码支持在训练中更新 DSpark/EAGLE3 草稿模型；30 轮 GRPO 中 DSpark 将 rollout 从 93.1 秒降到 46.0 秒（2.02×），整步时间从 178.3 秒降到 147.0 秒（1.21×），EAGLE3 对应 1.83× 与 1.13×。可靠性方面新增 Weight Checker、Trace Replay、分数中心化，以及请求级中止恢复、rollout 引擎重启和检查点回滚；通过 Accelerator 接口原生支持升腾 NPU 并改进 ROCm。

**「启示」** 作者认为，RL 训练效率的关键在于让异步 rollout、稀疏增量权重同步与在线草稿模型适配协同工作，而统一加速器抽象可把这套流程扩展到多种硬件；不过这些收益来自作者自报基准，稀疏同步目前仍采用未打包传输。

**标签**: `#RL training infrastructure`, `#speculative decoding`, `#distributed rollout`, `#weight synchronization`, `#fault tolerance`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [首部《人工智能法（草案）》初次提请全国人大常委会审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 9.0/10

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议，草案共 6 章 81 条，拟建立分级分类治理机制和覆盖人工智能全生命周期的安全风险防治体系。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 此前中国对生成式人工智能等主要依靠算法备案、安全评估等管理要求（tool-1-3），该草案是首次将人工智能治理纳入国家层面立法。

**「影响」** 草案尚待审议通过；若最终生效，提供人工智能模型或服务的企业将按分级分类的监管要求开展业务，不履行安全义务造成安全风险或严重后果的行为将明确承担法律责任。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://dun.163.com/search/5Lq65bel5pm66IO9YWnnrpfms5XlpIfmoYg">人 工 智 能 ai 算 法 备 案 _网易 智 企·易盾</a></li>

</ul>
</details>

**标签**: `#人工智能立法`, `#中国政策`, `#科技监管`, `#全国人大`, `#风险治理`

---

## 体育

<a id="item-sports-news-1"></a>
### [凯杰尔查马拉松首秀破二，慢 11 秒落后首位破二者](https://www.bbc.co.uk/sport/athletics/articles/cr868d6wg9w3o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

埃塞俄比亚选手约米夫·凯杰尔查在马拉松首秀中突破两小时大关，但比率先载入史册的另一位选手晚 11 秒冲线。多年来人们一直尝试攻克的马拉松两小时门槛，就这样在两位选手的相继完成下失去“不可逾越”的意义。凯杰尔查同样跑进两小时，却因这 11 秒之差未能成为历史上第一个做到的人。

rss · BBC Sport · 12月28日 11:14

**「背景」** 凯杰尔查是埃塞俄比亚长跑选手，保持着半程马拉松和 10 公里路跑的世界纪录（tool-1-1）；在该场比赛之前，突破两小时被视作人类耐力表现的极限（tool-1-2）。据公开报道，他此次的成绩为 1 小时 59 分 41 秒，两位跑进两小时的选手都穿着 Adidas Evo 3 跑鞋，该品牌旗下的蒂格斯特·阿塞法也在同一赛事中以 2 小时 15 分 41 秒刷新了女子组世界纪录（tool-1-3）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Yomif_Kejelcha">Yomif Kejelcha - Wikipedia</a></li>
<li><a href="https://yourrunguide.com/blog/yomif-kejelcha-sub2-marathon-debut">Yomif Kejelcha Broke the 2 - Hour Barrier in His Marathon Debut and...</a></li>
<li><a href="https://thingshavehistory.com/posts/sub-two-marathon-2026/">The shoe that broke two hours — Things Have History</a></li>

</ul>
</details>

**标签**: `#athletics`, `#marathon`, `#Yomif Kejelcha`, `#two-hour barrier`, `#BBC Sport`

---

<a id="item-sports-news-2"></a>
### [33-1 冷门 Fishery Lane 胜出威尔士国家大赛](https://www.bbc.co.uk/sport/horse-racing/articles/cwvggevn3k6eo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

12 月 28 日，在切普斯托举行的威尔士国家大赛（Welsh Grand National）中，冷门赛驹 Fishery Lane 以 33-1 的赔率夺冠。该赛事在切普斯托的障碍赛道上进行，BBC Sport 称其为一场出人意料的胜利。

rss · BBC Sport · 12月28日 15:31

**「背景」** 威尔士国家大赛是一项面向四岁及以上马匹的 Premier Handicap 国家狩猎越野障碍赛。据 At the Races 报道，马主 Bryan Drew 在约 30 分钟前还凭借与 Professor Caroline Tisdall 合伙拥有的 Final Demand 赢得 Leopardstown 的 Savills Chase。BBC 报道称，骑师 Tristan Durrell 当天在切普斯托取得第二场胜利。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Welsh_Grand_National">Welsh Grand National - Wikipedia</a></li>
<li><a href="https://www.attheraces.com/festivals/racingleague/news/2026/December/28/fishery-lane-produces-33-1-surprise-to-land-welsh-national">Fishery Lane produces 33 - 1 surprise to land Welsh National</a></li>
<li><a href="https://www.bbc.com/sport/horse-racing/articles/cwvggevn3k6eo">Welsh Grand National 2027: Fishery Lane the shock winner at...</a></li>

</ul>
</details>

**标签**: `#horse racing`, `#Welsh Grand National`, `#Fishery Lane`, `#Chepstow`, `#National Hunt`

---

<a id="item-sports-news-3"></a>
### [二号种子范芬遭逆转，止步 PDC 世界锦标赛](https://www.bbc.co.uk/sport/darts/articles/crwyywd0p0d7o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

12 月 28 日，在 PDC 世界锦标赛中，31 号种子达里尔·古尔尼完成逆转，淘汰 2 号种子吉安·范芬。报道未披露具体比分和比赛轮次。范芬因此出局，古尔尼晋级。

rss · BBC Sport · 12月28日 23:10

**「背景」** 范芬是本届赛事的 2 号种子，古尔尼则是 31 号种子，两人种子排位相差悬殊。现有报道仅确认了淘汰结果，没有提供此前交手记录或本届赛事前几轮表现。

**「后续」** 古尔尼将继续参加在伦敦亚历山德拉宫举行的本届世锦赛，下一轮对手尚未在现有信息中确认。同一比赛日的报道显示，卢克·汉弗莱斯已晋级 16 强。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/sport/2026/dec/28/archie-self-andrew-gilding-gary-anderson-justin-hood-luke-humphries-pdc-world-darts-championship-alexandra-palace">Gurney fights back to stun second seed Van Veen ... | The Guardian</a></li>

</ul>
</details>

**标签**: `#Darts`, `#PDC World Championship`, `#Gian van Veen`, `#Daryl Gurney`

---

<a id="item-sports-news-4"></a>
### [法拉利接触霍纳，商讨领队空缺](https://www.bbc.co.uk/sport/formula1/articles/cqd00j2734pxo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

BBC Sport 于 2026 年 12 月 28 日报道，一级方程式（F1）车队法拉利已就空缺的车队领队职位接触前红牛车队领队克里斯蒂安·霍纳。报道称这是一次接触，尚未确认霍纳将出任该职。

rss · BBC Sport · 12月28日 16:25

**「任命仍待决定」** 霍纳的任命尚未完成，是否推进取决于法拉利高层的决定。同一篇 BBC 报道称，法拉利主席约翰·埃尔坎在认真考虑霍纳，副主席皮耶罗·法拉利支持他，但一名首席执行官持反对意见。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.co.uk/sport/formula1/articles/cqd00j2734pxo">F1: Christian Horner in the running to be Ferrari team boss - BBC Sport</a></li>

</ul>
</details>

**标签**: `#Formula 1`, `#Ferrari`, `#Christian Horner`, `#Red Bull Racing`, `#Team Principal`

---

<a id="item-sports-news-5"></a>
### [贝丁厄姆 182 分助南非掌控第二场测试赛](https://www.bbc.co.uk/sport/cricket/articles/cqx22p5z2161o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

2026 年 12 月 28 日，在百夫长球场进行的第二场测试赛第三日，南非击球手大卫·贝丁厄姆打出 182 分，助南非掌控比赛局面。报道指出，英格兰若想赢下这场比赛，必须创造历史。贝丁厄姆的这一 182 分被视为当日改变走势的关键表现。

rss · BBC Sport · 12月28日 16:06

**「后续影响」** 接下来，英格兰必须在第四局完成追分；BBC 指出，这将是百夫长球场历史上最高的成功第四局追分，也将是英格兰在海外测试赛中最高的成功追分。此前百夫长球场最高的成功第四局追分，是英格兰在 2000-01 赛季取得的 251 分。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.co.uk/sport/cricket/articles/c61kkmd94lmmo">South Africa v England : Sonny Baker imitates Ben Stokes at...</a></li>
<li><a href="https://www.outlookindia.com/sports/sports-news-sa-vs-ind-1st-test-day-4-india-extend-lead-to-209-vs-south-africa-lunch-report-news-407317">SA Vs IND, 1st Test , Day 4 : India Extend Lead To 209 Vs South ...</a></li>

</ul>
</details>

**标签**: `#Cricket`, `#Test cricket`, `#South Africa`, `#England`, `#David Bedingham`

---

<a id="item-sports-news-6"></a>
### [杰克·保罗被杜姆贝 KO 后考虑退役](https://www.bbc.co.uk/sport/boxing/articles/cv0llzdjnlz5o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

杰克·保罗在与塞德里克·杜姆贝的拳击比赛中遭遇严重 KO 失利，随后表示自己正在考虑拳击生涯的未来。比赛于圣诞节前夕举行。

rss · BBC Sport · 12月28日 16:05

**「后续动向」** 关于下一步，现有报道并不一致：《卫报》12 月 25 日报道称，保罗在迪拜第六回合被 KO 后已收回退役承诺并表示会继续比赛，而 Sherdog 指出他是否真的退役仍有待观察。目前没有关于其下一场比赛对手或日期的信息。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theguardian.com/sport/2026/dec/25/jake-paul-retirement-cedric-doumbe-knockout-ksi-boxing">Jake Paul vows to fight on after ‘embarrassing’ knockout loss to...</a></li>
<li><a href="https://www.sherdog.com/news/news/Cedric-Doumbe-knocks-out-Jake-Paul-in-sixth-round-of-Dubai-main-event-204111">Cedric Doumbe knocks out Jake Paul in sixth round of Dubai main...</a></li>

</ul>
</details>

**标签**: `#Boxing`, `#Jake Paul`, `#Cedric Doumbe`, `#Knockout`, `#Retirement`

---

<a id="item-sports-news-7"></a>
### [Final Demand 赢得萨维尔 Chase，颠覆赛前预期](https://www.bbc.co.uk/sport/horse-racing/articles/c6700qp8rw1po?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

12 月 28 日，在利奥帕德斯敦圣诞赛马节第三日举行的 Savills Chase 中，Final Demand 打破赛前预期的剧本，夺得冠军。这一结果成为当日国家狩猎赛马（National Hunt）的焦点。

rss · BBC Sport · 12月28日 15:37

**「赛前背景」** 据 BBC 报道，赛前两匹热门马是 Gaelic Warrior 和 Fact To File；练马师 Mullins 对 RTÉ 表示，其子、获胜骑师 Patrick 在比赛中保持冷静，没有慌乱。2026 年利奥帕德斯敦圣诞赛马节于 12 月 26 日至 29 日举行。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/sport/horse-racing/articles/c6700qp8rw1po">Leopardstown Christmas Festival : Final Demand tears... - BBC Sport</a></li>
<li><a href="https://thegallop.uk/races/leopardstown-christmas-festival-2026">Leopardstown Christmas 2026 Tips: Runners &amp; Preview</a></li>

</ul>
</details>

**标签**: `#Horse Racing`, `#National Hunt`, `#Savills Chase`, `#Leopardstown`, `#Final Demand`

---
{% endraw %}
