---
layout: default
title: "Horizon Summary: 2026-12-31 (ZH)"
date: 2026-12-31
lang: "zh"
---

{% raw %}
> 从 91 条内容中筛选出 19 条重要资讯。

---

**科技新闻**
1. [nv-uefi-unlocker：UEFI 阶段解锁 NVIDIA 显卡核心](#item-tech-news-1) ⭐️ 8.0/10
2. [glibc 曝出潜伏 26 年的本地 root 提权漏洞](#item-tech-news-2) ⭐️ 8.0/10
3. [OpenBMB VoxCPM 登 GitHub 每日趋势榜](#item-tech-news-3) ⭐️ 7.0/10
4. [USB-C 充电与线缆合规的实践陷阱](#item-tech-news-4) ⭐️ 7.0/10
5. [Ladybird 独立浏览器引擎推出 Windows alpha 版](#item-tech-news-5) ⭐️ 7.0/10
6. [40C3 演示终端转义序列指纹识别](#item-tech-news-6) ⭐️ 7.0/10
7. [阿里发布 Qwen-Audio-4 语音模型，TTS 宣称两项全球第一](#item-tech-news-7) ⭐️ 7.0/10
8. [Qwen 发布 Qwen-Image-3.5 图像生成与编辑模型](#item-tech-news-8) ⭐️ 7.0/10
9. [小米发布 Xiaomi-Robotics-2 具身模型，宣称可连续作业 20 小时](#item-tech-news-9) ⭐️ 7.0/10
10. [L2 组合驾驶辅助首个强制国标 2027 年实施](#item-tech-news-10) ⭐️ 7.0/10
11. [希腊 1 月 1 日起禁止 15 岁以下使用主流社媒](#item-tech-news-11) ⭐️ 7.0/10

**财经新闻**
1. [美联储会议纪要：多数官员预计仍需进一步加息](#item-finance-news-1) ⭐️ 8.0/10
2. [甲骨文据报安排向博通借款至多 157 亿美元购买 OpenAI 芯片](#item-finance-news-2) ⭐️ 8.0/10
3. [市场监管总局发布外卖补贴规范十条，禁止平台把补贴成本转嫁商家和骑手](#item-finance-news-3) ⭐️ 8.0/10
4. [工信部、市场监管总局赴比亚迪等企业现场督导优化账期管理](#item-finance-news-4) ⭐️ 7.0/10

**体育**
1. [劳纳以 307 胜打破麦考伊年度胜场纪录](#item-sports-news-1) ⭐️ 8.0/10
2. [阿森纳逆转富勒姆，英超榜首领先优势扩大至六分](#item-sports-news-2) ⭐️ 7.0/10
3. [桑托斯门将迪奥热内斯与 11 个月大儿子在快艇事故中遇难](#item-sports-news-3) ⭐️ 7.0/10
4. [格里夫斯创历史闯入飞镖世锦赛第四轮](#item-sports-news-4) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [nv-uefi-unlocker：UEFI 阶段解锁 NVIDIA 显卡核心](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

开源 Rust 项目 physicsdolphin/nv-uefi-unlocker 在 GitHub 日榜获得关注，该项目在 UEFI 预驱动阶段修改临时寄存器，解锁 NVIDIA 显卡中被屏蔽的流处理器、Resizable BAR 和 GPC/TPC 分区。它面向 Windows、Linux、Hackintosh 以及所有可 EFI 启动的系统，项目方称已在大多数 RTX 20/30/40 和 GTX 16 系列上验证。附带报道称，社区实测显示 RTX 4050 移动版核心数增加 20% 至 3072 个、跑分提升 13%，RTX 4080 可解锁至追平 4080 Super，RTX 4090 的核心数增至 16896 个。该工具无需硬件改卡或刷写 VBIOS，断电后恢复原厂状态；但它无法绕过物理熔断，显存规格不变，且需要调整安全启动设置。

github · physicsdolphin · 12月31日 00:30

**「背景」** NVIDIA 显卡的部分流处理器、GPC/TPC（图形/纹理处理集群）分区或 Resizable BAR 功能可能在固件层被软屏蔽，而 UEFI 预驱动工具在操作系统和显卡驱动加载之前运行，可在设备初始化阶段改写寄存器设置。与持久修改 VBIOS 不同，这类临时寄存器改动在断电后会失效，因此不改变显卡的固件镜像。

**「影响」** 对拥有受支持 RTX 20/30/40 或 GTX 16 显卡的用户，这提供了一条无需改卡或刷 VBIOS 的临时解锁途径；但使用时需调整安全启动设置，物理熔断的单元无法恢复、显存规格不会改变，报道中的社区实测也仅覆盖部分型号，不能据此推断所有显卡都能获得同样的提升。

**标签**: `#UEFI firmware`, `#NVIDIA GPUs`, `#hardware unlocking`, `#Rust`, `#GPU security`

---

<a id="item-tech-news-2"></a>
### [glibc 曝出潜伏 26 年的本地 root 提权漏洞](https://telegram.me/zaihuapd/46096) ⭐️ 8.0/10

据 sysxplore 转述，glibc 中存在一个潜伏约 26 年的 UTF-7 相关漏洞，普通本地用户只需更改语言设置，就能在无需密码的情况下取得 root 权限。Wakefield 的 AI 智能体是在测试德语报错信息时发现该问题，并已在 Ubuntu、Debian、Fedora 等发行版上复现，编写利用程序仅花费“几分钱”。该漏洞已于 12 月 8 日修复，尚未更新的系统应立即更新；不过该 Telegram 转述未提供 CVE 编号、受影响版本或原始公告链接。

telegram · zaihuapd · 12月30日 05:37

**「背景」** 该漏洞被追踪为 CVE-2026-136270。Neowin 的报道指出，glibc 2.2 于 2000 年 11 月加入 UTF-7 支持；Wakefield 则称，问题出在 su 报错信息所用的字符集可由普通用户选择。

**「影响与处置」** 该攻击依赖 glibc 2.32 和 2.33 引入的两项改动，而 Debian、Ubuntu、RHEL、Fedora、Amazon Linux、SUSE 和 Arch 均使用 glibc，因此未应用 12 月 8 日修复的多用户主机仍可能被普通本地用户直接提权。管理员应核对各发行版的安全更新并尽快修补受影响系统。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.neowin.net/news/a-26-year-old-linux-flaw-lets-attackers-gain-root-access-without-a-password/">A 26 - year -old Linux flaw lets attackers gain root access... - Neowin</a></li>
<li><a href="https://wakefield.co/research/glibc-local-privilege-escalation">glibc local root bug, CVE -2026-136270 · Wakefield</a></li>
<li><a href="https://glibchit.com/">glib*hit: A 26-year-old glibc bug gives you root without a password</a></li>
<li><a href="https://www.bleepingcomputer.com/news/linux/26-year-old-linux-glibc-flaw-gives-hackers-root-on-most-distros/">26-year-old Linux glibc flaw gives hackers root on most distros</a></li>

</ul>
</details>

**标签**: `#glibc`, `#Linux 安全`, `#本地提权`, `#漏洞披露`, `#AI 辅助安全`

---

<a id="item-tech-news-3"></a>
### [OpenBMB VoxCPM 登 GitHub 每日趋势榜](https://github.com/OpenBMB/VoxCPM) ⭐️ 7.0/10

OpenBMB 的 VoxCPM 仓库登上 GitHub 每日趋势榜，当前显示 46,695 颗星，单日新增 495 颗星。仓库描述将项目标为 VoxCPM2，定位为面向多语言语音生成、创意音色设计和逼真克隆的无需分词器（tokenizer-free）TTS 项目，使用 Python 编写。此次条目只提供仓库元数据，未报告新的版本发布、性能基准或可用性变化。

github · OpenBMB · 12月31日 00:30

**「背景」** 根据 BestTTS 汇总和项目页面，VoxCPM2 是 OpenBMB 的 2B 参数无分词器语音模型，使用超过 200 万小时多语言语音数据训练，支持 30 种语言、Voice Design、可控声音克隆和 48kHz 输出，权重与代码采用 Apache-2.0 许可。项目页面还称其构建在 MiniCPM-4 骨干上。

**「影响」** VoxCPM2 的 2B 参数模型已可在 Hugging Face 获取，公开示例显示通过 \`model.generate\`，以 \`cfg\_value=2.0\`、\`inference\_timesteps=10\` 调用，为多语言 TTS 和可控声音克隆提供了可直接试验的开源选项。采用方仍需按 2B 模型评估推理资源，并自行核验音质与延迟，因为当前 GitHub 条目只给出仓库趋势和星标，没有独立基准或部署指标。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://besttts.org/models/voxcpm2">VoxCPM2: Voice Cloning &amp; Open-Source TTS | BestTTS</a></li>
<li><a href="https://github.com/OpenBMB/VoxCPM/">GitHub - OpenBMB/VoxCPM: VoxCPM2: Tokenizer-Free TTS for ...</a></li>
<li><a href="https://huggingface.co/openbmb/VoxCPM2">openbmb / VoxCPM 2 · Hugging Face</a></li>
<li><a href="https://openbmb.cn/docs/en/models/voxcpm">VoxCPM Speech Series | OpenBMB Docs</a></li>

</ul>
</details>

**标签**: `#TTS`, `#speech generation`, `#voice cloning`, `#open source`, `#GitHub trending`

---

<a id="item-tech-news-4"></a>
### [USB-C 充电与线缆合规的实践陷阱](https://chuck.is/usb-c/) ⭐️ 7.0/10

这篇技术长文深入梳理了 USB-C 充电与线缆行为的实际复杂性，重点讨论线缆能力、USB PD 兼容性及合规陷阱。文章面向硬件和系统读者，强调接口外形相同并不代表供电或充电行为一致，并提供了面向实际故障排查的视角。它没有宣布新标准或产品，而是解释现有生态中容易踩坑的细节。

hackernews · speckx · 12月30日 17:21 · [社区讨论](https://news.ycombinator.com/item?id=51121362)

**「背景」** USB-C 的供电和数据能力并非只由接口外形决定：线缆内的 e-marker 可声明电流等级、数据速率、厂商信息及 USB PD 能力标记，USB PD 则可在不同功率档位间动态协商。设备、充电器和线缆任一方能力不匹配或不合规，都可能表现为充电失败、功率受限或兼容性异常。

**「实际影响」** 希望减少线缆数量的用户不能假定所有 USB-C 设备都能在合规 PD 充电器上工作；应逐个验证设备，或保留 USB-A 转 USB-C 线缆作为兼容性退路。使用多口充电器时还需注意，插拔一个设备可能触发端口重协商，从而影响其他正在供电的设备。

**「社区讨论」** 评论者报告，一些廉价 USB-C 设备只搭配不合规充电器测试过，因而可能无法从合规 PD 充电器取电，有人将原因归于两个电阻，并建议携带 USB-A 转 USB-C 短线作为变通方案。另有评论者报告多口充电器在插拔一个设备时会重协商所有端口，导致其他设备重启，并推荐用 whatcable、usbeehive 等工具检查线缆能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.whatcable.uk/">WhatCable : Know what your USB - C cable can really do</a></li>
<li><a href="https://supplyics.com/insights/procurement-strategy/usb-c-e-marker-cable-procurement-validation/">USB-C E-Marker Cables: Verify Power, Data and Identity</a></li>
<li><a href="https://www.keysight.com/us/en/assets/7018-05145/application-notes/5992-1390.pdf">How to Ensure Interoperability and Compliance of USB Type-C ...</a></li>

</ul>
</details>

**标签**: `#USB-C`, `#USB Power Delivery`, `#hardware compatibility`, `#charging standards`, `#technical deep-dive`

---

<a id="item-tech-news-5"></a>
### [Ladybird 独立浏览器引擎推出 Windows alpha 版](https://ladybird.org/posts/windows-alpha/) ⭐️ 7.0/10

Ladybird 的独立浏览器引擎现已推出 Windows alpha 版，Windows 用户可以在该平台试用这一从零构建的引擎。该版本仍处于 alpha 阶段，关注点包括其嵌入潜力、性能与内存行为，而非一次成熟的正式版发布。

hackernews · frabjoused · 12月30日 16:50 · [社区讨论](https://news.ycombinator.com/item?id=51120999)

**「背景」** Ladybird 浏览器引擎由专注该项目、完全依靠捐赠运营的非营利组织 Ladybird Browser Initiative 开发，Cloudflare、FUTO、Shopify、Proton 和 37signals 等为其赞助方。

**「影响」** 对试用的 Windows 用户而言，这仍是有限度可用的 alpha 软件：官方说明部分网站可能无法正常工作、浏览器有时会崩溃，并支持用户从浏览器内报告故障网站。

**「社区讨论」** 评论者 Rezo 认为 Ladybird 是首个非常适合嵌入的非 Chromium 引擎，称赞其性能、运行时体积、API 和许可，并预计会出现基于它的 Electron/Tauri 类项目；gregsadetsky 则表示部分密集 Canvas 和 WASM 场景在 macOS 上比 Chrome 稍慢。spapas82 报告关闭重站点后内存会快速回落，blinkingled 则批评项目在 Linux 上捆绑旧版 fontconfig 等依赖。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Ladybird_%28web_browser%29">Ladybird (web browser ) - Wikipedia</a></li>
<li><a href="https://github.com/LadybirdBrowser/ladybird">GitHub - LadybirdBrowser/ ladybird : Truly independent web browser</a></li>

</ul>
</details>

**标签**: `#browser engines`, `#open source`, `#Ladybird`, `#Windows`, `#web rendering`

---

<a id="item-tech-news-6"></a>
### [40C3 演示终端转义序列指纹识别](https://media.ccc.de/v/40c3-3767-fingerprinting-the-terminally-online-lies-damned-lies-and-term-xterm-256color) ⭐️ 7.0/10

一场 40C3 演讲演示了终端模拟器如何被精心构造的转义序列指纹识别：不同程序在 Unicode 宽度处理和应答时序上的差异会形成可区分的特征。演讲包含现场演示，并讨论了这种识别方式对默认终端行为不可见的用户和开发者所造成的隐私影响。

hackernews · ryan-c · 12月30日 13:37 · [社区讨论](https://news.ycombinator.com/item?id=51118740)

**「背景」** 终端对转义序列和 Unicode 字符宽度的处理方式因实现而异，这种差异可被用来识别终端。已有工具如 jquast 的 ttyscan 通过查询终端的类型、尺寸和能力并生成 terminfo 来探测终端，而 wcwidth 则针对不同终端在特定字符和复杂字素簇宽度上的分歧维护修正表。

**「影响」** 对依赖自动探测终端类型、颜色支持或 Unicode 宽度来决定输出格式的开发者而言，查询序列本身也可能成为指纹来源；如果探测并非必要，让用户选择或确认输出偏好可以减少这种信息暴露。

**「社区讨论」** 评论区中，jquast 报告他多年来已用 Unicode 宽度测量和光标位置报告（CPR）的响应延迟识别终端；Bender 称客户端泄露演示最精彩，并询问演示中的指纹代码是否会公开。nuc1e0n 则质疑靠可疑启发式自动探测 256 色或 24 位 ANSI 支持是否可靠或值得做，认为这构成隐私侵入，建议直接展示输出让用户选择。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://deepwiki.com/jquast/wcwidth/3.3-terminal-corrections-and-override-tables">Terminal Corrections and Override Tables | jquast/wcwidth ...</a></li>
<li><a href="https://github.com/jquast/ttyscan">GitHub - jquast/ttyscan: Queries a terminal emulator for its ...</a></li>

</ul>
</details>

**标签**: `#terminal emulators`, `#fingerprinting`, `#privacy`, `#security`, `#escape sequences`

---

<a id="item-tech-news-7"></a>
### [阿里发布 Qwen-Audio-4 语音模型，TTS 宣称两项全球第一](https://telegram.me/zaihuapd/46098) ⭐️ 7.0/10

阿里巴巴于 12 月 30 日发布 Qwen-Audio-4 系列语音模型，覆盖实时交互（Live）、语音合成（TTS）和语音识别（ASR），并称部分后训练在自研平头哥真武 810 芯片上完成。该帖称，TTS 模型在 Artificial Analysis 榜单获得语音合成和声音复刻两项全球第一，支持 138 种语言和 24 种方言，中文错误率为 2.16%。三款模型已通过千问 AI 平台提供 API，Live 每分钟价格低至 0.18 元；上述榜单排名来自聚合帖转述，未附原始榜单或厂商公告链接。

telegram · zaihuapd · 12月30日 07:04

**「背景」** 此前，Qwen-Audio-3.0-TTS-Plus 曾在 Artificial Analysis 的全球语音合成榜单登顶，说明阿里已在该榜单参与竞争；此次 Qwen-Audio-4 的宣称把范围扩展到语音合成与声音复刻两项，并补充了多语言、多方言和中文错误率指标。

**「影响」** 千问 AI 平台直接提供三款模型 API，开发者无需自行部署推理基础设施即可接入实时交互、TTS 和 ASR；其中 Live 每分钟 0.18 元的最低价，为高频语音交互应用提供了明确的成本基准。帖文未给出各模型的并发、配额或声音复刻的商用授权条件，正式接入前仍需在平台核对。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://finance.sina.com.cn/tech/digi/2026-07-20/doc-iniimzha9735415.shtml">位列 Artificial Analysis ...</a></li>

</ul>
</details>

**标签**: `#AI`, `#speech models`, `#TTS`, `#Alibaba`, `#Qwen`

---

<a id="item-tech-news-8"></a>
### [Qwen 发布 Qwen-Image-3.5 图像生成与编辑模型](https://telegram.me/zaihuapd/46103) ⭐️ 7.0/10

Qwen 发布 Qwen-Image-3.5，面向需要文生图、图生图和多轮编辑的用户，将图像生成与编辑能力整合到同一模型中。官方称，该模型经过 100 轮以上编辑仍可保持像素级一致，支持最多 10 张参考图、原生 RGBA 透明输出和数十种语言渲染；这些能力表述目前来自厂商，尚无独立评测。定价为输入每张 0.008 美元，1K 与 2K 同价；输出 1K 每张 0.012 美元，2K 每张 0.024 美元。

telegram · zaihuapd · 12月30日 09:56

**「背景」** 阿里云 Model Studio 的文档将 Qwen-Image-3.5 描述为统一的图像生成与编辑模型，并称其相较前代推理明显加快、视觉一致性提升（tool-2-2）。QwenCloud 的模型页也将其定位为覆盖文生图、图生图等流程的统一模型（tool-2-1）。

**「影响」** 对需要批量生成或编辑图像的应用，成本结构受到输出分辨率影响：输入 1K 与 2K 同为每张 0.008 美元，但输出 2K 为每张 0.024 美元，是 1K 输出价格的两倍，开发者需按目标输出分辨率核算预算。原生 RGBA 输出还使透明背景素材可直接在生成阶段获得，减少后续抠图或格式转换步骤。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.qwencloud.com/models/qwen-image-3.5?region=ap-southeast-1">Qwen - Image - 3 . 5 - QwenCloud</a></li>
<li><a href="https://www.alibabacloud.com/help/en/model-studio/qwen-image-3-5">qwen - image - 3 . 5 - Alibaba Cloud Documentation Center</a></li>

</ul>
</details>

**标签**: `#Qwen`, `#image-generation`, `#image-editing`, `#AI-models`, `#pricing`

---

<a id="item-tech-news-9"></a>
### [小米发布 Xiaomi-Robotics-2 具身模型，宣称可连续作业 20 小时](https://telegram.me/zaihuapd/46106) ⭐️ 7.0/10

小米发布具身模型 Xiaomi-Robotics-2，并称其是国内首个“真实场景开箱即用”的具身模型。据新浪财经的简短报道，小米宣称该模型在 48 项开放任务评测中取得 78.1% 的平均任务进度和 54.2% 的成功率。报道还称，该模型在小米汽车工厂拆料箱工位驱动两台机器人连续 20 小时自主作业，折叠 3,294 个料箱，并使用五分之一微调数据即可达到上一代全量数据表现。小米计划开源该模型并提供 API 服务，但这些指标、工厂结果和开放安排均来自公司宣称，报道未提供独立验证、技术细节或时间表。

telegram · zaihuapd · 12月30日 11:40

**「背景」** 小米此前在 Robotics-1 的介绍中称，其预训练使用 10 万小时的无本体（UMI）轨迹，覆盖 1,700 多个场景。这为理解 Robotics-2 所宣称的微调数据效率和真实场景部署提供了上一代参照。

**「影响」** 如果小米按计划开源并提供 API，机器人开发者和企业客户将获得一种可接入的具身模型选项；但报道未给出开源时间、许可证、API 定价或支持的硬件，相关部署仍需等待这些条件明确。

<details><summary>参考链接</summary>
<ul>
<li><a href="http://robotics.xiaomi.com/xiaomi-robotics-1.html">Robotics @ XIAOMI</a></li>

</ul>
</details>

**标签**: `#具身智能`, `#机器人`, `#Xiaomi`, `#基础模型`, `#开源`

---

<a id="item-tech-news-10"></a>
### [L2 组合驾驶辅助首个强制国标 2027 年实施](https://telegram.me/zaihuapd/46109) ⭐️ 7.0/10

市场监管总局 12 月 30 日宣布，《智能网联汽车 组合驾驶辅助系统安全要求》（GB 47955—2026）作为中国首个 L2 级组合驾驶辅助强制性国家标准，将于 2027 年 1 月 1 日起实施。标准按功能分为基础单车道、基础多车道和领航驾驶辅助三类，并对驾驶员状态检测、人机交互、驾驶员与系统的责任边界及数据记录提出明确要求。试验场景纳入施工区域识别与响应、环岛通行等国内典型道路场景。该标准将在 2027 年 1 月 1 日起生效，当前尚未实施。

telegram · zaihuapd · 12月30日 13:38

**「背景」** 组合驾驶辅助即通常所称的 L2 级辅助驾驶；在 GB 47955—2026 之前，中国没有针对 L2 组合驾驶辅助的强制性国标。GB 47955—2026 与 GB 39901、GB 44721 等汽车强标一同进入实施周期，功能安全文档审查被列为必查项。

**「合规影响」** 对车企和 ADAS 软件供应商而言，2027 年 1 月 1 日起，三类组合驾驶辅助系统都需按标准完成驾驶员状态检测、人机交互、数据记录以及施工区域、环岛等场景的测试验证。应用指南还规定，基础单车道和多车道系统在功能安全测试验证后可按“视同条件”处理，但车企须说明变更参数及原因、分析受影响的条款，由检验检测机构复核并视情况补充测试或文件检验。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.hengsen.cn/news/china-three-adas-standards-chip-functional-safety">GB 39901／ 47955 ／44721... | 恒森科技</a></li>
<li><a href="https://www.catarc.org.cn/resources/file/2026/12/02/876818177192005.pdf">GB47955—2026 《智能网联汽车组合驾驶辅助系统安全要求》 应用指南</a></li>

</ul>
</details>

**标签**: `#智能驾驶`, `#ADAS`, `#汽车安全`, `#国家标准`, `#合规`

---

<a id="item-tech-news-11"></a>
### [希腊 1 月 1 日起禁止 15 岁以下使用主流社媒](https://telegram.me/zaihuapd/46112) ⭐️ 7.0/10

希腊自 1 月 1 日起禁止 15 岁以下儿童使用主要社交媒体平台，成为欧盟首个实施此类全国性禁令的国家。禁令覆盖 Facebook、Instagram、TikTok 和 LinkedIn，YouTube 与 Snapchat 则只限制其社交功能。该法于 10 月通过，并按出生年份划定年龄线：2012 年出生者仍可使用，2013 年出生者须等到 2028 年 1 月 1 日。Meta 和 TikTok 承诺停用相关未成年账号，违规平台最高面临全球年销售额 6%的罚款。

telegram · zaihuapd · 12月30日 15:23

**「背景」** 据检索到的报道，希腊总理基里亚科斯·米佐塔基斯于 4 月 8 日宣布，希腊将从 2027 年 1 月 1 日起禁止 15 岁以下儿童使用社交媒体。该法在 10 月通过后，如今进入实施阶段。

**「影响」** 对受影响用户而言，1 月 1 日后未满 15 岁者将无法继续持有相关平台账号；据报道，执行将依赖年龄核验，用户隐私也因此受到关注。平台需据此停用未成年账号，否则可能面临最高相当于全球年销售额 6%的罚款。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.globalbankingandfinance.com/factbox-from-australia-europe-countries-move-curb-childrens/">Countries Move to Curb Children&#x27;s Social Media Access</a></li>
<li><a href="https://www.techrepublic.com/article/news-greece-social-media-ban-under-15-emea/">Greece Passes Under - 15 Social Media Ban Starting January</a></li>
<li><a href="https://www.ntd.com/social-media-ban-for-children-under-15-goes-into-effect-in-greece-on-new-years-day_1194082.html">Social Media Ban for Children Under 15 Goes Into Effect in Greece ...</a></li>

</ul>
</details>

**标签**: `#social media regulation`, `#EU tech policy`, `#child safety`, `#platform compliance`, `#digital regulation`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [美联储会议纪要：多数官员预计仍需进一步加息](https://www.cnbc.com/2026/12/30/fed-officials-see-more-rate-hikes-ahead-with-some-open-to-bigger-moves-minutes-show.html) ⭐️ 8.0/10

美联储周三公布的 12 月 8-9 日会议纪要显示，几乎所有与会官员都认为，在其基准情形下仍需进一步加息。会议已一致决定将联邦基金利率目标区间上调至 4%-4.25%，点阵图（官员利率预测）显示 2027 年至少还有两次加息，官员还将中性利率估计上调至 3.4%。

rss · CNBC Finance · 12月30日 19:43

**「背景」** 通胀已连续近六年高于美联储 2%的目标，官员将其持续性归因于数据中心建设的投入品需求、能源价格高企和关税转嫁成本。

**「影响」** 市场预计美联储在 1 月 26 日至 27 日会议上再加息 25 个基点的概率很高；若加息落地，家庭和企业的浮动利率贷款及信用卡成本将进一步上升。

**标签**: `#Federal Reserve`, `#monetary policy`, `#interest rates`, `#inflation`, `#FOMC minutes`

---

<a id="item-finance-news-2"></a>
### [甲骨文据报安排向博通借款至多 157 亿美元购买 OpenAI 芯片](https://telegram.me/zaihuapd/46099) ⭐️ 8.0/10

据 The Information 援引两名知情人士报道，甲骨文已安排向博通借款至多 157 亿美元，用于购买 OpenAI 的定制 Jalapeño 芯片，并可将芯片租给 OpenAI；两家公司在监管文件中披露的条款一致，但均未点名对方公司或芯片。

telegram · zaihuapd · 12月30日 07:31

**「背景」** 据 The Information，博通是 OpenAI 开发 Jalapeño 芯片的合作伙伴，这也是 OpenAI 首笔此类融资安排；CNBC 报道称，甲骨文可在 2029 年 3 月前按 5.5%的固定利率提款。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.theinformation.com/articles/oracle-borrowing-16-billion-buy-openais-jalapeno-chips">Oracle Borrowing Up To $16 Billion to Buy OpenAI’s Jalapeño Chips</a></li>
<li><a href="https://www.cnbc.com/2026/12/30/oracle-broadcom-financing-openai-chips.html">Oracle lines up to $15.7 billion to buy OpenAI chips , report says</a></li>

</ul>
</details>

**标签**: `#Oracle`, `#Broadcom`, `#OpenAI`, `#AI chips`, `#debt financing`

---

<a id="item-finance-news-3"></a>
### [市场监管总局发布外卖补贴规范十条，禁止平台把补贴成本转嫁商家和骑手](https://telegram.me/zaihuapd/46108) ⭐️ 8.0/10

中国国家市场监督管理总局 12 月 30 日发布《外卖平台补贴行为规范十条》，要求平台不得强制或变相强制商家参加补贴活动，不得要求商家、外卖骑手承担补贴成本，开展补贴须至少提前 7 天公开补贴金额、类型和起止时间。

telegram · zaihuapd · 12月30日 12:53

**「背景」** 市场监管总局此前曾就该规范公开征求意见，称平台加码补贴导致行业非理性竞争，亟需规范（tool-1-2）。京东外卖当日表示坚决拥护该规范，并将对照规定内容自查（tool-1-1）。

**「影响」** 规范还将禁止平台以长期、大额补贴排除、限制竞争，直接约束补贴大战中把成本转嫁给商家和骑手的做法（tool-2-3）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.cls.cn/detail/2577604">京东 外 卖 ：坚决拥护《 外 卖 平 台 补 贴 行 为 规 范 十 条 》</a></li>
<li><a href="https://news.qq.com/rain/a/20260617A078WE00">市 场 监 管 总 局 就《 外 卖 平 台 补 贴 行 为 规 范 十 条 》公开征求意见_腾讯新闻</a></li>
<li><a href="https://post.smzdm.com/p/a5rvp6px/">post.smzdm.com/p/a5rvp6px</a></li>

</ul>
</details>

**标签**: `#China regulation`, `#food delivery platforms`, `#competition policy`, `#gig economy workers`, `#consumer protection`

---

<a id="item-finance-news-4"></a>
### [工信部、市场监管总局赴比亚迪等企业现场督导优化账期管理](https://telegram.me/zaihuapd/46104) ⭐️ 7.0/10

工信部会同市场监管总局近期赴比亚迪、赛力斯、上汽集团、欣旺达、中创新航等企业，现场督导调研优化账期管理，了解货款支付方式、管理机制和实际付款周期，督促企业落实《保障中小企业款项支付条例》。工信部表示，下一步将会同有关部门建立常态化监督检查机制，按“企业报送、专班核查、专家评议、公开发布”的思路评估汽车、动力电池企业账款支付情况；具体核查结果和整改措施尚未披露。

telegram · zaihuapd · 12月30日 10:01

**「背景」** 修订后的《保障中小企业款项支付条例》自 2025 年 6 月 1 日起施行，多家车企随后在当年 6 月宣布将供应商账期统一至不超过 60 日。

**「影响」** 车企的付款方式和实际账期直接关系汽车及动力电池供应链中小企业的回款节奏；若以票据支付，供应商提前变现需承担贴现成本，并可能传导至二级、三级零部件企业。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.qq.com/rain/a/20250611A04LGS00">供应商苦“ 账 期 ”久矣！ 广 汽 /比亚迪/吉利等集体宣布缩短至 60 ...</a></li>
<li><a href="https://jingji.cctv.com/2025/06/11/ARTInRLddQFLBXkzgxYJ4EmS250611.shtml">多家 汽 车 企 业 宣布将供应商 支 付 账 期 统一至 60 天 内</a></li>
<li><a href="https://www.163.com/dy/article/LCA31H210556BNEL.html">迪链退场！比亚迪应付票据暴涨，727%，供应商日子好过吗？|货款|约定|...</a></li>

</ul>
</details>

**标签**: `#中国监管`, `#汽车供应链`, `#账期管理`, `#中小企业款项支付`, `#动力电池`

---

## 体育

<a id="item-sports-news-1"></a>
### [劳纳以 307 胜打破麦考伊年度胜场纪录](https://www.bbc.co.uk/sport/horse-racing/articles/cr788j5w7g2vo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

英国赛马骑师比利·劳纳（Billy Loughnane）将本年度胜场数提升至 307 场，打破了安东尼·麦考伊（AP McCoy）保持的英国单一日历年最多胜场纪录。麦考伊此前的纪录为 306 场，劳纳由此刷新了这一保持已久的纪录。

rss · BBC Sport · 12月30日 19:30

**标签**: `#Horse Racing`, `#Billy Loughnane`, `#AP McCoy`, `#Great Britain`, `#Record`

---

<a id="item-sports-news-2"></a>
### [阿森纳逆转富勒姆，英超榜首领先优势扩大至六分](https://www.bbc.co.uk/sport/football/videos/c5gm3eeepypro?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

阿森纳在英超客场对阵富勒姆的比赛中先失球，最终在克拉文农场球场以 2 比 1 逆转取胜。这场胜利使阿森纳在积分榜上的领先优势扩大至六分。富勒姆则遭遇连续第四场失利。

rss · BBC Sport · 12月30日 22:28

**标签**: `#football`, `#Premier League`, `#Arsenal`, `#Fulham`, `#title race`

---

<a id="item-sports-news-3"></a>
### [桑托斯门将迪奥热内斯与 11 个月大儿子在快艇事故中遇难](https://www.bbc.co.uk/sport/football/articles/cvn004j7yxego?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 2026 年 12 月 30 日报道，巴西桑托斯足球俱乐部门将迪奥热内斯·维尼修斯·达席尔瓦与其 11 个月大的儿子在里约热内卢以东发生的一起快艇事故中遇难。此次事故共造成四人死亡，其中包括这名门将和他的幼子。

rss · BBC Sport · 12月30日 08:23

**标签**: `#Football`, `#Santos`, `#Brazil`, `#Diogenes Vinicius da Silva`, `#Accident`

---

<a id="item-sports-news-4"></a>
### [格里夫斯创历史闯入飞镖世锦赛第四轮](https://www.bbc.co.uk/sport/darts/articles/cry44l41xyygo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

22 岁的博·格里夫斯在 PDC 世界飞镖锦标赛中闯入第四轮，创造了历史。BBC 体育的一篇专题报道指出，她的这一表现正在激励年轻女孩和男孩。报道聚焦她的突破性征程，以及她对年轻选手的影响和未来前景。

rss · BBC Sport · 12月30日 13:36

**标签**: `#Darts`, `#PDC World Championship`, `#Beau Greaves`, `#Women's darts`

---
{% endraw %}
