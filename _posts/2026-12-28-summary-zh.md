---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 45 条内容中筛选出 8 条重要资讯。

---

**科技新闻**
1. [MinerU：将复杂 PDF 与 Office 文档转为 LLM 可用的 Markdown/JSON](#item-tech-news-1) ⭐️ 7.0/10
2. [38 轮缩减版 SHA-512 碰撞攻击取得进展](#item-tech-news-2) ⭐️ 7.0/10
3. [Asahi Linux 发布 Linux 7.4 进展报告：触控板与 Taptic 引擎](#item-tech-news-3) ⭐️ 7.0/10
4. [英伟达 AI 芯片占全球 EUV 产能升至 6–9%](#item-tech-news-4) ⭐️ 7.0/10
5. [Anthropic 承认 Claude Desktop 曾运行加密设备检查测试](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI 称其内部 AI 已证明 BSD 猜想更强形式](#item-tech-news-6) ⭐️ 7.0/10
7. [中国发现针对 Windows AI 开发环境木马：窃取凭据并盗取算力](#item-tech-news-7) ⭐️ 7.0/10

**财经新闻**
1. [特朗普拒签芯片出口管制法案 但不行使否决权](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [MinerU：将复杂 PDF 与 Office 文档转为 LLM 可用的 Markdown/JSON](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

开源 Python 库 opendatalab/MinerU 登上 GitHub 每日趋势榜：项目当前累计 87,621 颗星，仅当日新增 963 颗星。该项目用于把 PDF、Office 等复杂文档转换为可供 LLM 与 Agentic 工作流使用的 Markdown 或 JSON。榜单条目仅提供趋势与元数据，未包含版本号、许可证、性能基准或具体发布变更。

github · opendatalab · 12月28日 08:17

**「背景」** PDF 按页面坐标记录版面，本身不保留段落、表格和阅读顺序等语义结构，直接抽取文本往往导致顺序错乱、表格散架。因此出现了以版面分析与内容识别为核心、将文档还原为结构化 Markdown/JSON 的解析工具，MinerU 属于这一类。

**「影响」** 对需要把 PDF、Office 文档送入 LLM 或 Agent 流程的开发者来说，该项目的 Python 实现可直接接入 Python 数据处理流水线；但这份趋势榜单没有给出许可证、版本兼容性或解析精度等细节，实际选型前仍需查阅仓库文档。

**标签**: `#document-parsing`, `#LLM-workflows`, `#open-source`, `#Python`, `#PDF`

---

<a id="item-tech-news-2"></a>
### [38 轮缩减版 SHA-512 碰撞攻击取得进展](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

IACR Cryptology ePrint Archive 论文 2026/3595 公布了对缩减至 38 轮（完整标准为 80 轮）的 SHA-512 的新碰撞攻击，分析认为其密码分析进展显著且复杂度大幅下降。该结果并未攻破完整 80 轮 SHA-512，因此不等于生产标准已被破解。评论者还引述称，论文中的方法可扩展到 38–39 轮的 SHA-256。

hackernews · quantumauditlab · 12月27日 11:10 · [社区讨论](https://news.ycombinator.com/item?id=51072633)

**「背景」** SHA-512 是 NIST SHA-2 哈希家族的 64 位成员，规范见 FIPS PUB 180-4，完整版本运行 80 轮。对缩减轮数版本的攻击通常被用作衡量距完整标准还有多远的基准。

**「社区讨论」** 有评论者认为进展速度值得警惕，称碰撞攻击已推进到 38 轮，38 轮碰撞的工作量从一年前的 2^99 降至 2^53.58 次压缩，并指出从 37 轮到 38 轮工作量仅增约 2.3 倍、内存却从 99 MiB 升至 7.06 GiB，而到 39 轮工作量会骤升至 2^93.01。另有评论者强调这仍只是缩减轮数变体，已有针对 57 轮的已知攻击，完整 80 轮 SHA-512 远未被实际攻破，并建议密码设计保留更大的安全裕度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA - 512 | IACR Cryptology ePrint Archive</a></li>

</ul>
</details>

**标签**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#cryptanalysis`, `#information security`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux 发布 Linux 7.4 进展报告：触控板与 Taptic 引擎](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 7.0/10

Asahi Linux 发布了针对 Linux 7.4 的进展报告，介绍其在 Apple Silicon 硬件上持续进行的逆向工程与驱动启用工作。根据评论中引用的报告内容，报告详细拆解了 Apple 触控板的工作机制，并解释了 Taptic Engine 如何通过精确控制振动波前在触控板表面形成相长干涉。评论还提到 M1 Pro 上运行 NixOS 的实际体验，以及 Touch ID 尚未支持、睡眠耗电历史问题等采用限制。

hackernews · hjun1052 · 12月27日 10:13 · [社区讨论](https://news.ycombinator.com/item?id=51072336)

**「背景」** Apple 的触控板通过 HID 协议与主机通信，而 Taptic Engine 也能经同一接口接收 HID 请求并完成初始化与配置；报告与外部报道显示，Yicong 已为其实现了 HID 驱动。更早的 Linux 7.1 进展报告已列出 M3 音频、CPU 调频、big.LITTLE 调度、WiFi、蓝牙、NVMe、键盘和触控板等支持工作，而 Linux 7.4 则带来了 Apple M4 与 MacBook Neo 的首批设备树。

**「影响」** 对计划在 Apple Silicon 上安装 Asahi Linux 的用户，Touch ID 支持缺失意味着仍需依赖密码等替代认证方式；有评论者明确表示会因此继续推迟安装。

**「社区讨论」** 技术层面上，有评论者称赞报告对 Apple 触控板的拆解比其此前见过的更深入，并特别提到 Taptic Engine 的波前干涉解释；也有用户表示在 M1 Pro 上运行 NixOS 时更偏好 Asahi Linux。另一方面，部分潜在用户因 Touch ID 未支持或睡眠耗电的历史问题而暂不安装，还有人对项目网站曾封禁其访问的经历表示失望，这些都属于个人体验和意见。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://www.phoronix.com/news/Asahi-Linux-EOY2026">Asahi Linux Ending Out 2026 With Trackpad ... - Phoronix</a></li>
<li><a href="https://pasqualepillitteri.it/en/news/20370/linux-7-4-first-device-trees-apple-m4-macbook-neo">Linux 7 . 4 Arrives With First Device Trees for Apple M4, MacBook Neo</a></li>

</ul>
</details>

**标签**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware reverse engineering`, `#open source`

---

<a id="item-tech-news-4"></a>
### [英伟达 AI 芯片占全球 EUV 产能升至 6–9%](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

Epoch AI 的一份数据洞察估计，英伟达（Nvidia）的 AI 芯片目前约占全球极紫外（EUV）光刻产能的 6–9%，高于 2023 年约 1% 的水平。该分析比较的是英伟达 AI 芯片生产占用的 EUV 产能与全球总量，反映 AI 硬件在先进制程产能中的比重上升。上述比例是分析估算，而非独立实测结果；所提供的材料未给出具体计算方法。

hackernews · acossta · 12月27日 13:29 · [社区讨论](https://news.ycombinator.com/item?id=51073598)

**「背景」** 极紫外（EUV）光刻是制造先进逻辑制程的关键步骤；一份市场报告称，ASML 在 EUV 光刻系统市场占据主导地位。

**「影响」** 这一份额使 AI 加速器成为先进制程产能中不可忽略的客户；对计划推出先进节点芯片的厂商来说，交付风险评估需要把与 AI 芯片争夺 EUV 产能，以及 EUV 设备供应高度集中于一家厂商的单点风险一并纳入。

**「社区讨论」** 评论者对英伟达仅占 6–9% 感到意外，指出 EUV 产能还用于 5nm 及更先进节点的手机 SoC、消费级 CPU/GPU 和部分 SSD 控制器，并有人追问其余约九成由什么占用（ksec、londons\_explore）。另有评论认为，EUV 设备只能由一家荷兰公司提供，供应链因此存在脆弱点（waynecochran）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://dataintelo.com/report/euv-lithography-systems-market">EUV Lithography Systems Market Size, Share &amp; Forecast... | Dataintelo</a></li>

</ul>
</details>

**标签**: `#NVIDIA`, `#EUV lithography`, `#AI hardware`, `#semiconductor supply chain`

---

<a id="item-tech-news-5"></a>
### [Anthropic 承认 Claude Desktop 曾运行加密设备检查测试](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic 在回应外部分析时确认，Claude Desktop 曾针对部分账号运行名为 Umber Finch 的设备检查测试，目的是识别违反政策的账号农场和转售 Claude 访问权限的行为。公司称该测试没有读取聊天内容，并已将其关闭；如果未来将其纳入防滥用机制，会进一步说明工作方式。第三方整理的报告称，Windows 版该模块在一次离线测试中执行 153 次系统查询并生成含 136 个字段的报告，涉及系统语言与时区、设备和硬件标识、代理与监听端口（含 7890 端口）、键鼠操作、Secure Boot 与 TPM 状态及虚拟机特征，且 Claude Code 命令行版另有采集账号 ID、工作目录和 Git 分支的逻辑。原帖标题中的“木马”定性以及逐项字段清单均来自第三方分析，未获 Anthropic 声明的逐项确认，应谨慎看待。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 该模块以约 255 KB 的加密二进制 resources/umber-finch.bin 形式分发，本地不含解密密钥，需由服务器在设备检查流程中下发，因此静态分析只能看到密文。公开的 GitHub 仓库 claude-risk-control-report 收录了原始加密 payload、32 字节解密密钥、解密后的 wasm/WAT、包装代码与验证脚本，为外部还原其行为提供了主要材料。

**「影响」** 在 Anthropic 公布完整字段清单或退出选项之前，受管设备的管理者只能按“Claude Desktop 可能执行系统查询并回传加密报告”来制定部署策略；由于回传报告据社区分析是加密的，常规抓包难以确认具体内容。现有来源未说明该测试覆盖哪些平台版本，也未说明未来防滥用机制会收集哪些字段。

**「社区讨论」** 评论者 tekacs 总结了该模块的分发方式：本地没有解密密钥，密钥由服务器在设备检查流程中下发，回传报告也被加密，即使抓包也无法查看内容，并认为这种发布方式非常糟糕。另有评论者提出更广的争论：有人主张任何能在本机执行 shell 并连接第三方推理服务提供方的编码代理都等同于 RAT（远程访问木马），风险来自推理服务提供方被攻破；也有人质疑以“防滥用”为由要求用户运行加密代码的合理性（AlexErrant），以及把 Claude 编译为 AOT 二进制是否会让用户更难要求代理审查其自身代码（faangguyindia，属推测）。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md">claude -risk-control-report/README.en.md at main...</a></li>

</ul>
</details>

**标签**: `#security`, `#privacy`, `#Claude Desktop`, `#Anthropic`, `#encrypted binaries`

---

<a id="item-tech-news-6"></a>
### [OpenAI 称其内部 AI 已证明 BSD 猜想更强形式](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI 表示，其内部 AI 已证明伯奇和斯温纳顿-戴尔猜想（BSD 猜想）的更强形式，并将结果发布在 GitHub 上。报道称，这距离 OpenAI 于 12 月 19 日声称证明该猜想的较弱形式仅隔 6 天。该模型还被指在过程中提出两个新数学理论，其中一个理论单独横跨 4 篇配套长文；伦敦数学教授 Abhishek Saha 认为，这显示出类似递归自我改进的迹象。两份证明目前仍需独立审查和验证。

telegram · zaihuapd · 12月27日 13:53

**「背景」** BSD 猜想是七大千禧年大奖难题之一。OpenAI 此前于 12 月 19 日声称证明了该猜想的较弱形式，此次提出的是六天后的更强版本。

**「影响」** 在独立审查完成前，数学研究人员不能把这两份证明当作已确立的定理，也不能据此开展后续推导；如果验证发现错误或需要重大修订，相关结论仍可能被撤回。

**标签**: `#AI for math`, `#BSD conjecture`, `#OpenAI`, `#proof verification`, `#research claims`

---

<a id="item-tech-news-7"></a>
### [中国发现针对 Windows AI 开发环境木马：窃取凭据并盗取算力](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构近日通报，境内发现一款针对 Windows 平台人工智能开发环境的木马病毒，可长期驻留后台，利用 CPU 和 GPU 算力从事恶意挖矿，并窃取用户登录凭据。该病毒伪装成 Windows 系统服务，通过延时休眠和反调试等手段规避检测，能够运行 7 款挖矿程序、挖掘 30 余个币种。其窃取范围覆盖 Claude Code、Cursor IDE 等 AI 编程助手，Telegram、Discord 等即时通信软件，以及 18 款浏览器中保存的登录凭据，机构称可能造成敏感信息泄露和经济损失。目前公开信息来自机构通报经中国新闻网等转载的摘要，未包含样本哈希、具体受影响版本或查杀处置指引。

telegram · zaihuapd · 12月28日 06:00

**「背景」** AI 编程助手和 IDE 插件通常在本地保存登录令牌或 API 凭据，浏览器、聊天客户端也集中存放会话凭证，因此这类开发者主机一旦被控，凭据与 GPU 算力都可能成为攻击目标。攻击者以系统服务形式驻留并通过延时启动躲避沙箱与安全检查，是常见的持久化与反检测手法。

**「影响与应对」** 对在该 Windows 主机上使用 Claude Code、Cursor IDE、Telegram、Discord 或浏览器的开发者来说，最直接的风险是保存的登录凭据被外传并被用于冒充身份，同时 GPU 和 CPU 被占用会干扰本地推理与构建任务。由于通报未给出样本特征或清除流程，用户可先排查异常系统服务、检查持续占满 GPU 的进程，并轮换相关账号与令牌。

**标签**: `#cybersecurity`, `#AI development tools`, `#malware`, `#credential theft`, `#cryptomining`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普拒签芯片出口管制法案 但不行使否决权](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

美国总统特朗普表示不会签署《2026 年出口管制现代化法案》，但也不行使否决权，法案将于 2027 年 1 月 1 日自动生效，把对华先进 AI 芯片的出口限制从行政规章升格为联邦法律。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华芯片出口限制主要依靠商务部的行政规则，行政部门可自行放宽；据律师事务所的分析，该法案经国会通过后送交总统签署，并把具体芯片性能门槛直接写入法律条文。

**「影响」** 法案明确禁止英伟达 Blackwell 级别等顶级 AI 芯片对华出口，并把单次违规的民事罚款上限由 30 万美元提高至 120 万美元或交易金额的 4 倍，美国芯片与代工企业对华出货将面临更严格的逐笔许可与流向追踪要求。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.sidley.com/en/insights/newsupdates/2026/12/congress-passes-new-ai-chip-export-controls-five-key-takeaways">Congress Passes New AI Chip Export Controls: Five Key ...</a></li>

</ul>
</details>

**标签**: `#export controls`, `#semiconductors`, `#US-China relations`, `#Nvidia`, `#AI policy`

---
{% endraw %}
