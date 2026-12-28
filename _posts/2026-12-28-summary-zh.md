---
layout: default
title: "Horizon Summary: 2026-12-28 (ZH)"
date: 2026-12-28
lang: zh
---

{% raw %}
> 从 81 条内容中筛选出 10 条重要资讯。

---

**科技新闻**
1. [Claude Desktop 加密模块引发木马指控](#item-tech-news-1) ⭐️ 8.0/10
2. [Claude 桌面版内置检查模块被曝执行 153 次系统查询](#item-tech-news-2) ⭐️ 8.0/10
3. [中国首部人工智能法草案提请全国人大常委会初次审议](#item-tech-news-3) ⭐️ 8.0/10
4. [红队自主黑客智能体 Decepticon 登上 GitHub 趋势榜](#item-tech-news-4) ⭐️ 7.0/10
5. [JSON Huang：GPU 上的并行 JSON 解析算法](#item-tech-news-5) ⭐️ 7.0/10
6. [特朗普拒签芯片出口管制法案，法案仍将于 2027 年生效](#item-tech-news-6) ⭐️ 7.0/10
7. [中国发现针对 Windows AI 开发环境的木马病毒](#item-tech-news-7) ⭐️ 7.0/10

**科技博客**
1. [vLLM Ascend：从厂商分支到原生硬件插件](#item-tech-blog-1) ⭐️ 7.0/10

**体育**
1. [凯杰尔查首马破两小时 慢 11 秒获第二](#item-sports-news-1) ⭐️ 9.0/10
2. [格里夫斯成首位晋级 PDC 世锦赛 16 强的女性](#item-sports-news-2) ⭐️ 9.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Claude Desktop 加密模块引发木马指控](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 8.0/10

Hacker News 上一场讨论聚焦 Claude Desktop 据称内置约 255 KB 的加密二进制 \`resources/umber-finch.bin\`，本地不含解密密钥，只有 Anthropic 在服务端启用开关后才通过 \`/device\_check\_token\` 下发密钥。评论者称，该模块解密后可枚举设备数据并把加密报告回传，因而即使用户检查网络流量也难以判断其内容。所谓“木马”的定性未在给定材料中得到独立证实，争议核心是使用该桌面客户端的用户无法审计客户端实际执行和发送了什么。

hackernews · stefan\_ · 12月28日 02:32 · [社区讨论](https://news.ycombinator.com/item?id=51080837)

**「背景」** 这套机制的关键在于把可审查性移到服务端：据外部报道，用户登录后 Claude Desktop 调用 \`device\_check\_token\`，响应携带密钥，将文件解密为一个小型 WebAssembly 程序（tool-2-1）。HN 讨论中的说法称，该程序随后在内存中运行、枚举设备数据并加密回传，使本地文件和网络流量都不再直接暴露逻辑（tool-2-2）。

**「影响」** 据 India Today 报道，研究者曝光 Claude Desktop 对硬件、网络和工作场所信息等约 130 项 PC 细节的检查后，Anthropic 已停用这项有限的反欺诈测试（tool-3-2）。对个人和企业用户而言，现实动作是核查客户端采集范围，并在隐私或合规审批中决定是否继续部署。

**「社区讨论」** 评论者 tekacs 认为，即使回传数据并非恶意，服务端下发密钥并用加密流量隐藏模块行为也是不可接受的发布方式；AlexErrant 质疑 Anthropic 以“好人”自我叙事弱化透明性要求，Humans 则提醒任何拥有 shell 权限并接入第三方推理服务的 Claude Code 类 harness 都构成类似风险。faangguyindia 还猜测 Anthropic 收购 Bun 与把 Claude 编译为 AOT 二进制、增加审查难度有关，但这些属于社区观点而非已证实结论。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://officechai.com/ai/anthropic-accused-of-hiding-malware-and-spyware-on-claude-desktop-after-users-discover-umber-finch-module/">Anthropic Accused Of Hiding Malware And Spyware On Claude ...</a></li>
<li><a href="https://news.ycombinator.com/item?id=51080837">Anthropic engineer confirms putting a trojan in Claude Desktop</a></li>
<li><a href="https://www.indiatoday.in/technology/news/story/anthropic-caught-secretly-checking-130-pc-details-on-claude-desktop-and-now-turns-it-off-3069816-2026-12-28">Anthropic caught checking 130 PC details on Claude Desktop ...</a></li>

</ul>
</details>

**标签**: `#AI security`, `#Privacy`, `#Anthropic`, `#Claude Desktop`, `#Encrypted binaries`

---

<a id="item-tech-news-2"></a>
### [Claude 桌面版内置检查模块被曝执行 153 次系统查询](https://x.com/WildVariable01/status/2137028909870858703) ⭐️ 8.0/10

据科技类 Telegram 频道转载的分析，Anthropic 的 Windows 版 Claude Desktop 内置一个名为 Umber Finch 的设备检查模块；在离线测试中，该模块执行了 153 次系统查询，并生成包含 136 个字段的报告。采集内容包括系统语言与时区、设备唯一标识、硬件信息、代理设置与监听端口（其中会探测 7890 端口，即 Clash 等代理内核常用端口）、键鼠操作、安全启动与 TPM 状态以及虚拟机特征；此外，Claude Code 命令行版还有另一套采集逻辑，会读取账号 ID、工作目录和 Git 分支等。Anthropic 已承认这项测试，称其针对部分 Claude Desktop 账号，目的是识别账号农场，以及转售 Claude 访问权限的违规人员，并表示该测试未读取聊天内容，相关测试已经关闭。该消息源自聚合频道，尚未包含完整技术报告。

telegram · zaihuapd · 12月28日 03:28

**「背景」** 外部报道显示，Umber Finch 是 Windows 版 Claude Desktop 中的一个加密设备检查模块；它由一名使用 WildVariable01 昵称的研究者在 GitHub 上发布逆向工程报告后被发现。该报告统计出 153 次系统查询和 136 个字段的报告规模。

**「影响」** 对于在受管 Windows 设备上运行 Claude Desktop，或通过代理、虚拟机访问的用户和管理员来说，这些查询涉及代理端口、TPM、Secure Boot 和虚拟机特征等设备指纹，足以识别单台设备，或干扰网络层匿名性的判断；Anthropic 表示，若未来把这项测试纳入防滥用机制，会进一步说明其工作方式，但目前公开信息中未给出可让管理员提前评估的检测范围或配置方式。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.indiatoday.in/technology/news/story/anthropic-caught-secretly-checking-130-pc-details-on-claude-desktop-and-now-turns-it-off-3069816-2026-12-28">Anthropic caught secretly checking 130 PC details on Claude Desktop ...</a></li>
<li><a href="https://www.neowin.net/news/claude-desktop-quietly-ran-hidden-system-checks-on-users-pcs/">Claude Desktop quietly ran hidden system checks on users... - Neowin</a></li>
<li><a href="https://officechai.com/ai/anthropic-accused-of-hiding-malware-and-spyware-on-claude-desktop-after-users-discover-umber-finch-module/">Anthropic Accused Of Hiding Malware And Spyware On Claude ...</a></li>

</ul>
</details>

**标签**: `#AI Privacy`, `#Anthropic Claude`, `#Telemetry`, `#Security Research`, `#Anti-Abuse`

---

<a id="item-tech-news-3"></a>
### [中国首部人工智能法草案提请全国人大常委会初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 8.0/10

《中华人民共和国人工智能法（草案）》12 月 28 日提请十四届全国人大常委会第二十六次会议初次审议，这是中国首部人工智能法草案。草案共 6 章 81 条，就人工智能发展、治理和国际合作作出规定，并为各行业应用发展预留制度空间。草案要求建立人工智能协调机制、构建覆盖全生命周期的安全风险防治体系，并建立分级分类治理机制和动态适应的监管体系，同时对不履行安全义务、导致安全风险或严重后果的行为明确了法律责任。目前草案仅进入初次审议，条文仍为框架性规定，尚未生效。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 按中国立法程序，法律草案一般需经全国人大常委会多次审议后才交付表决，因此此次初审只是立法流程的起点。草案提出的分级分类治理、动态适应监管等安排目前仍是原则性条款，具体义务范围、分级标准和配套细则尚待后续审议与配套立法明确。

**「影响」** 对于在中国境内运营的人工智能企业，草案将不履行安全义务并导致安全风险或严重后果与法律责任直接挂钩，意味着安全义务将从政策要求上升为法条层面的约束。不过由于当前文本仅有框架性条款、配套标准与细则尚未出台，企业暂时无法据此评估具体合规成本，需要跟踪后续审议中条文的增删与细化。

**标签**: `#AI regulation`, `#China`, `#AI governance`, `#legislation`, `#technology policy`

---

<a id="item-tech-news-4"></a>
### [红队自主黑客智能体 Decepticon 登上 GitHub 趋势榜](https://github.com/BitterSecurity/Decepticon) ⭐️ 7.0/10

BitterSecurity 的 Python 仓库 Decepticon 登上 GitHub 每日趋势榜，项目将自身描述为“面向红队的自主黑客智能体”；榜单条目显示其累计 26,905 个星标、当日新增 1,547 个。该条目只给出定位、编程语言和星标数据，没有披露版本、具体功能或实测结果，因此其能力主张仍属未经独立验证的仓库描述。对关注红队自动化的读者来说，这是一项高关注度的开源项目，但不能仅凭趋势榜和星标数推断其实际效果。

github · BitterSecurity · 12月28日 12:54

**「背景」** 据 Bitter Security 的 GitHub 组织页面，该组织将相关工作概括为“自主红队多智能体”；Decepticon 官网则称，该产品在用户批准的范围内协调专用智能体、工具、基础设施和证据。上述均为项目方自述，可作为理解该仓库定位的背景，而非独立能力验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/BitterSecurity">Bitter Security - GitHub</a></li>
<li><a href="https://decepticon.red/">Decepticon</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#cybersecurity`, `#red team`, `#Python`, `#open source`

---

<a id="item-tech-news-5"></a>
### [JSON Huang：GPU 上的并行 JSON 解析算法](http://chunkofcoal.com/posts/gpu-json/) ⭐️ 7.0/10

《JSON Huang》介绍了一种在 GPU 上解析 JSON 的并行算法，作者还借此展示名为 pleasant 的项目。作者在评论中表示，收到不少与 simdjson 对比的请求，目前正在本地优化解析器，目标是在原始吞吐量和能效两方面都超过 simdjson，并用 graph.profile\(\) 定位计算图各阶段的 GPU 耗时。所给评论只描述了这些优化目标和工具，没有给出已完成、计入数据传输开销的对比结果。

hackernews · matthewmatthew · 12月27日 16:51 · [社区讨论](https://news.ycombinator.com/item?id=51075712)

**「背景」** 并行前缀和（prefix sum）等扫描原语，是把原本需要顺序累计的标记计数和位置计算并行化的基础。Raph Levien 早在 2018 年就讨论过在 GPGPU 上解析 JSON，并在 2020 年提出“stack monoid”来概括这类解析所需的并行原语；这些工作为理解 JSON Huang 的并行扫描方法提供了直接背景。

**「影响」** 对考虑把 JSON 解析放到 GPU 上的开发者，关键不是单独看解析吞吐，而是看文档大小、批量规模以及结果是否留在 GPU：评论指出小文档的收益会被传输开销抵消，而计入数据搬运后仍能满足阈值时 GPU 才可能有利。

**「社区讨论」** 评论者 cyber\_kinetist 质疑新颖性，认为该方法与 Raph Levien 约八年前的 GPGPU JSON 解析工作及后来的“stack monoid”高度相似。另一位评论者 ashvardanian 则报告，StringZilla v6 的发布候选版已包含 CPU SIMD 与 NVIDIA、AMD、Apple GPU 后端，他正用它把 UStore 中类似行存的自由格式 JSON 文档经 io\_uring、SPDK 或 cuFile 暂存到 GPU，以连接 OLTP 与 OLAP 分析。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://sonto.tech/articles/gpu-compute-shaders-parse-json-in-parallel-bypassing-cpu/">GPU compute shaders parse JSON in parallel, bypassing CPU | Sonto</a></li>

</ul>
</details>

**标签**: `#GPU computing`, `#JSON parsing`, `#parallel algorithms`, `#performance engineering`, `#simdjson`

---

<a id="item-tech-news-6"></a>
### [特朗普拒签芯片出口管制法案，法案仍将于 2027 年生效](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 7.0/10

据 AP News 报道，美国总统特朗普拒绝签署《2026 年出口管制现代化法案》，称其“没有必要”且损害美中关系，但他不行使否决权，法案将于 2027 年 1 月 1 日自动生效。根据该报道对法案内容的概述，法案把英伟达 Blackwell 级等高端 AI 芯片的对华出口限制，以及总处理性能、DRAM 带宽等性能门槛，从行政规则升级为联邦法律，并将监管扩展至云端算力租赁、代工产能、第三国转运、盟友设备维护和“模型蒸馏”。报道概述还称，受控芯片对华及澳门的累计出货量不得超过其在美国境内交付量的 50%，单次违规民事罚款上限从 30 万美元提高到 120 万美元，或交易金额的 4 倍。

telegram · zaihuapd · 12月28日 01:01

**「背景」** 此前美国对华先进芯片限制主要依赖商务部的行政规章，总统或行政部门对具体门槛和许可放行有较大裁量空间。新法案把相关限制写入联邦法律，意在使未来放宽管制必须经过国会修法，而非由行政部门单方面调整。

**「影响」** 美国芯片厂商、晶圆代工厂及提供受控芯片云算力的服务商将面临逐笔许可和国会提前 15 天审查，向中国实体提供远程算力也需纳入许可管理；企业需据此调整对华出货、产能分配和云服务合规安排。

**标签**: `#半导体出口管制`, `#AI芯片`, `#美国政策`, `#供应链安全`, `#云计算`

---

<a id="item-tech-news-7"></a>
### [中国发现针对 Windows AI 开发环境的木马病毒](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

中国国家计算机病毒应急处理中心等机构通报，境内发现一款针对 Windows 平台人工智能开发环境的木马病毒。该程序伪装成 Windows 系统服务并长期驻留后台，通过延时休眠和反调试手段规避检测，可调用本机 CPU 与 GPU 算力运行 7 款挖矿程序、挖掘 30 余个币种的虚拟货币。它还会窃取 Claude Code、Cursor IDE 等 AI 编程助手、Telegram 和 Discord 等即时通信软件以及 18 款浏览器中保存的登录凭据，可能导致敏感信息泄露。

telegram · zaihuapd · 12月28日 06:00

**「背景」** 该通报由国家计算机病毒应急处理中心和计算机病毒防治技术国家工程实验室依托“国家计算机病毒协同分析平台”发布，属于针对境内 Windows 用途环境的定向威胁预警，而非某款商用产品被曝光的漏洞事件。

**「影响」** 在受影响开发环境中使用 Claude Code、Cursor IDE 或浏览器保存凭据的开发者，应将相关账号视为可能已泄露并更换密码或令牌；同时可留意主机在空闲时 CPU/GPU 占用异常升高的情况，因为该病毒正是借此盗用算力挖矿。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://cn.chinadaily.com.cn/a/202612/28/WS6b31f9c9e4b0e14252fd38fd.html">我国境内发现针对人工智能开发环境的木马病毒 - 中国日报网</a></li>

</ul>
</details>

**标签**: `#malware`, `#AI development`, `#cybersecurity`, `#credential theft`, `#cryptomining`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM Ascend：从厂商分支到原生硬件插件](https://vllm.ai/blog/2026-12-28-vllm-ascend-hardware-plugin) ⭐️ 7.0/10

rss · vLLM Blog · 12月28日 00:00

**「背景」** 作者所在的 Ascend 团队希望升腾 NPU 原生运行 vLLM，避免维护滞后分支或在核心代码中散落设备判断；2025 年 5 月的阶段报告虽已证明 out-of-tree 插件可干净启动，但 V1/VLM 成熟度、深度钩子、原生性能和跨版本稳定性仍未解决。

**「方案」** 文章称，当前架构把服务、调度和共享模型留给上游 vLLM，而把 Ascend 运行时、前沿模型定义、融合算子、定制 KV cache、静态图和通信留在 vllm-ascend：vllm.platform\_plugins 延迟发现 NPUPlatform，vllm.general\_plugins 在每个子进程注册连接器、权重加载器、性能钩子和 ModelRegistry 项，再由配置钩子注入量化、KV dtype、调度器与图模式。为让共享模型直接获得 NPU 融合，团队借助 get\_attn\_backend\_cls/get\_moe\_backends、@CustomOp.register\_oot、PluggableLayer 和 Triton 分发器：例如 MMEncoderAttention 让数十个视觉/音频模型复用一份 NPU 实现，MLA 包装层可把未拆分张量交给融合的 npu\_kv\_rmsnorm\_rope\_cache，gumbel\_sample 等非模块核则按对象身份重绑定，避免广泛 monkey-patch。KV cache 由 dtype handler、异构 KVCacheSpec 和 AscendKVCacheConfigBuilder 描述多组件页、PA\_NZ 布局及分层/卸载放置，同时保留上游块预算；图执行通过 BreakableACLGraphWrapper 与支持原地参数刷新的 UpdatableGraph 接入。作者强调，临时补丁按加载阶段管理并登记退役计划，Day-0 体外模型与稳定后上游化双轨并行，CI 则以静态 AST 接口分析和“固定版本+上游 main”双基线测试守住兼容；Model Runner V2 的数据就绪与同步时序契约仍是开放问题，文中性能主张未附量化测量。

**「启示」** 全文的落点是：硬件插件要把扩展点放在足够窄且稳定的边界，并用可退役补丁与跨库 CI 把 Day-0 交付转化为长期上游契约，而非积累分支债务。作者也指出，下一阶段的关键难点已从算子接入转向运行时数据就绪与同步语义。

**标签**: `#vLLM`, `#Ascend NPU`, `#hardware plugins`, `#KV cache`, `#compatibility CI`

---

## 体育

<a id="item-sports-news-1"></a>
### [凯杰尔查首马破两小时 慢 11 秒获第二](https://www.bbc.co.uk/sport/athletics/articles/cr868d6wg9w3o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 9.0/10

约米夫·凯杰尔查（Yomif Kejelcha）在马拉松首秀中突破了男子两小时大关，但他比那名已经载入史册的选手慢了 11 秒。

rss · BBC Sport · 12月28日 11:14

**「背景」** 背景资料显示，萨巴斯蒂安·萨韦（Sabastian Sawe）在 2026 年伦敦马拉松跑出 1 小时 59 分 30 秒，成为首位在符合纪录条件的比赛中突破两小时大关的选手；凯杰尔查同场以 1 小时 59 分 41 秒获得第二。更早之前，埃利乌德·基普乔格曾在 2019 年的非正式挑战赛中跑进两小时，但该赛事不属于符合纪录条件的比赛。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Two-hour_marathon">Two-hour marathon - Wikipedia</a></li>
<li><a href="https://marathonhandbook.com/who-is-yomif-kejelcha/">Who Is Yomif Kejelcha? The Ethiopian Who Broke 2 Hours On His ...</a></li>

</ul>
</details>

**标签**: `#Athletics`, `#Marathon`, `#Yomif Kejelcha`, `#Two-hour barrier`, `#Record`

---

<a id="item-sports-news-2"></a>
### [格里夫斯成首位晋级 PDC 世锦赛 16 强的女性](https://www.bbc.co.uk/sport/darts/articles/cvj665rwz70wo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 9.0/10

在 PDC 世界飞镖锦标赛中，比尤·格里夫斯（Beau Greaves）以 4-2 战胜杰克·德拉顿（Jack Drayton）。她因此成为首位晋级该赛事 16 强的女性选手。

rss · BBC Sport · 12月27日 23:45

**「背景」** 此前她在本届赛事首轮击败八号种子詹姆斯·韦德，成为继法伦·舍洛克之后第二位赢得 PDC 世锦赛比赛的女性选手。报道称，这位三届女子世界冠军首盘平均分达到 103，随后被首次参赛的德拉顿追平。比赛于 12 月 27 日在伦敦亚历山德拉宫举行。

**「下一步」** 据相关报道，格里夫斯下一轮将对阵前冠军罗布·克罗斯。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2027_PDC_World_Darts_Championship">2027 PDC World Darts Championship - Wikipedia</a></li>
<li><a href="https://www.bbc.com/sport/darts/articles/cvj665rwz70wo">PDC World Darts Championship results: Beau Greaves ... - BBC Sport</a></li>
<li><a href="https://www.straitstimes.com/sport/darts-greaves-becomes-first-woman-to-reach-last-16-at-world-championship">Beau Greaves makes PDC World Darts history | The Straits Times</a></li>
<li><a href="https://mkniralo.com/articles/beau-greaves-first-woman-pdc-world-championship-last-16-2026/">Greaves Beats Drayton to Reach Last 16, a First for a Woman</a></li>

</ul>
</details>

**标签**: `#Darts`, `#PDC World Championship`, `#Beau Greaves`, `#Jack Drayton`, `#Women's Darts`

---
{% endraw %}
