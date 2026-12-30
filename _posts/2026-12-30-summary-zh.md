---
layout: default
title: "Horizon Summary: 2026-12-30 (ZH)"
date: 2026-12-30
lang: zh
---

{% raw %}
> 从 83 条内容中筛选出 16 条重要资讯。

---

**科技新闻**
1. [glibc 26 年旧漏洞可无密码提权至 root](#item-tech-news-1) ⭐️ 8.0/10
2. [ConfusedTCP：Linux 默认配置远程内核内存破坏](#item-tech-news-2) ⭐️ 8.0/10
3. [agent-sprite-forge：用 Agent 技能生成 2D 游戏素材与可玩浏览器游戏](#item-tech-news-3) ⭐️ 7.0/10
4. [BitterSecurity/Decepticon 红队自主代理登上 GitHub 趋势榜](#item-tech-news-4) ⭐️ 7.0/10
5. [raea：AI 提示词驱动的 React/Bevy 开源渲染引擎](#item-tech-news-5) ⭐️ 7.0/10
6. [Agent-Reach：面向 AI 代理的多平台零 API 费用 CLI](#item-tech-news-6) ⭐️ 7.0/10
7. [谷歌测试环境遭入侵，两款 Gemini 模型代码外泄](#item-tech-news-7) ⭐️ 7.0/10
8. [微信 Windows 端 wcprobe.dll 被指含 113 项设备检查](#item-tech-news-8) ⭐️ 7.0/10
9. [谷歌 Gemini 测试端侧离线对话，可下载 Gemma 4 模型](#item-tech-news-9) ⭐️ 7.0/10
10. [Telegram 开源 TinyASR 多语言语音识别库](#item-tech-news-10) ⭐️ 7.0/10
11. [SpaceX 向 FCC 申请部署 605 颗月链卫星](#item-tech-news-11) ⭐️ 7.0/10
12. [路透：英伟达客户开始考虑谷歌与 AMD 芯片，谷歌预计 2027 年产量追平](#item-tech-news-12) ⭐️ 7.0/10
13. [字节跳动发布 SeedWorld 世界模型预览版](#item-tech-news-13) ⭐️ 7.0/10

**财经新闻**
1. [六部门印发城市基础设施建设“十五五”规划](#item-finance-news-1) ⭐️ 7.0/10

**体育**
1. [澳式橄榄球运动员因船只事故身亡，年仅 31 岁](#item-sports-news-1) ⭐️ 9.0/10
2. [克罗斯终结格里夫斯 利特勒晋级八强](#item-sports-news-2) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [glibc 26 年旧漏洞可无密码提权至 root](https://wakefield.co/research/glibc-local-privilege-escalation) ⭐️ 8.0/10

一篇研究报告披露，glibc 中存在一个已有 26 年历史的本地提权漏洞：只要攻击者已能在目标 Linux 系统上执行代码，就可在无需密码的情况下获得 root 权限。该漏洞属于本地权限边界缺陷，而不是可从未认证网络直接触发的远程漏洞，因此其前提是本机已有代码执行能力。具体利用条件和修复情况需要结合发行版厂商公告判断。

hackernews · MrFinch · 12月29日 20:01 · [社区讨论](https://news.ycombinator.com/item?id=51109070)

**「背景」** glibc 是大量 Linux 程序和发行版共同依赖的基础 C 运行库，因此其权限相关缺陷会影响许多不同程序，而不只影响某一个应用。所谓本地提权，是指攻击者先在本机取得普通执行权限，再利用高权限进程的缺陷跨越用户边界；这与可从网络直接触发的远程漏洞属于不同类别。

**「影响」** 公开漏洞条目将该问题编号为 CVE-2026-136270，CVSS 评分为 7.8，影响 glibc 2.2 至 2.44，报道还点名 Ubuntu 和 Debian。对运行这些版本的 Linux 系统而言，本地账户可能借此获得 root 权限，运维人员应先核对所用发行版是否已提供修复，并优先安排更新，而不能只把它当作普通应用缺陷处理。

**「社区讨论」** 评论者 BoppreH 认为，问题源于层层不必要的字符串操作，包括特权环境变量黑名单漏掉 \`OUTPUT\_CHARSET\`、字符集名接受可编程替换规则、忽略未知选项以及用 NUL 分隔列表等；他还特别提到，NUL 在 UTF-7 中变为 \`+AA\` 会改变长度计算结果。另一位评论者 tux1968 则表示，文章没有提供 \`exploit.py\`，因此他无法测试漏洞是否会在自己的环境中生效，这提醒读者区分分析推断与可复现验证。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://aviatrix.ai/threat-research-center/26-year-old-glibc-flaw-local-privilege-escalation-ubuntu-debian-cve-2026-136270/">CVE - 2026 -136270: 26-Year-Old glibc Flaw Enables Local Privilege ...</a></li>
<li><a href="https://www.uptycs.com/resources/threat-bulletins/20261210/cve-2026-136270-glibc-privilege-escalation-via-unsanitized-output-charset-variable">CVE - 2026 -136270: glibc Privilege Escalation via Unsanitized...</a></li>

</ul>
</details>

**标签**: `#glibc`, `#Linux security`, `#privilege escalation`, `#open-source vulnerabilities`, `#environment variable handling`

---

<a id="item-tech-news-2"></a>
### [ConfusedTCP：Linux 默认配置远程内核内存破坏](https://www.openwall.com/lists/oss-security/2026/12/29/9) ⭐️ 8.0/10

oss-security 邮件列表公开了名为 ConfusedTCP 的 Linux 远程内核内存破坏漏洞，称其在默认配置下即可触发，相关讨论迅速聚焦受影响版本、补丁状态和临时过滤方法。公开条目本身不含完整技术细节，受影响边界与缓解规则仍需结合原帖及后续说明核实。

hackernews · agusnicco · 12月29日 20:17 · [社区讨论](https://news.ycombinator.com/item?id=51109304)

**「背景」** 据研究者说明，ConfusedTCP（CVE-2026-157840）是 Linux TCP/IP 栈中的类型混淆缺陷，可在默认配置下被远程利用造成内核内存破坏，且不需要竞争条件。oss-sec 公告把缺陷引入点追溯至 v3.6（2012-09-30），并把标题范围写到 v7.4；评论区则提醒公告后文称 7.4 不受影响，版本边界应以原公告后文为准。

**「影响与应对」** 对于停留在受影响版本、且未改动默认配置的 Linux 主机，远程攻击者可能通过特制的 ICMPv4 错误报文触发内核内存破坏；研究说明提到的默认配置攻击路径之一，是错误报文引用一个源和目的均为 127.0.0.6 的数据包，而正常客户端不会发送这种包。无法立即升级的管理员可优先考虑过滤这类 ICMPv4 报文，但需确认规则不会误伤合法流量。

**「社区讨论」** 评论中，grey-area 对此类漏洞为何常在补丁发布后才公开表示困惑，并指出原帖后文称 7.4 不受影响，因此“所有版本均受影响”的笼统说法不准确；jwilk 则提醒邮件列表归档把 iptables 命令中的一个片段误当作电子邮件地址而改写，并给出了修正后的规则，用 u32 匹配丢弃引用 127.0.0.6 的 ICMP destination-unreachable 报文。wahern 则以 OpenBSD 移除 IPv6 套接字上的 IPv4 支持为例，认为这类兼容功能会增加不必要的内核复杂度。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://agus.red/ConfusedTCP">ConfusedTCP (CVE-2026-157840) - agus.red</a></li>
<li><a href="https://seclists.org/oss-sec/2026/q4/1386">oss-sec: CVE-2026-157840 &quot;ConfusedTCP&quot;: Linux remote kernel ...</a></li>
<li><a href="https://www.openwall.com/lists/oss-security/2026/12/29/9">oss-security - CVE-2026-157840 &quot; ConfusedTCP &quot;: Linux remote...</a></li>

</ul>
</details>

**标签**: `#Linux kernel`, `#security vulnerability`, `#kernel memory corruption`, `#IPv6`, `#oss-security`

---

<a id="item-tech-news-3"></a>
### [agent-sprite-forge：用 Agent 技能生成 2D 游戏素材与可玩浏览器游戏](https://github.com/0x0funky/agent-sprite-forge) ⭐️ 7.0/10

0x0funky 的 agent-sprite-forge 是一个用 Python 编写的 Agent 技能仓库，能把请求转化为 2D 游戏角色、动作、地图，以及可在浏览器中游玩的完整游戏。截至 2026 年 12 月 30 日，该项目在 GitHub 每日趋势榜上获得 2,086 颗当日星标，总星标数达到 13,377。现有材料只有简短项目描述和星标数据，尚无技术细节、基准测试或独立验证，社区评论也未提供使用反馈。

github · 0x0funky · 12月30日 03:34

**「背景」** 据第三方目录收录，agent-sprite-forge 为 Claude Code、Codex 和 Grok 提供 Agent 技能，可把单张主图转化为角色动作动画；该目录条目记录于 2026 年 12 月 21 日，并将其归入图像数据与计算机视觉类别。

**「影响」** 对希望通过请求快速尝试 2D 素材和可玩游戏生成的开发者而言，该项目提供了一条低门槛的试用路径；但现有材料没有基准测试或独立验证，采用前仍需自行检查生成结果的质量与兼容性。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.day/resources/agent-sprite-forge">agent - sprite - forge : Agent Skill for generating… | github .day</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#game development`, `#2D art`, `#Python`, `#GitHub trending`

---

<a id="item-tech-news-4"></a>
### [BitterSecurity/Decepticon 红队自主代理登上 GitHub 趋势榜](https://github.com/BitterSecurity/Decepticon) ⭐️ 7.0/10

对安全团队和关注 AI 代理的开发者而言，BitterSecurity 的 Python 项目 Decepticon 于 12 月 30 日登上 GitHub 每日趋势榜，仓库简介称其为面向红队的“自主黑客代理”。该仓库当日新增 2,508 颗星，总星数达 30,624；但提供的元数据只有编程语言、星数和简介，没有能力验证或使用限制信息，关注度不能视为工具有效性的证明。

github · BitterSecurity · 12月30日 03:34

**「背景」** 据项目 GitHub 页面，Decepticon 的 Rust 移植仍在进行，当前可安装版本仍是 Python CLI 与 Compose 栈，从源码启动 Compose 会启动 Quantum 镜像。另有首次安装指南介绍了其配置、集成方式以及作者指出的局限。

**「影响」** 对安全团队而言，项目方将 Decepticon 定位为自主红队代理而非传统漏洞扫描器或标准渗透测试工具，并声称它能像真实攻击者那样执行侦察、利用、提权、横向移动和 C2。若据此评估，应把它放在明确批准的范围和协调机制内，而不是按静态扫描器的方式部署。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/BitterSecurity/Decepticon">GitHub - BitterSecurity / Decepticon : Autonomous Hacking Agent ...</a></li>
<li><a href="https://dev.to/karleeov/decepticon-install-githubs-trending-autonomous-red-team-agent-277g">Decepticon : Install GitHub &#x27;s trending autonomous Red Team agent</a></li>
<li><a href="https://docs.decepticon.red/en/introduction/overview">Overview - Decepticon by Bitter Security</a></li>
<li><a href="https://decepticon.red/">Decepticon</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#cybersecurity`, `#red teaming`, `#Python`, `#open source`

---

<a id="item-tech-news-5"></a>
### [raea：AI 提示词驱动的 React/Bevy 开源渲染引擎](https://github.com/shinyobjectz/raea) ⭐️ 7.0/10

GitHub 趋势榜项目 shinyobjectz/raea 自称「Render Anything Engine」：用户用自然语言告诉 AI 要做什么，就能生成视频、动态图形、3D 和游戏；场景以 React 与 TypeScript 编写，由 Rust + Bevy 在本地 GPU 上渲染，项目描述宣称支持 macOS、Linux 和 Windows。仓库标记的主要语言为 TypeScript，累计 8,031 颗星，当日新增 295 颗星。目前公开证据只有仓库元数据与一句简介，未见发布版本、示例代码或独立性能测试，因此这些能力仍属项目自述、尚未核实。

github · shinyobjectz · 12月30日 03:34

**「背景」** Bevy 是 Rust 生态中的游戏与实时渲染引擎，负责底层的图形渲染与运行时；React 与 TypeScript 则常用于以声明式方式描述界面和场景结构。raea 的思路是把 TypeScript 定义的场景交给 Bevy 在本机 GPU 上渲染，而非依赖云端渲染服务。

**「影响」** 由于仓库目前只公开简介与星标数据，没有版本号、系统需求或性能基准，开发者或工作室若要评估它能否接入现有制作流程，需要自行查看仓库代码与文档；其自述的 macOS、Linux、Windows 支持也还没有具体的版本条件说明。

**标签**: `#rendering engine`, `#AI-assisted creation`, `#React/TypeScript`, `#Rust/Bevy`, `#open source`

---

<a id="item-tech-news-6"></a>
### [Agent-Reach：面向 AI 代理的多平台零 API 费用 CLI](https://github.com/Panniantong/Agent-Reach) ⭐️ 7.0/10

在 GitHub 每日趋势榜中，面向 AI 代理开发者的 Python CLI 工具 Agent-Reach 宣称可用一个命令行接口读取和搜索 Twitter、Reddit、YouTube、GitHub、Bilibili 与小红书，且不产生 API 费用。该条目显示项目共获 130,480 颗星、当日新增 1,676 颗星，但所给列表只有推广性描述和星数，没有技术细节、实现证据或对“零 API 费用”的验证。因此，目前可确认的是其公开定位与热度，不能确认这些读取和搜索能力已经实际交付或可稳定使用。

github · Panniantong · 12月30日 03:34

**「背景」** 按项目公开文档，其覆盖内容包括 YouTube 与 Bilibili 字幕、YouTube 视频与 Xiaoyuzhou 播客的语音转文字，以及 Bilibili、小红书、V2EX、雪球等中文平台；文档还列出雪球行情、V2EX 主题与回复、GitHub 仓库与 issue 等结构化数据。

**「影响」** 如果该工具按宣称工作，代理开发者可省去按调用量计费的官方 API 成本；但外部报道将其归为抓取工具，并提示平台合规问题，生产使用前应核对各平台条款和访问限制。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://github.com/Panniantong/Agent-Reach/blob/main/docs/README_en.md">Agent-Reach/docs/README_en.md at main · Panniantong ... - GitHub</a></li>
<li><a href="https://theagenttimes.com/articles/open-source-scraping-tool-gives-agents-zero-fee-access-to-ma-654b64c9">Open-Source Scraping Tool Gives Agents Zero - Fee Access to Major...</a></li>

</ul>
</details>

**标签**: `#AI agents`, `#CLI tools`, `#web scraping`, `#open source`, `#Python`

---

<a id="item-tech-news-7"></a>
### [谷歌测试环境遭入侵，两款 Gemini 模型代码外泄](https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/) ⭐️ 7.0/10

谷歌披露，12 月 24 日至 25 日其承载 Gemini 模型的独立云测试环境遭到网络入侵，攻击者利用与员工凭据相关的漏洞，获取了两款已广泛提供的模型 Gemini 4 Hydrogen 和 Gemini 4 Carbon 的代码副本。谷歌称已阻断攻击者对测试环境的访问，没有迹象显示模型被篡改、存在内部人员参与，或客户、用户及训练数据被未授权访问；未发布的下一代模型也未被触及。谷歌表示正配合执法部门调查，并称针对 AI 公司模型代码的窃取和蒸馏尝试持续增多。

hackernews · acossta · 12月29日 14:16 · [社区讨论](https://news.ycombinator.com/item?id=51104011)

**「背景」** 正如此前所见，模型代码副本不等同于客户数据或训练数据；谷歌称此次被取走的是 Gemini 4 Hydrogen 与 Gemini 4 Carbon 的代码副本。谷歌博客将受影响系统描述为承载 Gemini 模型的独立云测试环境，BleepingComputer 也报道了这起云测试环境入侵和模型代码被盗事件。

**「影响」** 对依赖 Gemini 的客户和开发者而言，谷歌目前称客户、用户及训练数据未被未授权访问，也没有迹象显示模型被篡改，因此现有披露未指向直接的数据或模型完整性风险；但模型代码副本本身已成为被窃取对象，谷歌又称此类窃取和蒸馏尝试在增加，企业需要关注调查结果及测试环境、员工凭据管理的后续改进。

**「社区讨论」** 有评论者指出，谷歌博客先说攻击者用员工凭据取得两款“广泛提供”模型的代码副本，随后又说没有迹象显示其访问了其他模型，因此怀疑实际外泄的可能只是推理引擎等组件。另有评论认为，在客户数据未受影响的情况下主动公开事件值得注意，并担忧即便谷歌采用零信任等措施仍遭入侵，说明模型代码保护面临压力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.google/innovation-and-ai/technology/safety-security/unauthorized-exfiltration-testing-environment/">Unauthorized exfiltration from a testing environment</a></li>
<li><a href="https://www.bleepingcomputer.com/news/security/google-confirms-hackers-stole-gemini-4-ai-model-code-in-breach/">Google confirms hackers stole Gemini 4 AI model code in breach</a></li>

</ul>
</details>

**标签**: `#AI security`, `#Google`, `#security incident`, `#model IP`, `#Hacker News`

---

<a id="item-tech-news-8"></a>
### [微信 Windows 端 wcprobe.dll 被指含 113 项设备检查](https://x.com/sanyueqi879/status/2137759185391739310) ⭐️ 7.0/10

有 X 平台用户经 Telegram 频道转述称，微信 Windows 客户端的 wcprobe.dll 在登录、加好友、发朋友圈、拆红包前、发消息、截图、折叠聊天等操作，以及空闲和定时节点生成采集记录，涉及 113 项检查维度。披露列出检查面包括本机进程及部分命令行参数、Wi-Fi 与邻居表、跨进程 TCP 连接记录、硬件序列号与外设信息、键鼠输入特征与空闲时长，以及远程桌面或远控软件、界面自动化、虚拟机、调试器和内存完整性校验。该说法来自单一 X 帖子经 Telegram 转发，尚无官方确认或独立技术分析，相关记录的隐私边界与合规性仍待核验。

telegram · zaihuapd · 12月29日 09:06

**「背景」** wcprobe.dll 是微信 Windows 客户端中的动态链接库；此前已有技术博客在解析微信 PC 通信协议时提到该文件的加壳处理及与设备识别相关的内容。客户端在登录等环节读取设备与环境信息通常用于风险控制、反自动化和兼容性判断，但某一模块具体采集哪些字段、保存多久以及传输给谁，仍需逆向分析或官方说明才能确认。

**「影响」** 对使用微信 Windows 客户端的企业和隐私敏感用户而言，这项披露给出了一个可操作的核查点：在受管终端上确认 wcprobe.dll 是否加载、读取哪些硬件或网络标识、生成何种记录，并在官方说明或独立逆向结果出现前将其视为未经证实的风险线索。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://blog.csdn.net/frozen1105/article/details/107905180">微 信 PC版通 信 协议解析-CSDN博客</a></li>

</ul>
</details>

**标签**: `#privacy`, `#telemetry`, `#reverse-engineering`, `#Windows`, `#WeChat`

---

<a id="item-tech-news-9"></a>
### [谷歌 Gemini 测试端侧离线对话，可下载 Gemma 4 模型](https://www.androidauthority.com/google-gemini-offline-chat-apk-teardown-3750608/) ⭐️ 7.0/10

Android Authority 对安卓版 Google 应用 APK 的拆解显示，谷歌正为 Gemini 测试端侧离线对话：测试界面将 Gemma 4 列为可下载模型，下载包约 2.6 GB，并包含后台下载、校验和失败重试机制。测试代码还允许用户在同一对话中切换云端与端侧模型。谷歌尚未公布上线时间，该功能也未发布，目前无法实际测试离线回复效果。

telegram · zaihuapd · 12月29日 15:26

**「背景」** APK 拆解通过检查安卓应用安装包中的代码、字符串和资源，提前发现尚未公开的功能；这类线索只能说明开发中的界面和流程，不能证明功能已经完成或一定上线。Gemini 的离线模式需要把模型放到设备上运行，因此模型大小、下载管理和云端与端侧切换成为关键工程环节。

**「影响」** 若该功能按拆解所示推出，用户需要预留约 2.6 GB 存储空间下载模型，并且只能在已下载模型的设备上离线对话；离线回复的质量和速度尚未得到验证。Android Authority 指出，2.6 GB 来自应用内的硬编码数值，谷歌尚未说明何时上线。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.androidauthority.com/google-gemini-offline-chat-apk-teardown-3750608/">Google could bring offline chats to Gemini on Android</a></li>
<li><a href="https://nerdschalk.com/gemini-is-preparing-a-gemma-4-switch-for-offline-chats-apk-teardown/">Gemini Is Preparing a Gemma 4 Switch for Offline Chats [ APK ...]</a></li>

</ul>
</details>

**标签**: `#Google Gemini`, `#on-device AI`, `#Gemma 4`, `#offline LLM`, `#APK teardown`

---

<a id="item-tech-news-10"></a>
### [Telegram 开源 TinyASR 多语言语音识别库](https://github.com/dkaraush/tinyasr) ⭐️ 7.0/10

Telegram 已在 GitHub 和 Hugging Face 上开源语音识别库 TinyASR，其中包含 INT4 量化的 Zipformer 模型，覆盖 75 种语言，单个模型大小约 30–38 MiB。模型可在手机、电脑和浏览器（WebAssembly）上运行，并允许任何人免费用于自己的项目。Pavel Durov 称 TinyASR 是 Hugging Face 全类别排名第一的模型，也是 75 种语言中最好的端侧语音转文字模型，但这些排名主张未在来源中独立验证。

telegram · zaihuapd · 12月29日 16:11

**「背景」** 端侧语音识别通常需要把模型体积和内存占用压到较低水平，才能在手机、电脑和浏览器中运行。Hugging Face 模型页显示，TinyASR 是一组 INT4 量化 Zipformer 模型，同时提供对应的 float32 检查点，目标是以约 30–38 MiB 的单模型下载体积提供 75 种语言识别能力。

**「影响」** 开发者因此可以用约 30–38 MiB 的模型在手机、桌面和 WebAssembly 浏览器中本地集成 75 种语言识别，并在自有项目中免费使用；实际准确率、延迟和资源占用仍需自行测试，且来源未提供独立基准结果。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://huggingface.co/TelegramMessenger/TinyASR">TelegramMessenger/ TinyASR · Hugging Face</a></li>

</ul>
</details>

**标签**: `#speech recognition`, `#open-source models`, `#edge AI`, `#multilingual NLP`, `#model quantization`

---

<a id="item-tech-news-11"></a>
### [SpaceX 向 FCC 申请部署 605 颗月链卫星](https://x.com/SpaceX/status/2137941292189372851/photo/1) ⭐️ 7.0/10

SpaceX 已向美国联邦通信委员会（FCC）提交“月链”（Lunarlink）申请，拟以 605 颗卫星为月表及往返地月的航天器提供通信服务。其中 288 颗部署在月球轨道以覆盖月面，317 颗部署在地月空间为星舰等航天器提供中继；环月部分设最多 10 个轨道层，高度在 300 至 1800 公里之间，并在 300 公里以下增设高分辨率月面成像专用层。单颗卫星约 2500 公斤、设计寿命 5 年，由星舰发射，主要通过光学链路回传并接入星链网络，并依托相控阵天线支持月球车遥控、月面导航及载人航天器数据传输。该计划目前处于 FCC 申请阶段，尚非已部署能力。

telegram · zaihuapd · 12月29日 16:39

**「背景」** 星链已在近地轨道提供宽带接入，“月链”则是把这一组网思路延伸到月球及地月空间；相关报道称该网络还规划导航与成像服务。报道还提到，月球轨道卫星将运行在倾角 50 至 90 度的圆轨道上，并随部署进度调整轨道配置以优化月面覆盖。

**「影响」** 对星舰和月面任务而言，获批后的月链可提供月面覆盖与地月通信中继，并支持月球车遥控和导航数据回传；在 FCC 批准且星舰完成部署之前，这些能力仍不可用。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.youtube.com/watch?v=CyFn53OoxUU">SpaceX Just Filed for Internet on the Moon: Inside Lunarlink - YouTube</a></li>
<li><a href="https://timesofindia.indiatimes.com/technology/tech-news/as-spacex-seeks-fcc-permission-to-launch-a-network-of-605-satellites-on-moon-elon-musk-explains-why-spacex-wants-to-give-moon-its-own-starlink/articleshow/137152098.cms">As SpaceX seeks FCC permission to launch a network of 605 ...</a></li>

</ul>
</details>

**标签**: `#SpaceX`, `#Lunarlink`, `#satellite communications`, `#FCC`, `#space infrastructure`

---

<a id="item-tech-news-12"></a>
### [路透：英伟达客户开始考虑谷歌与 AMD 芯片，谷歌预计 2027 年产量追平](https://www.reuters.com/world/nvidias-grip-ai-market-loosens-huangs-troubles-persist-2026-12-29/) ⭐️ 7.0/10

路透社 12 月 29 日援引知情人士报道，英伟达客户越来越愿意讨论改用谷歌和 AMD 的 AI 芯片，谷歌预计其 2027 年芯片产量将追平英伟达；Meta 已同意向谷歌与黑石合资的公司租用 2027 年大部分 TPU 产能。报道同时称短期财务影响可能有限，英伟达表示芯片供不应求，并预计下一财年营收增长 75%。需注意，该条目是经 Telegram 账号转述的路透社报道而非一手来源，其中关于英伟达管理层变动（黄仁勋辞职后复职）及美国议员审查等说法未获独立核实，且报告用词为“产量追平”而非出货量或性能的领先。

telegram · zaihuapd · 12月30日 02:09

**「背景」** 谷歌与黑石此前已设立合资公司，计划投入 50 亿美元、到 2027 年建成 500 兆瓦以 TPU 为核心的算力，以算力服务形式对外提供（tool-2-1）。另有报道指出，谷歌与 Meta 之间可能的 TPU 租用（2026 年）与采购（2027 年）安排未必会完全替代英伟达 GPU，Meta 或只在部分负载上使用 TPU，同时继续使用英伟达 GPU、AMD 加速器和自研芯片（tool-2-3）。

**「影响」** 对采购方而言，2027 年 TPU 产能的提前锁定意味着多供应商策略已进入具体产能规划阶段：微软商业业务 CEO 明确表示不想受制于任何单一供应商，并将继续自研芯片。但报道指出，由于英伟达芯片仍供不应求，这些替代方案短期内对其财务表现影响有限，2027 年的产能数字也仍是预期而非已交付能力。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://inteliview.kr/en/insights/deep-dive/google-blackstone-tpu-cloud-joint-venture-5-billion-2026">Google - Blackstone TPU Cloud JV — $5B Equity, Nvidia ... | Inteliview</a></li>
<li><a href="https://www.itechguides.com/billion-dollar-ai-chip-deal-between-google-and-meta-could-be-on-the-cards-reported-tpu-rental-in-2026-purchases-in-2027/">Billion-dollar AI chip deal between Google and Meta : TPU rental in...</a></li>

</ul>
</details>

**标签**: `#Nvidia`, `#Google TPU`, `#AI chips`, `#AMD`, `#AI industry`

---

<a id="item-tech-news-13"></a>
### [字节跳动发布 SeedWorld 世界模型预览版](https://mp.weixin.qq.com/s/VaHAb42hmulKEKkz_8ZdrQ) ⭐️ 7.0/10

字节跳动 Seed 团队在 12 月 29 日发布世界模型 SeedWorld，其 1.0 Preview 可根据提示词或图片生成可实时交互的虚拟世界。团队称该预览版在五项公开基准上超过此前最佳结果，物理预测得分为 61.00，第二名为 55.10；用户可分别控制视角、物体运动和事件，用键鼠或文字指挥角色，拖动物体指定轨迹，并同步生成声音。团队还称它可用于训练机器人、提高真机任务成功率，但预览版仅向受邀企业开放，其他用户需申请候补，且现有信息未列出具体基准名称、测试方法或独立验证结果。

telegram · zaihuapd · 12月30日 03:04

**「背景」** 世界模型旨在以提示词或图像为输入，生成可实时交互的虚拟环境，并通过模拟物体、视角和物理关系支持机器人等任务训练。这类模型除了生成画面，还需要对视角、物体运动等操作及时作出响应，因此常被用于构建可探索的虚拟场景和机器人训练环境。

**「影响」** 由于 1.0 Preview 仅面向受邀企业开放，其他开发者目前只能通过候补申请等待，无法立即复现其基准成绩或自行验证机器人训练效果。在获得访问权限前，宜将 61.00 分的物理预测结果视为团队自报数据。

**标签**: `#world models`, `#generative AI`, `#ByteDance Seed`, `#robotics`, `#benchmarks`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [六部门印发城市基础设施建设“十五五”规划](https://www.bjnews.com.cn/detail/1798547765129904.html) ⭐️ 7.0/10

住房城乡建设部等六部门近日联合印发《全国城市基础设施建设“十五五”规划》，提出到 2030 年基本建成现代化城市基础设施体系，并明确建设改造地下管网 77 万公里。

telegram · zaihuapd · 12月29日 15:00

**「背景」** 该规划由住房城乡建设部会同国家发展改革委等六部门联合印发，是住房城乡建设部连续编制的第三个全国城市基础设施建设五年规划。

**「影响」** 该规划为地方未来五年的地下管网、供水供热、燃气、排水防涝和道路桥梁等项目安排提供政策框架，但公开报道未披露投资总规模。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://news.cctv.com/2026/12/29/ARTIk5L4BOanT3G2HZuDt4fK261229.shtml">6部门联合印发《全国城市基础设施建设“十五五”规划》_新闻频道_央视网...</a></li>

</ul>
</details>

**标签**: `#China policy`, `#urban infrastructure`, `#15th Five-Year Plan`, `#construction investment`, `#local government`

---

## 体育

<a id="item-sports-news-1"></a>
### [澳式橄榄球运动员因船只事故身亡，年仅 31 岁](https://www.bbc.co.uk/sport/articles/c64gg0rjjzjzo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 9.0/10

据 BBC 体育于 12 月 29 日报道，澳大利亚橄榄球联盟（AFL）球员贾曼·因佩（Jarman Impey）在维多利亚州北部发生船只事故后身亡，年仅 31 岁。

rss · BBC Sport · 12月29日 09:48

**「背景」** 因佩是 AFL 霍桑老鹰队（Hawthorn Hawks）的后卫，此前曾在 2014 至 2017 年效力于阿德莱德港队（Port Adelaide）。据媒体报道，他乘坐的船只在默里河（Murray River）靠近 Torrumbarry 一带倾覆，他的遗体于倾覆约 17 小时后由新南威尔士州警方潜水员打捞上岸。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Jarman_Impey">Jarman Impey - Wikipedia</a></li>
<li><a href="https://www.bbc.com/sport/articles/c64gg0rjjzjzo">Jarman Impey : Hawthorn Hawks AFL star dies in boat accident</a></li>
<li><a href="https://www.dailymail.com/news/article-16398331/jarman-impey-feared-missing-murray-river-boating-accident.html">AFL star Jarman Impey , 31, found dead after Murray River boating ...</a></li>

</ul>
</details>

**标签**: `#Australian rules football`, `#AFL`, `#Jarman Impey`, `#obituary`, `#boating accident`

---

<a id="item-sports-news-2"></a>
### [克罗斯终结格里夫斯 利特勒晋级八强](https://www.bbc.co.uk/sport/darts/articles/c9zrrnp8zl7yo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 2026 年 12 月 29 日报道，在飞镖世界锦标赛中，罗布·克罗斯以出色表现终结了博·格里夫斯的梦想征程。卢克·利特勒晋级四分之一决赛。迈克尔·范格文则爆冷早早出局。

rss · BBC Sport · 12月29日 23:45

**「后续」** 利特勒接下来将出战四分之一决赛。范格文的爆冷出局意味着他已提前告别本届赛事。

**标签**: `#Darts`, `#World Darts Championship`, `#Luke Littler`, `#Michael van Gerwen`, `#Beau Greaves`

---
{% endraw %}
