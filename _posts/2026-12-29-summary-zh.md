---
layout: default
title: "Horizon Summary: 2026-12-29 (ZH)"
date: 2026-12-29
lang: zh
---

{% raw %}
> 从 107 条内容中筛选出 17 条重要资讯。

---

**科技新闻**
1. [OpenSSH 10.7：空前数量修复与密码学调整](#item-tech-news-1) ⭐️ 8.0/10
2. [Ansible Galaxy 官方注册表据报遭入侵](#item-tech-news-2) ⭐️ 8.0/10
3. [Cacti 特定 nginx 配置下可免登录创建管理员](#item-tech-news-3) ⭐️ 8.0/10
4. [CCC 40C3 演讲聚焦入侵 Starlink 用户终端](#item-tech-news-4) ⭐️ 7.0/10
5. [Linux man-pages 项目因资金短缺停止维护](#item-tech-news-5) ⭐️ 7.0/10
6. [中国首部人工智能法草案提请全国人大常委会初次审议](#item-tech-news-6) ⭐️ 7.0/10

**科技博客**
1. [vLLM-Omni 首日支持 MAGI-2 音视频扩散模型](#item-tech-blog-1) ⭐️ 8.0/10
2. [vime v0.4.0：RL 训练提速与多硬件支持](#item-tech-blog-2) ⭐️ 8.0/10

**财经新闻**
1. [CNBC 盘点 2026 年市场：标普 500 创新高后回调，美联储两度加息](#item-finance-news-1) ⭐️ 8.0/10
2. [工行、农行、建行计划 2027 年把网络安全预算提高约 10%至 15%](#item-finance-news-2) ⭐️ 7.0/10
3. [美国国防部将长鑫存储移出“中国军事企业”名单](#item-finance-news-3) ⭐️ 7.0/10

**体育**
1. [凯杰尔查首马破二仍慢 11 秒](#item-sports-news-1) ⭐️ 8.0/10
2. [消息人士：特罗特兄弟均前交叉韧带撕裂](#item-sports-news-2) ⭐️ 7.0/10
3. [枫叶队任命加兰特为临时主帅](#item-sports-news-3) ⭐️ 7.0/10
4. [二号种子范维恩遭 31 号种子格尼逆转，无缘 PDC 世锦赛](#item-sports-news-4) ⭐️ 7.0/10
5. [法拉利接触前红牛领队霍纳](#item-sports-news-5) ⭐️ 7.0/10
6. [贝丁厄姆 182 分助南非掌控第二场测试赛](#item-sports-news-6) ⭐️ 7.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [OpenSSH 10.7：空前数量修复与密码学调整](https://www.openssh.org/releasenotes.html) ⭐️ 8.0/10

OpenSSH 10.7 已发布。项目在发行说明中称，该版本包含空前数量的缺陷修复，其中一些具有安全影响；在 10.6 到 10.7 之间的 2.5 个月里提交的变更数量超过了 2025 年全年。该版本也是 OpenSSH 对经典密码学不确定性增长的初步回应，重点关注有限域密码学以及 256 位素数域上的椭圆曲线密码学。当前仅有发行说明节选，具体修复清单和变更细节仍需以完整说明核实。

hackernews · hellcow · 12月28日 13:41 · [社区讨论](https://news.ycombinator.com/item?id=51087429)

**「背景」** OpenSSH 10.7 是 10.6 之后约 2.5 个月发布的后续版本。据外部报道，10.7/10.7p1 将 ECDSA P-384 设为默认密钥类型并加入后量子签名选项，同时开始把默认配置转向后量子密码学；发行说明还列出一个 sshd 修复，针对部分禁用 PAM 支持且运行 Linux 的系统，避免密码认证绕过。

**「影响」** 据外部报道，10.7 将 ECDSA P-384 设为默认密钥类型并提供后量子签名选项。部署方升级时应首先验证这些新默认值和签名选项与现有客户端及自动化脚本的兼容性，避免默认值变化导致连接或认证失败。

**「社区讨论」** 评论者 OneManHorde 欢迎 OpenSSH 在这一层放弃压缩，认为压缩长期破坏了关注点分离，而且已经显示出麻烦的密码学影响；yayachiken 则担心改回 ECDSA 后的 nonce 重用问题，并询问虚拟机随机源等非显然的运维要求。rao-v 还希望得到一个只保留现代密码学与认证协议、去掉向后兼容的精简 OpenSSH 分支，以减少攻击面。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.openssh.org/releasenotes.html">OpenSSH: Release Notes</a></li>
<li><a href="https://news.lavx.hu/article/openssh-10-7-ships-unprecedented-bug-fixes-and-post-quantum-defaults">OpenSSH 10.7 ships unprecedented bug fixes and post-quantum ...</a></li>
<li><a href="https://vinish.dev/openssh-10-7-released-post-quantum-p384">OpenSSH 10.7 Released With P-384 Default Keys and Many ...</a></li>

</ul>
</details>

**标签**: `#OpenSSH`, `#cryptography`, `#security`, `#post-quantum`, `#release`

---

<a id="item-tech-news-2"></a>
### [Ansible Galaxy 官方注册表据报遭入侵](https://lava.security/blog/ansible-galaxy-compromise) ⭐️ 8.0/10

据提交至 Hacker News 的 Lava Security 博客文章及相关讨论，Ansible Galaxy 官方注册表据报遭到入侵，影响自 12 月 7 日以来获取过 collections 或 roles 的用户。评论中引述的文章称，无论直接下载还是通过镜像、缓存获取，相关 collection 都应核验完整性。目前公开信息未给出漏洞和影响范围的技术细节，相关说法仍待独立确认。

hackernews · geerlingguy · 12月28日 17:00 · [社区讨论](https://news.ycombinator.com/item?id=51090466)

**「背景」** Ansible Galaxy 是 Ansible 的官方内容注册表，用户通常从中安装 collections 和 roles。Lava Security 的博客称，其于 2026 年 12 月 26 日发现攻击者利用零日漏洞侵入 Galaxy 的生产基础设施；Hacker News 上的讨论则称入侵发生在 12 月 7 日。

**「影响与应对」** 自 12 月 7 日起直接或经镜像、缓存下载过 Galaxy collections 的组织，应按 Lava 的建议核验其完整性，例如使用 \`ansible-galaxy collection verify\` 检查已安装内容是否被篡改或损坏。

**「社区讨论」** 有评论者认为软件包仓库目前是风险最高的环节，并建议把对外暴露的自托管服务收敛到 VPN 后以减少攻击面。另有评论者转贴 Ansible 论坛链接，分享核对本机已安装 collections 和 roles 的版本、路径、来源及日期的方法。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://lava.security/blog/ansible-galaxy-compromise">Lava Uncovers Breach of Ansible ’s Official Registry | LAVA</a></li>
<li><a href="https://news.ycombinator.com/item?id=51079983">Ansible Galaxy down over 24 hours, no ETA for recovery | Hacker News</a></li>
<li><a href="https://www.builddevops.com/post/how-to-verify-the-installation-of-an-ansible-collection">How to verify the installation of an Ansible collection ? | Build DevOps</a></li>

</ul>
</details>

**标签**: `#supply-chain security`, `#Ansible Galaxy`, `#cybersecurity`, `#open source`, `#DevOps`

---

<a id="item-tech-news-3"></a>
### [Cacti 特定 nginx 配置下可免登录创建管理员](https://thehackernews.com/2026/12/critical-cacti-flaw-lets-attackers.html) ⭐️ 8.0/10

Cacti 网络监控工具存在严重认证绕过漏洞：在 1.2.0 至 1.2.31 版本中，如果 nginx 未先检查请求的 PHP 文件是否存在就将其交给 PHP-FPM，未登录攻击者可以创建永久管理员账户。该公告给出 CVSS 9.8 评分，并以 GHSA-qpc4-4j9q-wc9g 跟踪；目前没有修复版本，也没有 CVE 编号或已确认的实际攻击。研究人员已在实验室复现问题，概念验证代码已公开；可采取限制访问、为 PHP 位置添加文件存在检查或设置 cgi.fix\_pathinfo=0 等措施，并审查账户与 SNMP 字符串。

telegram · zaihuapd · 12月28日 13:57

**「背景」** Cacti 常部署在 nginx 与 PHP-FPM 之后，而部分默认 Linux 发行版的 nginx 虚拟主机配置（例如 Rocky Linux 9 中的配置模式）会把 .php 请求直接交给 PHP-FPM，却不先验证对应脚本是否真实存在。这个文件存在性检查的缺失，正是攻击者能够绕过认证的配置前提。

**「影响」** 在修复版本发布前，受影响的运维团队需要立即应用缓解措施并审计现有管理员账户和 SNMP 字符串，因为公开的概念验证代码使攻击者可能留下持久的管理员访问。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://privatebyte.com/blog/cacti-ghsa-qpc4-4j9q-wc9g-nginx-php-fpm-auth-bypass-fix">Cacti GHSA-qpc4-4j9q-wc9g (CVSS 9.8): Nginx Bypass Fix</a></li>

</ul>
</details>

**标签**: `#Cacti`, `#nginx`, `#PHP-FPM`, `#security vulnerability`, `#authentication bypass`

---

<a id="item-tech-news-4"></a>
### [CCC 40C3 演讲聚焦入侵 Starlink 用户终端](https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/) ⭐️ 7.0/10

在 40C3 大会上，一场题为“A SpaceX Odyssey: Hacking the Starlink User Terminal”的演讲聚焦于攻破 Starlink 用户终端。目前可获得的条目内容主要是会议页面、录制链接和社区转述，没有提供漏洞细节、受影响版本或独立验证，因此演讲中的具体攻击路径与厂商回应仍需以原始录像和研究材料为准。

hackernews · ersinesen · 12月28日 13:07 · [社区讨论](https://news.ycombinator.com/item?id=51086990)

**「背景」** 会议介绍称，Starlink 用户终端（Dish）是接入卫星星座的入口，也是国家行为体试图干扰、瘫痪或劫持 Starlink 网络时的重点目标，因此 SpaceX 把锁定这一入口作为第一道防线。为阻止未授权设备接入，SpaceX 广泛使用带硬件支持客户端凭据的 mTLS；参与演讲的研究人员则表示，从安全角度看，该终端可能是进入整个 Starlink 生态的第一个入口。

**「影响」** 由于现有条目没有披露受影响固件版本、触发条件或修复部署范围，使用该终端的个人和组织目前难以仅凭公开信息判断自身设备是否暴露，应优先查看厂商公告和固件更新状态。

**「社区讨论」** 一名评论者指出，演讲视频约 34:30 处显示研究报告提交给 SpaceX 后，其 TFTP 守护进程在当天得到修复；另一名评论者转述称，SpaceX 支付了 10 万美元、邀请两名学生前往雷德蒙德，并以 PAC、MDWE 和 seccomp 加固其余技术栈。另有评论者质疑为何向 SpaceX 而非乌克兰方面披露。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://events.ccc.de/congress/2026/hub/en/event/40c3-3336-a-spacex-odyssey-hacking-the-starlink-user-terminal/">A SpaceX Odyssey: Hacking the Starlink User Terminal - 40C3</a></li>
<li><a href="https://events.ccc.de/congress/2026/hub/de/event/a-spacex-odyssey-hacking-the-starlink-user-termina/">A SpaceX Odyssey: Hacking the Starlink User Terminal</a></li>
<li><a href="https://www.heise.de/en/news/40C3-Researchers-demonstrate-root-access-to-Starlink-user-terminal-11572731.html">40C3: Researchers demonstrate root access to Starlink user ...</a></li>

</ul>
</details>

**标签**: `#security research`, `#embedded systems`, `#responsible disclosure`, `#Starlink hardware`, `#conference talk`

---

<a id="item-tech-news-5"></a>
### [Linux man-pages 项目因资金短缺停止维护](https://lwn.net/ml/all/ay2sbs7hA4yy04_x@devuan/) ⭐️ 7.0/10

据报道，Linux man-pages 项目因缺乏资金而停止维护。该项目是开发者与系统管理员查阅 Linux 系统调用、C 库接口和系统配置文档的常用来源，停止维护意味着后续更新和勘误可能中断。

hackernews · LawnGnome · 12月28日 20:16 · [社区讨论](https://news.ycombinator.com/item?id=51093501)

**「背景」** 后续报道显示，Linux man-pages 维护者 Alejandro Colomar 于 12 月 24 日在 Linux 内核邮件列表宣布，将“临时且无限期”停止该项目及 shadow 项目的工作。他称资助协议已从五家赞助商缩减至三家，且两年来付款没有增加，因而无法继续以经济上可持续的方式承担这项工作。

**「影响」** 对于依赖 man 页作为接口参考的开发者，新内核或系统接口的行为变化可能无法及时反映在文档中，错误修正和审校也可能停滞；查阅时应核对文档对应的版本，不能默认其与当前系统行为一致。

**「社区讨论」** 评论区围绕 AI 能否替代文档维护展开争论：有从业者称文档工程岗位已因 AI 大量流失，但 NordSteve 报告其用 Claude 为一批改动编写文档时，得到的是有用信息、错误和过度解释的混合物，甚至把 bug 当作特性记录，仍需大量人工指导。SEJeff 则回顾 Michael Kerrisk 于 2004 至 2021 年维护该项目，认为维护权交接后如今停摆是巨大损失。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://fosswire.org/news/linux-man-pages-maintainer-alejandro-colomar-pauses-work-as">Linux man-pages maintainer Alejandro Colomar pauses work as ...</a></li>
<li><a href="https://runtimewire.com/article/linux-man-pages-maintainer-stops-work-as-sponsors-fall-from-five-to-three">Linux man-pages maintainer stops work as sponsors fall from ...</a></li>

</ul>
</details>

**标签**: `#Linux`, `#open source`, `#documentation`, `#software maintenance`, `#open source sustainability`

---

<a id="item-tech-news-6"></a>
### [中国首部人工智能法草案提请全国人大常委会初次审议](https://www.news.cn/politics/20261228/cecb266678354c819fd48d442d3c0a62/c.html) ⭐️ 7.0/10

12 月 28 日，《中华人民共和国人工智能法（草案）》提请十四届全国人大常委会第二十六次会议初次审议。该草案共 6 章 81 条，是中国首部人工智能领域的基础性法律草案，从人工智能的发展、治理和国际合作等方面作出规定，同时为各行业应用发展预留制度空间。按照报道的概括，草案明确统筹发展和安全，要求建立人工智能协调机制、覆盖全生命周期的安全风险防治体系、分级分类治理机制和动态适应的监管体系，并对不履行安全义务、导致安全风险或严重后果的行为明确了法律责任。目前草案仅进入初次审议，报道未披露具体的义务清单、适用范围和施行时间。

telegram · zaihuapd · 12月28日 08:18

**「背景」** 这是该草案在全国人大常委会的初次审议，后续通常还需经进一步审议、修改，必要时公开征求意见，之后才能交付表决，因此条文内容在立法过程中仍可能调整。

**「影响」** 对在中国开发或部署人工智能服务的企业而言，草案一旦通过，就意味着需要按分级分类要求履行安全义务，并可能因不履行义务承担法律责任；但初次审议阶段尚未公布具体的义务内容和过渡安排，企业目前还难以据此确定合规改造的范围和时间表。

**标签**: `#AI regulation`, `#China policy`, `#AI governance`, `#legislation`, `#tech industry`

---

## 科技博客

<a id="item-tech-blog-1"></a>
### [vLLM-Omni 首日支持 MAGI-2 音视频扩散模型](https://vllm.ai/blog/2026-12-29-magi2-day0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** Sand.ai 的 MAGI-2 是 482B 参数的扩散 Transformer，能联合去噪 720p 视频与立体声音频。要在 vLLM-Omni 首日支持它，难点是 36 层 MoE 的路由、跨卡通信与显存。

**「方案」** MAGI-2 每个 token 在 16 个路由头中各选 8 个专家，共激活 128 个。vLLM-Omni 按头切分：八路 Ulysses 下每卡有两个头和 512 个专家，先把本地 token 投影成 16 个 512 维向量，经 all-to-all 把 \[T/8,16,512\] 变为 \[T,2,512\]，计算后再换回，使每 token 每头每方向只传一个 512 维向量。FlashInfer 按专家聚合 token 并批量计算。八卡 B300 单次咖啡厅基准中，路由专家由 BF16 换为 NVFP4，峰值显存从 173.42 降至 89.41 GiB（48.4%），耗时 113.36→111.58 秒，但 RGB 误差 1.44→7.23；作者只测一次且未评估音频。Sol-Attn 以 64-token 块做稀疏筛选，并保持音频、文本和参考块稠密；93,795 token 时较 FlashAttention-2 快 3.55×/3.31×，不过 B300 视频基准仍用稠密注意力。八张 H100 的卸载诊断中，启用 Sol-Attn 把 4 秒请求服务时间从 62.16 降至 39.81 秒，仍有 6.25% 预取未按时完成。

**「启示」** 文章表明，按路由头分片并配合量化、稀疏注意力和卸载，可在八卡上服务这一超大模型；显存收益明确，但加速数字受单次计时与实验条件限制，且须权衡输出误差。

**标签**: `#MoE diffusion`, `#vLLM-Omni`, `#expert parallelism`, `#quantization`, `#performance benchmarking`

---

<a id="item-tech-blog-2"></a>
### [vime v0.4.0：RL 训练提速与多硬件支持](https://vllm.ai/blog/2026-12-29-vime-v0-4-0) ⭐️ 8.0/10

rss · vLLM Blog · 12月29日 00:00

**「背景」** 在异步 RL 训练中，训练与生成并行推进；当推理集群扩大后，单个 worker 的请求调度与结果处理会成为瓶颈，而长响应跨越多次权重更新时，默认清空 KV 缓存还会带来重复计算。

**「方案」** vime v0.4.0 将请求调度、评分和样本过滤分散到多个 Ray 节点，由全局调度器从各节点完成的样本组组装训练批次，并用 PipelineRL 在同步权重时暂停解码、保留请求状态和 KV 缓存。在权重更新上，它接入 vLLM 原生 Weight Transfer 以解耦协调与张量传输；解耦部署中，每个 Megatron worker 逐位比较本地分片与上一快照，只发送变化的值和索引，使 Qwen3-30B-A3B 的平均更新负载从 56.87 GiB 降至 0.38 GiB（含索引），同步时间从 31.63 s 降至 12.58 s，且与完整检查点产生相同的 token 序列、逐 token 对数概率和结束原因。在线推测解码让 DSpark 和 EAGLE3 草稿模型利用 Actor 旧对数概率计算时的中间特征在线训练，并将更新后的草稿权重直接热加载到运行中的 vLLM 引擎；在 30 轮 GRPO 中，DSpark 将平均 rollout 从 93.1 s 降到 46.0 s，端到端步时从 178.3 s 降到 147.0 s，EAGLE3 也分别降至 51.0 s 和 157.8 s。作者还提供了用于排查训练-推理不一致的 Weight Checker 与 Trace Replay，并新增原生 Ascend NPU 支持、改进 AMD ROCm。

**「启示」** 这些针对异步调度、稀疏增量权重同步和在线草稿模型的优化，在作者看来能同时压缩 RL 训练循环并改善一致性；而统一加速器接口则让同一训练、rollout 与权重更新流程可扩展到更多硬件平台。

**标签**: `#RL training infrastructure`, `#speculative decoding`, `#weight synchronization`, `#distributed training`, `#hardware accelerators`

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [CNBC 盘点 2026 年市场：标普 500 创新高后回调，美联储两度加息](https://www.cnbc.com/2026/12/28/2026-markets-in-six-charts-sp-500-nvidia-oil-and-the-fed.html) ⭐️ 8.0/10

CNBC 年终回顾显示，2026 年标普 500 从 3 月低点反弹逾 20%，于 10 月 6 日创下 7,818.93 点的收盘纪录，随后在 11 月进入回调、年末再度回升；美联储则在 9 月和 12 月连续加息，将基准利率区间上调至 4.00%—4.25%，为 2023 年以来首次加息。

rss · CNBC Finance · 12月28日 17:31

**「背景」** 2026 年 2 月底爆发的伊朗战争使霍尔木兹海峡航运几近停滞；该海峡承担全球逾两成石油贸易，供应中断推高油价并重新引发通胀担忧，而美国通胀仍高于美联储 2%的目标。

**「影响」** 据 AAA 数据，油价冲击已传导至美国车主：汽油零售价从 2 月底的每加仑 2.98 美元升至 3 月底的 3.98 美元，圣诞前夕回落至 3.35 美元，但仍比一年前高 50 美分。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/2026_Iran_war_fuel_crisis">2026 Iran war fuel crisis - Wikipedia</a></li>
<li><a href="https://en.wikipedia.org/wiki/2026_Strait_of_Hormuz_crisis">2026 Strait of Hormuz crisis - Wikipedia</a></li>

</ul>
</details>

**标签**: `#Markets`, `#Artificial intelligence`, `#Federal Reserve`, `#Oil`, `#Bitcoin`

---

<a id="item-finance-news-2"></a>
### [工行、农行、建行计划 2027 年把网络安全预算提高约 10%至 15%](https://www.reuters.com/world/chinese-banks-raise-cybersecurity-spending-2027-ai-hacking-fears-mount-sources-2026-12-28/) ⭐️ 7.0/10

路透社 12 月 28 日援引三名知情人士称，工商银行、农业银行和建设银行计划把 2027 年网络安全预算提高约 10%至 15%，资金将用于系统升级、安全管控和抗量子加密试点；其中一家银行计划增幅约 15%，而该行今年的增幅不到 5%。

telegram · zaihuapd · 12月28日 12:09

**「背景」** 这轮预算加码的动因是防范 AI 辅助的黑客攻击，以及改造现有加密系统；抗量子加密即预先替换掉可能被未来量子计算机破解的现有加密方式，目前仍在试点阶段。

**「影响」** 按一家国有大行改用抗量子加密每年可能花费逾 5000 万元估算，相关安全采购的成交量可能增加，自 10 月以来至少已有民生银行、苏州银行等四家银行发布相关采购信息。

**标签**: `#cybersecurity`, `#Chinese banks`, `#AI risk`, `#post-quantum cryptography`, `#corporate budgets`

---

<a id="item-finance-news-3"></a>
### [美国国防部将长鑫存储移出“中国军事企业”名单](https://public-inspection.federalregister.gov/2026-26493.pdf) ⭐️ 7.0/10

美国国防部已将长鑫存储（CXMT）从 1260H“中国军事企业”名单中移除，通知定于 12 月 29 日刊登在《联邦公报》。国防部称此举是为遵循美国哥伦比亚特区联邦巡回上诉法院 8 月 18 日就禾赛科技案作出的判决，并保留以其他或补充理由将其重新列入名单的权利。

telegram · zaihuapd · 12月29日 01:50

**「背景」** 1260H 名单是美国国防部依据 2021 财年《国防授权法案》维护、按年更新的中国军事企业清单，上一次公布是在 6 月 10 日；长鑫存储是总部位于安徽合肥的内存芯片（DRAM）制造商。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://modeldiplomat.com/learn/glossary/section-1260h-list">Section 1260 H Chinese Military Companies List</a></li>
<li><a href="https://en.wikipedia.org/wiki/ChangXin_Memory_Technologies">ChangXin Memory Technologies - Wikipedia</a></li>

</ul>
</details>

**标签**: `#semiconductors`, `#US-China relations`, `#sanctions`, `#Defense Department`, `#CXMT`

---

## 体育

<a id="item-sports-news-1"></a>
### [凯杰尔查首马破二仍慢 11 秒](https://www.bbc.co.uk/sport/athletics/articles/cr868d6wg9w3o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 8.0/10

约米夫·凯杰尔查在马拉松首秀中跑进两小时以内，但比被载入史册的那位选手慢了 11 秒。报道未说明具体成绩，也未确认那位率先进入历史纪录的选手姓名。

rss · BBC Sport · 12月28日 11:14

**「背景」** 多年来，运动员一直在尝试突破马拉松两小时大关。

**「后续」** 据维基百科条目，凯杰尔查在 2026 年伦敦马拉松以 1:59:41 获得亚军，成为继萨巴斯蒂安·萨维之后第二位在符合纪录认定条件的马拉松中跑进两小时的选手。BBC 报道还称，四个月后他在布宜诺斯艾利斯以 56:51 夺回男子半程马拉松世界纪录，将雅各布·基普利莫的旧纪录缩短 29 秒。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://en.wikipedia.org/wiki/Yomif_Kejelcha">Yomif Kejelcha - Wikipedia</a></li>
<li><a href="https://www.bbc.com/sport/athletics/articles/cr868d6wg9w3o">Yomif Kejelcha : The other sub- two hour marathon runner - BBC Sport</a></li>

</ul>
</details>

**标签**: `#Athletics`, `#Marathon`, `#Yomif Kejelcha`, `#Two-hour marathon barrier`, `#Record performance`

---

<a id="item-sports-news-2"></a>
### [消息人士：特罗特兄弟均前交叉韧带撕裂](https://www.espn.com/nfl/story/_/id/50905521/trotter-brothers-suffer-torn-acls) ⭐️ 7.0/10

据 ESPN 报道，坦帕湾海盗线卫乔赛亚·特罗特与费城老鹰线卫小杰迈亚·特罗特这对兄弟均在 2026 赛季 NFL 第 16 周遭遇前交叉韧带撕裂。报道称，两人本赛季均表现出色。

rss · ESPN Sports · 12月29日 01:45

**「背景」** 特罗特兄弟是前 NFL 线卫杰迈亚·特罗特之子；老特罗特曾四次入选职业碗，在 NFL 征战 11 个赛季，其中 8 个赛季效力于老鹰。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.usatoday.com/story/sports/nfl/2026/12/28/jeremiah-josiah-trotter-torn-acls-eagles-buccaneers/93403954007/">Josiah and Jeremiah Trotter Jr. both suffer torn ACLs in Week 16</a></li>

</ul>
</details>

**标签**: `#NFL`, `#Tampa Bay Buccaneers`, `#Philadelphia Eagles`, `#ACL injuries`, `#Josiah Trotter`, `#Jeremiah Trotter Jr.`

---

<a id="item-sports-news-3"></a>
### [枫叶队任命加兰特为临时主帅](https://www.espn.com/nhl/story/_/id/50905241/with-long-way-go-chayka-maple-leafs-turn-gallant) ⭐️ 7.0/10

据 12 月 29 日报道，多伦多枫叶队总经理约翰·查伊卡在 NHL 赛季中段任命杰拉德·加兰特为球队临时主教练，希望他带队扭转颓势。查伊卡此举表明，尽管枫叶队表现低迷、看起来比以往任何时候都更远离争冠行列，他并不打算放弃本赛季。

rss · ESPN Sports · 12月29日 01:45

**「背景」** 枫叶队此次换帅伴随教练组调整：俱乐部公告显示，主教练吉姆·希勒（Jim Hiller）被解职，加兰特出任临时主教练。

**「后续展望」** 加兰特将在赛季剩余阶段带队，球队仍有超过半个赛季的比赛来争取扭转局面；来源未说明这项临时任命何时结束或是否会转正。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.nhl.com/mapleleafs/news/maple-leafs-announce-changes-to-coaching-staff">Gerard Gallant named interim head coach; Jim Hiller relieved ...</a></li>

</ul>
</details>

**标签**: `#NHL`, `#Toronto Maple Leafs`, `#Gerard Gallant`, `#John Chayka`, `#coaching change`

---

<a id="item-sports-news-4"></a>
### [二号种子范维恩遭 31 号种子格尼逆转，无缘 PDC 世锦赛](https://www.bbc.co.uk/sport/darts/articles/crwyywd0p0d7o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

据 12 月 28 日的报道，二号种子吉安·范维恩已被淘汰出 PDC 世界飞镖锦标赛，31 号种子达里尔·格尼完成一场惊人逆转将其击败。该报道未披露具体比分、比赛轮次或赛事地点，也未说明格尼下一轮的对手。

rss · BBC Sport · 12月28日 23:10

**标签**: `#Darts`, `#PDC World Championship`, `#Gian van Veen`, `#Daryl Gurney`

---

<a id="item-sports-news-5"></a>
### [法拉利接触前红牛领队霍纳](https://www.bbc.co.uk/sport/formula1/articles/cqd00j2734pxo?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

BBC Sport 于 2026 年 12 月 28 日报道，法拉利已就空缺的车队领队职位接触前红牛车队领队克里斯蒂安·霍纳。报道目前只提到这次接触，并未确认任命或协议条款。

rss · BBC Sport · 12月28日 16:25

**「背景」** 霍纳于 2025 年 7 月被红牛车队解职，此后一直离开 F1；据《The Athletic》报道，双方在两个月后就 6700 万英镑（约 8850 万美元）和解金敲定离职事宜。BBC Sport 称，霍纳对该职位有兴趣，但前提是获得他认为必要的控制权。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://www.bbc.com/sport/formula1/articles/cqd00j2734pxo">F1: Christian Horner in the running to be Ferrari team boss - BBC Sport</a></li>
<li><a href="https://www.nytimes.com/athletic/7862737/2026/12/14/christian-horner-ferrari-team-principal-candidates/">Could Christian Horner manage F1’s ‘impossible job’ and take Ferrari ...</a></li>

</ul>
</details>

**标签**: `#Formula 1`, `#Ferrari`, `#Red Bull Racing`, `#Christian Horner`, `#team principal`

---

<a id="item-sports-news-6"></a>
### [贝丁厄姆 182 分助南非掌控第二场测试赛](https://www.bbc.co.uk/sport/cricket/articles/cqx22p5z2161o?at_medium=RSS&amp;at_campaign=rss) ⭐️ 7.0/10

在南非与英格兰的第二场测试赛第三天，大卫·贝丁厄姆在百夫长球场打出 182 分，帮助南非取得强势位置。英格兰若要赢得这场比赛，将不得不完成一次历史性的追逐。比赛尚未结束。

rss · BBC Sport · 12月28日 16:06

**「后续」** 比赛将在第四天继续进行，英格兰仍需完成历史性的追逐才能获胜。

**标签**: `#Cricket`, `#Test cricket`, `#South Africa`, `#England`, `#David Bedingham`

---
{% endraw %}
