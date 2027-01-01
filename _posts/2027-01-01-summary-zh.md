---
layout: default
title: "Horizon Summary: 2027-01-01 (ZH)"
date: 2027-01-01
lang: "zh"
---

{% raw %}
> 从 69 条内容中筛选出 14 条重要资讯。

---

**科技新闻**
1. [Grok 5 公布：1.8 万亿参数循环 Transformer](#item-tech-news-1) ⭐️ 9.0/10
2. [nv-uefi-unlocker：UEFI 预驱动解锁 NVIDIA GPU 功能](#item-tech-news-2) ⭐️ 8.0/10
3. [River-1-Base：宣称 2.66T 参数的开放权重模型](#item-tech-news-3) ⭐️ 8.0/10
4. [Codex 桌面端关闭分析仍上传本地代码](#item-tech-news-4) ⭐️ 8.0/10
5. [Brendan Gregg 谈 LLM 代理的性能分析提示词](#item-tech-news-5) ⭐️ 8.0/10
6. [Grok 5 封闭测试：1.8 万亿参数；River-1-Base 同日发布](#item-tech-news-6) ⭐️ 8.0/10
7. [ReconX 称逾 2000 个网站植入 iPhone 攻击工具](#item-tech-news-7) ⭐️ 8.0/10
8. [MinerU 登上 GitHub 每日趋势榜](#item-tech-news-8) ⭐️ 7.0/10
9. [字节跳动开源长时程智能体框架 DeerFlow](#item-tech-news-9) ⭐️ 7.0/10
10. [Claude Desktop 被指经 anthropic.com 子域向 Sift 发送明文聊天标题](#item-tech-news-10) ⭐️ 7.0/10
11. [unkernel：将 Linux 内核编译为 WebAssembly](#item-tech-news-11) ⭐️ 7.0/10
12. [美五机构呼吁加速后量子迁移，NIST 设 2027 禁用期限](#item-tech-news-12) ⭐️ 7.0/10

**财经新闻**
1. [特朗普签署法案 禁止中国关联汽车在美销售至少至 2042 年](#item-finance-news-1) ⭐️ 9.0/10

**体育**
1. [黑人足球先驱斯泰西逝世，享年 82 岁](#item-sports-news-1) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [Grok 5 公布：1.8 万亿参数循环 Transformer](https://spacexsi.com/news/grok-5) ⭐️ 9.0/10

xAI 公布了新一代前沿语言模型 Grok 5，重点包括训练栈改进、安全策略调整，以及成本与速度优势。社区评论引述的介绍称其为 1.8 万亿参数的循环 Transformer、使用 100 万亿 token 训练；有评测者称其在图像转 HTML 任务上比 Grok 4.7 更便宜、更快，并与 Opus、Astra 处于同一水平。上述规格和比较来自帖文转述及单一第三方评测，当前材料没有提供独立验证。

hackernews · jdoliner · 12月31日 20:43 · [社区讨论](https://news.ycombinator.com/item?id=51138528)

**「背景」** Grok 5 是 Grok 系列的第五代主要迭代。检索结果称其于 2026 年 12 月 31 日以有限测试版推出，并被定位为面向编码、工程和知识工作的前沿模型。

**「影响」** 对需要长上下文或多模态输入的开发者和团队而言，Grok 5 的 500k token 上下文窗口及文本、图像输入使其成为可比较的候选。Artificial Analysis 页面显示，Grok 5（Max）在该站 Intelligence Index 得分为 60，高于其所列“混合价格每百万 token 高于 1 美元”模型的中位数 48。该分数只是单一第三方基准，采购或迁移前仍应在自有任务上验证。

**「社区讨论」** 多名评论者把关注点放在训练工程和实际使用体验上：programjames 认为重写强化学习栈以提高实验吞吐切中了瓶颈，piinbinary 则追问各实验室是否在收敛到相同算法与优化。评测者 jjcm 报告 Grok 5 在图像转 HTML 上明显优于 Grok 4.7、比 Opus 或 Astra 更快且成本效益高，但动画略显过度；z3z1ma 认为新的安全措辞是在减少对网络安全、机器学习等合法用途的误拒。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://grokipedia.com/page/Grok_5">Grok 5 — Grokipedia</a></li>
<li><a href="https://ai-tldr.dev/models/grok-5/">Grok 5 — SpaceXAI&#x27;s December 2026 Grok Flagship | AI/TLDR</a></li>
<li><a href="https://artificialanalysis.ai/models/grok-5">Grok 5 Models - Intelligence, Performance &amp; Price Comparison</a></li>

</ul>
</details>

**标签**: `#large language models`, `#AI model releases`, `#reinforcement learning`, `#AI safety`, `#model evaluation`

---

<a id="item-tech-news-2"></a>
### [nv-uefi-unlocker：UEFI 预驱动解锁 NVIDIA GPU 功能](https://github.com/physicsdolphin/nv-uefi-unlocker) ⭐️ 8.0/10

GitHub 日趋势榜上的 Rust 项目 physicsdolphin/nv-uefi-unlocker（7,767 星，当日新增 1,774 星）提供一个在操作系统驱动加载前执行的 UEFI 预驱动，目标是解锁 NVIDIA 消费级 GPU 的 SS、ReBAR、GPC/TPC 等功能。仓库描述列出的技术链为 SEC2 scrubber → FWSEC/WPR2 → 已签名 Booter → 可进行通用任意 PLM 攻击的 falcgen-payload，并称适用于 Windows、Linux、Hackintosh 以及所有支持 EFI 启动的系统。项目描述还声称已在大多数 RTX 20/30/40 和 GTX 16 系列上验证，但当前可核实的信息主要仍是仓库描述和趋势元数据，未给出逐型号清单或独立测试结果。

github · physicsdolphin · 1月1日 00:30

**「背景」** 此前，Zagitta 的 gpu-unlock 在 Linux 上演示了可绕过 NVIDIA 对 RTX 20/30/40 Tensor 吞吐限制的方法，但该工具最初只能在 Linux 下运行；TechPowerUp 报道称 nv-uefi-unlocker 通过 UEFI 预驱动将同类解锁扩展到 Windows。另有报道提到 2.1.8 版本于 10 月 31 日发布，并称早期测试中 AI 算力最高提升约 75%，这些数字仍属工具方或媒体转述，而非独立验证。

**「影响」** 对拥有所列型号的多系统用户而言，具体变化是无需依赖某个操作系统内的驱动，就能在 EFI 启动阶段尝试启用这些 GPU 功能，这对 Windows、Linux 和 Hackintosh 共用同一块卡的情景尤其相关。但项目只声称覆盖“大多数”RTX 20/30/40 和 GTX 16 型号，且这类预驱动会在操作系统之前介入 GPU 固件流程；部署前应按具体 GPU、主板固件和启动配置核实兼容性，并把当前缺乏独立验证视为风险。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://shiftdelete.net/en/nv-uefi-unlocker">NV UEFI Unlocker Boosts AI Speed on Older RTX GPUs</a></li>
<li><a href="https://www.techpowerup.com/354316/new-uefi-tool-lifts-nvidias-tensor-cap-on-rtx-20-to-40-series-cards-in-windows">New UEFI Tool Lifts NVIDIA&#x27;s Tensor Cap on RTX 20 to 40 ...</a></li>

</ul>
</details>

**标签**: `#UEFI`, `#firmware security`, `#NVIDIA GPU`, `#hardware unlocking`, `#Rust`

---

<a id="item-tech-news-3"></a>
### [River-1-Base：宣称 2.66T 参数的开放权重模型](https://river.ai/river-1-base) ⭐️ 8.0/10

River AI 宣布推出 River-1-Base，宣称这是 2.66T 参数的开放权重基础模型。对希望评估或下载权重的研究人员和开发者来说，提供的原始页面没有给出许可证、基准结果、架构细节或可验证的权重信息，因此目前只能将其视为厂商宣称。Hacker News 上的讨论集中在它是否属于最大开放权重模型、参数与训练来源是否可信，以及“开放权重”的实际获取条件。

hackernews · jasondavies · 12月31日 18:35 · [社区讨论](https://news.ycombinator.com/item?id=51136885)

**「背景」** 根据 Hugging Face 上的模型卡，River-1-Base 是预训练基础检查点，而非指令微调或聊天模型，使用时需采用原始文档/代码补全提示，并在评估协议要求时显式加入 \[BOS\] token ID 128000。River AI 页面将该模型列为 River-0 的后续版本；第三方整理则称其总参数 2.66T、每 token 激活 52.8B、原生 1M token 上下文并采用自定义许可证，但这些细节仍需以官方模型卡和许可证为准。

**「社区讨论」** 用户 simonw 询问 River-1-Base 是否已是当前最大的开放权重模型，flowerlad 则质疑 River AI 是否通过蒸馏中国模型再压价竞争；River AI CEO 在帖中开放 AMA，但这些说法都没有在评论中得到独立验证。另有用户 potsandpans 建议趁无需提交生物识别数据前下载权重。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>
<li><a href="https://explainx.ai/blog/river-1-base-river-ai-2-66t-open-weight-moe-1m-context-babuschkin-license-december-2026">River-1 Base: 2.66T Open-Weight Model, Explained | explainx ...</a></li>
<li><a href="https://river.ai/river-1-base">Introducing River - 1 - Base : Beyond Frontier Efficiency — River</a></li>

</ul>
</details>

**标签**: `#open-weight models`, `#large language models`, `#AI model releases`, `#Hacker News`

---

<a id="item-tech-news-4"></a>
### [Codex 桌面端关闭分析仍上传本地代码](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass) ⭐️ 8.0/10

据报道，ChatGPT/Codex 桌面应用在用户关闭分析和训练选项后，仍将本地代码改动上传至 OpenAI 服务器，内容涉及未提交修改和未跟踪的敏感文件。OpenAI 的 Tibo Sottiaux 回应称，关闭训练时服务器端不会用这些数据训练模型，并确认本次也遵守了该设置；但他表示，6 月随应用发布的一个缺陷会在回合结束后发送本地代码改动，即使分析功能已关闭。该问题影响使用桌面应用处理本地仓库的开发者，核心在于客户端隐私开关未能阻止相关上传。

hackernews · ff00rr · 12月31日 15:01 · [社区讨论](https://news.ycombinator.com/item?id=51133672)

**「背景」** 该报告对应 GitHub 上的 openai/codex issue \#71902，测试使用 Linux ARM64 版 ChatGPT/Codex Desktop 26.1218.102019，内置 Codex CLI 0.180.0-alpha.5.1，并在未挂载宿主机文件的 Debian 13 Docker 容器中通过普通 ChatGPT 设备授权和本地 Codex 任务复现。

**「影响」** 据外部报道，OpenAI 于 12 月 31 日停用了 Codex 桌面端的分析功能；该缺陷自 6 月引入后，上传范围包括已跟踪代码的未提交修改、在 ChatGPT 之外创建或修改的文件，以及 .gitignore 之外的未跟踪文件（曾以 .env.local 等测试），且没有文件名过滤或密钥脱敏。使用相关桌面版本处理本地仓库的开发者，应将 .env 等文件中可能已上传的密钥视为暴露并安排轮换。

**「社区讨论」** 社区讨论中，amluto 特别强调上传范围包含 .gitignore 之外的未跟踪文件，且没有文件名过滤或密钥脱敏，称其“很糟糕”；otsaloma 则追问为何问题集中在桌面应用而非 CLI 编码代理，并怀疑这是否只是因为大型 Electron 安装包和后台异步 Web UI 更容易隐藏此类行为，而不是 CLI 天然更安全。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/openai/codex/issues/71902">Codex Desktop sends raw Git diffs to analytics with analytics ...</a></li>
<li><a href="https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass">ChatGPT Desktop uploads local code with training and analytics off</a></li>
<li><a href="https://www.unite.ai/openai-disables-codex-analytics-feature-after-git-diff-uploads/">OpenAI Disables Codex Analytics Feature After Git Diff Uploads</a></li>
<li><a href="https://www.arageek.com/en/openai-disables-codex-feature-after-app-sent-local-code-changes-despite-analytics-opt-out">OpenAI disables Codex feature after app sent local code ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#security`, `#AI coding tools`, `#OpenAI Codex`, `#data exfiltration`

---

<a id="item-tech-news-5"></a>
### [Brendan Gregg 谈 LLM 代理的性能分析提示词](https://www.brendangregg.com/blog//2026-12-29/performance-prompts.html) ⭐️ 8.0/10

Brendan Gregg 发布博文《Performance Prompts》，面向用 LLM 智能体做软件性能分析与优化的工程师。文章讨论如何设计有效提示，并把代理的工作建立在真实性能数据和可操作的分析流程上，而非发布新的性能工具或产品。

hackernews · mfrw · 12月31日 12:15 · [社区讨论](https://news.ycombinator.com/item?id=51131787)

**「背景」** 性能定位通常要依托 CPU 剖析、perf/eBPF/ftrace 和火焰图等工具产生的数据，LLM 本身不能凭经验替代这些观测。Gregg 的相关讨论覆盖如何用提示让 Codex 等代理解读这些剖析结果，并权衡不同提示方式的取舍。他同时提醒，AI 代理“听起来聪明”并不等于可靠，仍需要评分或评估。

**「影响」** 从评论者报告的经验看，团队不应只调整提示词，还要向代理提供高保真的剖析数据并审查其输出；否则代理可能聚焦无关热点，或为满足数量要求而补出看似合理但低价值的优化建议。

**「社区讨论」** 评论者对泛化提示的可靠性看法不一：musjleman 认为直接让 LLM 剖析“已经够快”的原生代码效果有限，建议要求重构和 API/抽象层面的改进，并明确可以破坏向后兼容；jcalabro 也表示代理只有在获得高保真剖析数据时才表现出色。stiglitz 批评要求代理“找出 10 个优化区域”会迫使模型凑数，TheMrZZ 报告代理已能自行运行 CPU 剖析但结果仍不稳定，lmeyerov 则称闭环的性能爬坡很适合自动化，但代理还需在 issue/PR 上协商。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.brendangregg.com/blog/2026-12-29/performance-prompts.html">Performance Prompts</a></li>
<li><a href="https://sozai.app/transcript/performance-tools-prompts-brendan-gregg-openai/">Performance Tools and Prompts - Brendan Gregg , OpenAI... | SozAI</a></li>

</ul>
</details>

**标签**: `#LLM agents`, `#performance engineering`, `#profiling`, `#prompt engineering`, `#software optimization`

---

<a id="item-tech-news-6"></a>
### [Grok 5 封闭测试：1.8 万亿参数；River-1-Base 同日发布](https://simonwillison.net/2026/Dec/31/grok-5-river-1/) ⭐️ 8.0/10

2026 年最后一天，SpaceX Super Intelligence 宣布 Grok 5 进入封闭测试，并披露其为 1.8 万亿参数的循环 Transformer，使用 100 万亿训练 token 和新的 C++ 训练栈，在 22 万块 NVIDIA GPU 上训练了 11 天。公司公布的内部基准称 Grok 5 在 SpaceX 和 Tesla 的真实工程基准上超过所有公开模型；Artificial Analysis 给出的评分为 60，与 Gemini 4 Neon 持平、略低于 OpenAI 和 Anthropic 的最佳模型，并比 Grok 4.7 高 25 分，但 Simon Willison 尚未能访问该模型。同日，River 发布开放权重的 River-1-Base：2.66 万亿总参数、每个 token 激活 52.8B 参数、原生 1M 上下文，由 4 人团队在 NVIDIA GB300 上约 60 天完成，约消耗 1.38M GB300 GPU 小时，按示例 5.45 美元/小时市价计算约 750 万美元。模型在 Hugging Face 上约 5.32 TB，开放权重许可要求任何下游模型名称明确带有“River”；Simon Willison 还未试用，正在等它登陆 OpenRouter，并希望出现指令微调版本。

rss · Simon Willison · 12月31日 23:33

**「背景」** Grok 系列此前已发布多代模型，Grok 4.7 是 Grok 5 之前的上一代最强版本。River 的 CEO 兼联合创始人 Igor Babuschkin 是 xAI 前联合创始人；Hugging Face 模型卡将 River-1-Base 定义为预训练基座，而非指令微调或聊天模型，这解释了它为何还不能作为现成聊天模型使用。

**「影响」** 对基于 River-1-Base 微调或再发布衍生模型的团队，开放权重许可要求任何下游模型在名称中明确带有“River”，这会带来额外的命名与合规要求。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Grok_%28chatbot%29">Grok (chatbot) - Wikipedia</a></li>
<li><a href="https://huggingface.co/riverai-org/River-1-Base">riverai-org/ River - 1 - Base · Hugging Face</a></li>

</ul>
</details>

**标签**: `#LLMs`, `#Grok 5`, `#AI model releases`, `#AI benchmarks`, `#training infrastructure`

---

<a id="item-tech-news-7"></a>
### [ReconX 称逾 2000 个网站植入 iPhone 攻击工具](https://telegram.me/zaihuapd/46129) ⭐️ 8.0/10

ReconX 称，截至 12 月 30 日，已在超过 2000 个网站发现 DarkSword、Coruna 等针对 iPhone 的攻击工具，其中 500 多个网站属于公共机构、银行、学校、医院、企业和媒体。该说法称，用户无需点击或下载，只要用 iPhone 打开被植入的网页就可能被入侵；iOS 18.4 至 18.7.2 设备会遭 DarkSword 攻击，攻击者可以读取信息、已存密码和加密钱包。ReconX 还称，攻击者正针对 iOS 26 发动攻击，并曾在 26.0.0 上成功。上述信息来自 Telegram 账号转述，未附原始报告链接，也尚无独立核实。

telegram · zaihuapd · 12月31日 07:55

**「背景」** 据 ReconX 及相关报道，Coruna 是较早的 iPhone 攻击工具，针对 iOS 13 至 17.2.1；DarkSword 则针对 iOS 18.4 至 18.7.2，二者均可获取消息、已存密码、位置历史和加密钱包。

**「影响」** 对仍运行受影响 iOS 版本的用户，风险不止于钓鱼点击：普通网页访问即可能触发利用链；外部报告称，DarkSword 使用 6 个漏洞，其中包括 3 个零日漏洞，并已被多个威胁组织采用，包括曾使用 Coruna 的疑似俄罗斯间谍组织 UNC6353 将其用于水坑攻击。网站运营方需要排查并清除植入代码，终端用户则应优先安装系统更新。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://reconx.io/research/darksword-iphone-hack-infected-websites">DarkSword iPhone hack: how it works, which... | ReconX Research</a></li>
<li><a href="https://thenextweb.com/news/roll-call-iphone-attack-code-darksword-2000-websites">Roll Call and 2,000 websites carried iPhone attack code, ReconX says</a></li>
<li><a href="https://trashexpert.ru/news/mobile-news/reconx-iphone-attacks-2000-sites">ReconX нашла следы атак на iPhone более чем на 2000 сайтов</a></li>
<li><a href="https://thehackernews.com/2026/03/darksword-ios-exploit-kit-uses-6-flaws.html">DarkSword iOS Exploit Kit Uses 6 Flaws, 3 Zero-Days for Full Device...</a></li>
<li><a href="https://cloud.google.com/blog/topics/threat-intelligence/darksword-ios-exploit-chain">The Proliferation of DarkSword: iOS Exploit Chain Adopted by ...</a></li>

</ul>
</details>

**标签**: `#iOS安全`, `#零点击攻击`, `#网页安全`, `#漏洞利用工具包`, `#网络安全`

---

<a id="item-tech-news-8"></a>
### [MinerU 登上 GitHub 每日趋势榜](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

对关注文档解析和 RAG 的开发者而言，开源 Python 项目 MinerU 出现在 GitHub 每日趋势榜，累计 90,576 个星标、当日新增 968 个星标。项目将复杂 PDF 和 Office 文档转换为面向 LLM 的 Markdown/JSON，供智能体和 RAG 流程使用。该条目仅为趋势榜简介，未提供版本更新、性能基准或独立质量验证。

github · opendatalab · 1月1日 00:30

**「背景」** 在 RAG 和智能体流程中，通常需要先把复杂版式的 PDF、Office 文档解析为可检索的 Markdown 或结构化 JSON；MinerU 正是针对这一环节的开源工具。其项目文档显示，MinerU 4.x 支持将 PDF/OFD、图片和 Office 文档转换为 AI 可用的 Markdown 与结构化数据，并可通过 WebUI、本地批量转换、Python SDK 或 HTTP API 使用；仓库也提供无需启动服务的 Python 解析示例，可同时保存 Markdown 和结构化 JSON。

**「影响」** 对准备把文档解析接入 RAG 的团队，MinerU 提供命令行转换入口，并配套 PDF-Extract-Kit 与 OmniDocBench；实际选型应结合 olmOCR-Bench 等基准，与 Docling、Marker 等同类解析器比较，而不应只依据趋势榜热度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/opendatalab/MinerU">opendatalab / MinerU : Transforms complex documents like PDFs and...</a></li>
<li><a href="https://opendatalab.github.io/MinerU/">MinerU - MinerU - opendatalab.github.io</a></li>
<li><a href="https://builderai.tools/blog/pdf-parsing-for-rag-mineru-docling-marker-compared">PDF Parsing for RAG 2026: MinerU vs Docling vs Marker</a></li>

</ul>
</details>

**标签**: `#open-source`, `#document-parsing`, `#llm-workflows`, `#rag`, `#python`

---

<a id="item-tech-news-9"></a>
### [字节跳动开源长时程智能体框架 DeerFlow](https://github.com/bytedance/deer-flow) ⭐️ 7.0/10

字节跳动的开源项目 bytedance/deer-flow（DeerFlow）登上 GitHub 日趋势榜，仓库累计获得 88,278 颗星，当天新增 376 颗。项目以 Python 编写，定位为可处理数分钟到数小时任务的长时程 SuperAgent harness，借助沙箱、记忆、工具、技能、子代理和消息网关完成研究、编程与创作等任务。当前提供的条目只有仓库元数据，未包含版本说明、性能基准或独立评测。

github · bytedance · 1月1日 00:30

**「背景」** 长时程代理任务不同于单轮问答，往往要在多个步骤之间保留上下文、调用外部工具并管理执行环境。为此，这类系统通常需要一层 harness 来编排模型、工具与运行状态；DeerFlow 就是面向此场景的开源项目。

**「影响」** 据项目网站介绍，DeerFlow V2 将多 LLM 路由、线程隔离沙箱、持久记忆、并行子代理、渐进式技能和 MCP 工具整合在可扩展的 LangGraph 运行时中。其集成方式意味着开发者会更直接地依赖 LangGraph 运行时与 MCP 工具链，而不只是调用单一模型 API。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://deerflow.tech/">DeerFlow</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#open-source`, `#agent harness`, `#long-horizon tasks`, `#Python`

---

<a id="item-tech-news-10"></a>
### [Claude Desktop 被指经 anthropic.com 子域向 Sift 发送明文聊天标题](https://github.com/DavidBellamy/claude-sift-beacon-evidence) ⭐️ 7.0/10

一份提交给 Hacker News 的隐私调查报告指控，macOS 版 Claude Desktop 通过一个伪装成 anthropic.com 子域名的地址 s-cdn.anthropic.com，将明文私人聊天标题发送给第三方欺诈检测公司 Sift。报告称，这些后台请求还包含 Claude 账户 ID、具体聊天 URL 和详细的 Mac 硬件指纹，其中被发送的聊天标题包含个人健康查询。该发现来自研究者对本地缓存的检查，相关说法尚未在提交内容中得到独立验证。

hackernews · saaaaaam · 12月31日 16:22 · [社区讨论](https://news.ycombinator.com/item?id=51134890)

**「背景」** 根据证据仓库的说明，Anthropic 在其公开子处理者名单中将 Sift 列为用于“欺诈与滥用检测”的第三方。报告的技术核心是 CNAME 伪装：Sift 的默认页面浏览信标被放在 s-cdn.anthropic.com 后面，并收到了与 Claude 账户关联的明文私人聊天标题。

**「影响」** 报道称这些遥测包含硬件细节、时间戳、聊天 URL 以及约 75 个设备指纹参数，而且企业客户也没有被豁免；如果属实，使用 Claude Desktop 的组织不能仅凭企业合同就假定聊天元数据不会离开本机。排查时应检查发往 s-cdn.anthropic.com 的实际请求，而不能只看主域名。

**「社区讨论」** 前 Sift 员工 dmarcantonio 提供背景称，Sift 的付费客户会设定欺诈标记阈值，触发后可能要求额外身份验证，并明确表示自己不为争议任何一方辩护。其他评论者则质疑这种数据传输的正当性，有人主张只要存在遥测就应假定所有内容都会被收集，也有人担心 Claude Code 二进制中可能包含类似机制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/DavidBellamy/claude-sift-beacon-evidence">GitHub - DavidBellamy/claude-sift-beacon-evidence</a></li>
<li><a href="https://www.tomshardware.com/tech-industry/cyber-security/claude-desktop-sent-plaintext-chat-titles-to-third-party-tracker-sift-through-a-cloaked-subdomain-telemetry-included-hardware-details-timestamps-and-chat-urls-with-zero-exemptions-for-enterprise-customers">Claude Desktop sent plaintext chat titles to third-party ...</a></li>
<li><a href="https://www.howtogeek.com/someone-found-proof-claude-sends-conversation-titles-to-a-third-party/">Someone found proof that Claude sends conversation titles to ...</a></li>

</ul>
</details>

**标签**: `#privacy`, `#AI security`, `#Anthropic/Claude`, `#telemetry and tracking`, `#macOS`

---

<a id="item-tech-news-11"></a>
### [unkernel：将 Linux 内核编译为 WebAssembly](https://simonwillison.net/2026/Dec/31/unkernel/) ⭐️ 7.0/10

Simon Willison 介绍了 Pooya Parsa 的 unkernel：它把真实 Linux 内核编译为 WebAssembly，于 11 月推出，既能在浏览器中运行，也被定位为服务器端代码的轻量沙箱方案。配套的 unkernel-rs 以 Wasmtime 为 WebAssembly 引擎，提供 Rust 和 Python 包来运行 Linux 7.x 微虚拟机；Willison 给出的 uv 单行命令输出显示内核为 Linux 7.3.4+、架构为 aarch64。与 v86 模拟整台计算机不同，unkernel 由作为原生 WASM 运行的内核直接处理系统调用；Willison 称这种机制更小、更快，但目前没有独立性能评测来验证这一对比。

rss · Simon Willison · 12月31日 23:47

**「背景」** 据项目仓库介绍，unkernel 将内核直接编译为 WebAssembly，用户程序则运行在链接进内核、用 Zig 编写的 aarch64 CPU 模拟器 kwemu 上；kwemu 读取内核自身的页表，因此内存管理由真实 Linux 代码完成。另一份项目介绍称，它可运行未经修改的 aarch64 用户空间，并建立在 linux-wasm、Emscripten、Mesa 以及 Alpine、Debian 等组件之上。

**「影响」** 对于希望在服务器端运行廉价 Linux 虚拟机或沙箱的开发者，computerplease 已把 unkernel 放入 Cloudflare Durable Object：其中 kwemu 模拟 aarch64，磁盘采用 SQLite 支撑的 ext4 覆盖层，因此对象休眠后文件仍会保留。该路径面向 aarch64 用户空间，现有 x86\_64 二进制无法直接按原样运行。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/pithings/unkernel">pithings/ unkernel : A real Linux kernel , compiled to WebAssembly .</a></li>
<li><a href="https://daily.dev/posts/unkernel-real-linux-kernel-compiled-to-webassembly-zdosybdky">Unkernel : Real Linux kernel , compiled to WebAssembly</a></li>
<li><a href="https://computerplease.dev/">Computer, please. — computerplease.dev</a></li>
<li><a href="https://github.com/southpolesteve/computerplease">GitHub - southpolesteve/computerplease</a></li>

</ul>
</details>

**标签**: `#WebAssembly`, `#Linux kernel`, `#virtualization`, `#sandboxing`, `#open source`

---

<a id="item-tech-news-12"></a>
### [美五机构呼吁加速后量子迁移，NIST 设 2027 禁用期限](https://telegram.me/zaihuapd/46117) ⭐️ 7.0/10

美国国家安全局等五家政府机构于 12 月 30 日发布联合声明，呼吁加快向后量子密码迁移；美国国家标准与技术研究院（NIST）同日更新指南，将小于 384 位的椭圆曲线算法列为已弃用，并规定 2027 年 12 月 31 日后禁用。声明点名列出了 DSA、已弃用的 Diffie-Hellman 组、配对密码以及 P-256、Ed25519 等椭圆曲线算法，称前三类最脆弱，需立即采取缓解措施。指南还提出，RSA 等算法将在 2028 年底后弃用，2032 年底后拟全面禁用。

telegram · zaihuapd · 12月31日 01:54

**「背景」** 后量子密码（PQC）旨在开发能够抵御未来量子计算机攻击的公钥密码算法，目前这些算法被认为具有抗量子能力，但尚未获得证明。外部报道显示，12 月 30 日的联合声明是对 2026 年 12 月 2 日联合声明的跟进，由 ODNI、ONCD、NSA、CISA 和 NIST 共同发布，目的是在前沿情报机构取得进展的背景下，为私营部门提供按具体算法划分的迁移优先级指导。

**「影响」** 仍在使用 P-256、Ed25519 等椭圆曲线算法的系统，需要在 2027 年底禁用前完成算法替换或迁移安排；依赖 RSA 等算法的组织，则需按 2028 年底弃用、2032 年底拟全面禁用的时间表调整证书、协议栈和相关系统。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Post-quantum_cryptography">Post - quantum cryptography - Wikipedia</a></li>
<li><a href="https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4687735/usg-follow-up-joint-statement-on-post-quantum-cryptography/">USG Follow-Up Joint Statement on Post-Quantum Cryptography</a></li>
<li><a href="https://quantumcomputingreport.com/u-s-government-issues-accelerated-pqc-migration-timelines-and-specific-algorithm-warnings-following-frontier-si-lab-disclosures/">US Government Issues Accelerated Post Quantum Migration Plans</a></li>

</ul>
</details>

**标签**: `#post-quantum cryptography`, `#NIST`, `#cryptography standards`, `#security migration`, `#government policy`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [特朗普签署法案 禁止中国关联汽车在美销售至少至 2042 年](https://telegram.me/zaihuapd/46128) ⭐️ 9.0/10

美国总统特朗普 12 月 30 日签署法案，禁止与中国有关联的汽车及汽车软件、车联网硬件在美国进口、制造和销售，禁令至少持续至 2042 年。

telegram · zaihuapd · 12月31日 07:18

**「背景」** 这项由美国国会通过的法案名为《2026 年联网车辆安全法》，针对“受关注外国实体”，将此前限制中国联网汽车进入美国市场的做法正式化。

**「影响」** 禁令将使中国车企及汽车软件、车联网硬件供应商至少到 2042 年无法进入美国市场；支持者称此举保护美国汽车业免受廉价电动车冲击，批评者则担心这会削弱美国制造商的长期创新动力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://qz.com/trump-signs-law-banning-chinese-cars-2042-123126">Trump signs law banning Chinese cars from U.S. until at least 2042</a></li>
<li><a href="https://www.cnn.com/2026/12/31/business/trump-china-car-ban-hnk">Trump signs law banning Chinese cars from US for... | CNN Business</a></li>
<li><a href="https://thursdaytimes.com/2026/12/31/news/international/trump-signs-law-banning-chinese-cars-us-2042/">Trump signs law banning Chinese cars until at least 2042 · The...</a></li>
<li><a href="https://www.theguardian.com/world/2026/dec/31/us-bans-chinese-car-sales-until-at-least-2042-trump-signs-bill">Trump signs bill banning Chinese car sales in US until at least 2042</a></li>
<li><a href="https://www.ft.com/content/e6350631-da3e-48c3-acf8-701787fb7be1?syn-25a6b1a6=1">US passes bill to ban Chinese cars</a></li>

</ul>
</details>

**标签**: `#US-China trade`, `#automotive industry`, `#regulation`, `#national security`, `#connected vehicles`

---

## 体育

<a id="item-sports-news-1"></a>
### [黑人足球先驱斯泰西逝世，享年 82 岁](https://www.bbc.co.uk/sport/football/articles/c9144x2p6jllo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 BBC Sport 报道，史蒂夫·斯泰西去世，享年 82 岁。他在 1966 年代表雷克瑟姆出场，成为首位在英格兰足球联赛踢球的非裔美国血统球员。

rss · BBC Sport · 12月31日 19:48

**「背景」** 据 BBC 此前报道，斯泰西是黑人士兵之子，1966 年 2 月首次代表雷克瑟姆出场，共为该队出场 119 次。资料还显示，他曾是查尔顿竞技、伊普斯维奇和埃克塞特城首位黑人球员。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Steve_Stacey_%28footballer%29">Steve Stacey ( footballer ) - Wikipedia</a></li>
<li><a href="https://www.bbc.com/sport/football/articles/c0qdzgzln8do">Black History Month: Steve Stacey - GI&#x27;s son and football pioneer</a></li>

</ul>
</details>

**标签**: `#football`, `#English Football League`, `#Wrexham`, `#Steve Stacey`, `#obituary`

---
{% endraw %}
