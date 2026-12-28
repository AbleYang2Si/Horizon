---
layout: default
title: "Horizon Summary: 2026-12-28 (EN)"
date: 2026-12-28
lang: en
---

{% raw %}
> From 45 items, 8 important content pieces were selected

---

**Technology News**
1. [MinerU Document Parser Gains 963 GitHub Stars in a Day](#item-tech-news-1) ⭐️ 7.0/10
2. [Collision Attacks on 38-Round SHA-512, Not Full Standard](#item-tech-news-2) ⭐️ 7.0/10
3. [Asahi Linux 7.4 Report Details Apple Silicon Enablement](#item-tech-news-3) ⭐️ 7.0/10
4. [Epoch AI analysis: Nvidia AI chips use 6–9% of EUV capacity](#item-tech-news-4) ⭐️ 7.0/10
5. [Anthropic says Claude Desktop device check was anti-abuse test, now off](#item-tech-news-5) ⭐️ 7.0/10
6. [OpenAI Says Internal AI Proved Stronger BSD Conjecture Form](#item-tech-news-6) ⭐️ 7.0/10
7. [China Reports Windows Trojan Stealing AI Credentials and Mining Crypto](#item-tech-news-7) ⭐️ 7.0/10

**Financial News**
1. [Trump Declines to Sign Chip Export Control Bill, Letting It Become Law Jan. 1](#item-finance-news-1) ⭐️ 8.0/10

---

## Technology News

<a id="item-tech-news-1"></a>
### [MinerU Document Parser Gains 963 GitHub Stars in a Day](https://github.com/opendatalab/MinerU) ⭐️ 7.0/10

MinerU, an open-source Python library that converts complex PDFs and Office documents into Markdown or JSON for LLM and agentic workflows, appeared in GitHub's daily trending repositories on December 28, 2026, adding 963 stars that day. The repository lists 87,621 total stars. The listing provides no new version, feature, or benchmark details; the reported change is its trending visibility and daily star count.

github · opendatalab · Dec 28, 08:17

**「Background」** Converting PDFs and Office documents into Markdown or JSON is a preprocessing step in LLM and agent pipelines, which operate on text representations rather than original page layouts. MinerU is a Python project from opendatalab positioned specifically for this document-conversion use case.

**Tags**: `#document-parsing`, `#LLM-workflows`, `#open-source`, `#Python`, `#PDF`

---

<a id="item-tech-news-2"></a>
### [Collision Attacks on 38-Round SHA-512, Not Full Standard](https://eprint.iacr.org/2026/3595) ⭐️ 7.0/10

A new cryptanalysis paper reports collision attacks on a reduced 38-round variant of SHA-512, advancing work on weakened versions but not breaking the full 80-round standard. The accompanying analysis characterizes the result as meaningful progress with substantially lower complexity, while warning that the headline overstates its practical impact. No practical attack on deployed full-round SHA-512 is claimed.

hackernews · quantumauditlab · Dec 27, 11:10 · [Discussion](https://news.ycombinator.com/item?id=51072633)

**「Background」** SHA-512 is the 64-bit member of the NIST SHA-2 hash family \(FIPS PUB 180-4\), and the full algorithm uses 80 rounds. Reduced-round collision attacks are used in cryptanalysis to probe a design's security margin without claiming a break of the deployed function.

**「Impact」** No immediate change is required for systems using standard full-round SHA-512, because the reported attacks do not apply to the deployed 80-round construction.

**「Community Discussion」** Commenters emphasized that the title overstates the result: one noted that attacks are known to reach 57 rounds, still short of the 80-round standard, and another pointed to a sharp cost cliff between 38 rounds \(about 2^53.58 compressions\) and 39 rounds \(2^93.01\), suggesting the result does not generalize easily. A separate commenter argued the broader lesson is to favor larger security margins, but that is a forward-looking opinion rather than a demonstration of an attack on SHA-512.

<details><summary>References</summary>
<ul>
<li><a href="https://eprint.iacr.org/2026/3595">New Collision Attacks on SHA - 512 | IACR Cryptology ePrint Archive</a></li>

</ul>
</details>

**Tags**: `#cryptography`, `#SHA-512`, `#collision attacks`, `#cryptanalysis`, `#information security`

---

<a id="item-tech-news-3"></a>
### [Asahi Linux 7.4 Report Details Apple Silicon Enablement](https://asahilinux.org/2026/12/progress-report-7-4/) ⭐️ 7.0/10

Asahi Linux's 7.4 progress report covers continued reverse-engineering and hardware-enablement work for running Linux on Apple Silicon. A quoted excerpt in community discussion highlights the report's Apple trackpad and Taptic Engine breakdown, including how timed vibrations can be made to constructively interfere at a chosen point on the trackpad surface.

hackernews · hjun1052 · Dec 27, 10:13 · [Discussion](https://news.ycombinator.com/item?id=51072336)

**「Background」** The Taptic Engine is configured through HID requests sent over the same interface used for trackpad HID reports, and Asahi's report credits Yicong with building a HID driver to initialize and configure it similarly to macOS \(tool-2-1\); Phoronix also highlights the new Taptic Engine HID driver \(tool-2-2\). An earlier 7.1 progress report had listed M3 audio, CPU frequency switching, big.LITTLE scheduling, Wi-Fi, Bluetooth, NVMe, keyboard, and trackpad work \(tool-2-3\).

**「Community discussion」** Commenters praised the report's technical depth, with one calling the trackpad breakdown more detailed than anything they had seen; others reported practical barriers to adoption, including waiting for Touch ID support and concerns about battery life and a historical sleep bug on the M1 Air. One user reported a positive NixOS-on-M1-Pro experience, while another said a prior site-access ban left a lasting negative impression.

<details><summary>References</summary>
<ul>
<li><a href="https://asahilinux.org/2026/12/progress-report-7-4/">Progress Report : Linux 7 . 4 - Asahi Linux</a></li>
<li><a href="https://www.phoronix.com/news/Asahi-Linux-EOY2026">Asahi Linux Ending Out 2026 With Trackpad ... - Phoronix</a></li>
<li><a href="https://pasqualepillitteri.it/en/news/20370/linux-7-4-first-device-trees-apple-m4-macbook-neo">Linux 7 . 4 Arrives With First Device Trees for Apple M4, MacBook Neo</a></li>

</ul>
</details>

**Tags**: `#Asahi Linux`, `#Apple Silicon`, `#Linux kernel`, `#hardware reverse engineering`, `#open source`

---

<a id="item-tech-news-4"></a>
### [Epoch AI analysis: Nvidia AI chips use 6–9% of EUV capacity](https://epoch.ai/data-insights/nvidia-euv-capacity-share) ⭐️ 7.0/10

An Epoch AI analysis estimates that Nvidia's AI chips use roughly 6–9% of global EUV lithography capacity, up from about 1% in 2023. The available summary presents this as a share estimate and does not detail the underlying methodology or identify which Nvidia products are counted. It places the increase in the context of semiconductor supply chains and AI hardware demand.

hackernews · acossta · Dec 27, 13:29 · [Discussion](https://news.ycombinator.com/item?id=51073598)

**「Background」** EUV lithography is tied to advanced chip miniaturization and foundry capacity expansion, and ASML had a dominant market presence in EUV systems, according to a Dataintelo market report. Nvidia's share therefore reflects exposure to a concentrated step in leading-edge chip production.

**「Community discussion」** Commenters disputed how to interpret the low share: one argued that many smartphone, CPU, GPU, and server chips already use EUV nodes, while another asked what consumes the rest of global capacity. A further commenter described concentration of EUV tool production in one Dutch company as a supply-chain vulnerability.

<details><summary>References</summary>
<ul>
<li><a href="https://dataintelo.com/report/euv-lithography-systems-market">EUV Lithography Systems Market Size, Share &amp; Forecast... | Dataintelo</a></li>

</ul>
</details>

**Tags**: `#NVIDIA`, `#EUV lithography`, `#AI hardware`, `#semiconductor supply chain`

---

<a id="item-tech-news-5"></a>
### [Anthropic says Claude Desktop device check was anti-abuse test, now off](https://twitter.com/addyosmani/status/2137276318526148657) ⭐️ 7.0/10

Anthropic has acknowledged and shut down a Claude Desktop device-check effort after reports that its Umber Finch module ran 153 system queries in an offline test and generated a 136-field report covering unique device identifiers, hardware, language and time zone, proxy and listening ports, keyboard/mouse activity, Secure Boot/TPM state, VM indicators, and whether port 7890 associated with Clash proxies was in use. Claude Code has separate collection logic that reportedly includes account ID, working directory, and Git branch. Anthropic said the test applied to some Claude Desktop accounts to identify account farming and resale of Claude access, did not read chat content, and would be explained further if adopted for anti-abuse. The “trojan” label comes from the discussion headline and commenters, not from Anthropic’s statement.

hackernews · stefan\_ · Dec 28, 02:32 · [Discussion](https://news.ycombinator.com/item?id=51080837)

**「Background」** Umber Finch is the specific device-check component at issue rather than the Claude Desktop interface itself. A community reverse-engineering report includes the original encrypted payload, its 32-byte decryption key, the decrypted wasm/WAT, wrapper code, and a verification script, giving outside researchers material to reconstruct what the module did.

**「Impact」** Because the module was shipped encrypted with no local decryption key and the report was sent back encrypted, administrators could not verify from network traffic alone what device data left a Claude Desktop machine; auditing the check would require vendor documentation or endpoint-level controls.

**「Community Discussion」** The most detailed commenter, tekacs, reported that the 255 KB resources/umber-finch.bin contained ciphertexts but no local decryption key, and that the server gate sent the key in /device\_check\_token before an encrypted report went back to Anthropic; they argued this was poor practice regardless of whether the payload was malicious. Other commenters debated broader trust in Anthropic and in shell-capable coding agents such as Claude Code, with several saying the encrypted design itself undermined confidence.

<details><summary>References</summary>
<ul>
<li><a href="https://github.com/LiteLoaderCC/claude-risk-control-report/blob/main/README.en.md">claude -risk-control-report/README.en.md at main...</a></li>

</ul>
</details>

**Tags**: `#security`, `#privacy`, `#Claude Desktop`, `#Anthropic`, `#encrypted binaries`

---

<a id="item-tech-news-6"></a>
### [OpenAI Says Internal AI Proved Stronger BSD Conjecture Form](https://the-decoder.com/openai-says-its-ai-has-now-solved-the-stronger-version-of-a-millennium-prize-problem/) ⭐️ 7.0/10

OpenAI claims an internal AI model has proved a stronger form of the Birch and Swinnerton-Dyer \(BSD\) conjecture, one of the seven Millennium Prize problems, and posted the result on GitHub. The announcement came six days after OpenAI presented a proof of a weaker form on December 19. Both proofs still require independent review and verification, and the report says the model proposed two new mathematical theories, one of which alone spans four companion papers. Abhishek Saha, a London mathematics professor, said the output shows signs resembling recursive self-improvement.

telegram · zaihuapd · Dec 27, 13:53

**「Background」** The BSD conjecture is one of the seven Millennium Prize problems. OpenAI's stronger-form claim follows its December 19 claimed proof of a weaker form, so the new GitHub posting is a direct escalation of an earlier claim rather than a standalone first result.

**Tags**: `#AI for math`, `#BSD conjecture`, `#OpenAI`, `#proof verification`, `#research claims`

---

<a id="item-tech-news-7"></a>
### [China Reports Windows Trojan Stealing AI Credentials and Mining Crypto](https://www.chinanews.com.cn/gn/2026/12-28/10755870.shtml) ⭐️ 7.0/10

China's National Computer Virus Emergency Response Center \(CVERC\) and other institutions recently reported a Windows trojan targeting AI development environments that remains resident in the background, diverts CPU and GPU resources to cryptomining, and steals saved login credentials. According to the report, it masquerades as a Windows system service, uses delayed sleep and anti-debugging techniques to evade detection, and can run seven mining programs covering more than 30 cryptocurrencies. It targets credentials stored by AI coding assistants including Claude Code and Cursor IDE, messaging apps Telegram and Discord, and 18 browsers, which the report says could lead to sensitive-data leaks and financial losses. The report summary does not identify affected versions, indicators of compromise, or remediation steps.

telegram · zaihuapd · Dec 28, 06:00

**「Why It Works」** Registering as a Windows system service lets a program start automatically and run without an interactive window, a persistence mechanism that can make malicious background processes harder to notice. Developer workstations hold login credentials for both AI coding tools and browsers, so a single infostealer can reach multiple types of accounts.

**「Developer Impact」** On an infected Windows system, developers could lose credentials for AI coding assistants, messaging accounts, and browsers while their machines' CPU and GPU capacity is consumed by mining, making unusual service persistence and resource use relevant detection signals beyond application-level login activity.

**Tags**: `#cybersecurity`, `#AI development tools`, `#malware`, `#credential theft`, `#cryptomining`

---

## Financial News

<a id="item-finance-news-1"></a>
### [Trump Declines to Sign Chip Export Control Bill, Letting It Become Law Jan. 1](https://apnews.com/article/trump-china-chips-nvidia-controls-c71d4ef00d5decd2a4ab04734edd265d) ⭐️ 8.0/10

President Trump said he will not sign the 2026 Export Controls Modernization Act, calling it "unnecessary" and harmful to U.S.-China relations, but he also said he will not veto it, so the bill becomes law automatically on Jan. 1, 2027. The law writes specific chip performance thresholds into statute, including a ban on exporting Nvidia Blackwell-class AI chips to China, and adds restrictions on remote cloud access to U.S. chips, transshipment through third countries, and servicing of allied chipmaking equipment.

telegram · zaihuapd · Dec 28, 01:01

**「Background」** U.S. limits on selling advanced chips to China have until now rested on Commerce Department rules, which presidents could loosen on their own; Congress passed this bill unanimously on Dec. 21, 2026, and without a signature or a veto it takes effect after the 10-day period. Foreign governments have objected to its provisions extending U.S. rules to their firms, and the European Commission and the Dutch government said they regret the extraterritorial clauses.

**「Who is affected」** Equipment makers such as ASML and Tokyo Electron would need U.S. licenses to maintain and service machines already sold, while Samsung and SK Hynix's memory chip plants in China received an exemption that still requires annual permits for certain equipment.

<details><summary>References</summary>
<ul>
<li><a href="https://www.aljazeera.com/news/2026/12/28/trump-refuses-to-sign-us-congresss-effort-to-restrict-chip-sales-to-china">Trump refuses to sign US Congress’s effort to restrict chip ... | Al Jazeera</a></li>
<li><a href="https://www.sidley.com/en/insights/newsupdates/2026/12/congress-passes-new-ai-chip-export-controls-five-key-takeaways">Congress Passes New AI Chip Export Controls: Five Key ...</a></li>

</ul>
</details>

**Tags**: `#export controls`, `#semiconductors`, `#US-China relations`, `#Nvidia`, `#AI policy`

---
{% endraw %}
