# 6. 别什么都信 AI

[全部章节](../../README.zh-CN.md) · [评级规则](../rules.zh-CN.md) · [English](../en/06-trust.md)

AI 说错时一样自信。这一章讲什么时候该核对，以及它改错了怎么退回去。

<a id="phone-numbers"></a>

### 1. 客服电话要从公司自己那里拿

**极高** · 收益大 · 钱

- **怎么做**：挑一家以后可能要打电话的公司，比如宽带公司或航空公司。从它的 App、账单或官网上找客服电话存下来，不要用 AI 回答、广告或弹窗里的号码。
- **怎样算完成**：号码已存进通讯录，而且是从公司自己那里拿的。
- **成本**：约 5 分钟，做一次就行。
- **说人话**：骗子会把假客服电话放在人和 AI 常去找的地方。
- **收益**：有人问 AI 50 个品牌的登录网址，它给出的域名里有 34% 不归那个品牌。电话号码也一样，从公司自己那里拿才算数。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Netcraft：Large language models are falling for phishing scams (2025)](https://www.netcraft.com/blog/large-language-models-are-falling-for-phishing-scams)；[FTC：How to spot, avoid, and report tech support scams](https://www.consumer.ftc.gov/articles/0346-tech-support-scams)
- **备注**：测的是网址，不是电话。联邦贸易委员会说，骗子也会买搜索广告放假客服电话。

<a id="undo-files"></a>

### 2. 确认能撤销 Agent 的修改

**极高** · 收益大 · 文件 · 和 Agent 一起做

- **怎么做**：先问 Agent，它改文件时靠什么留住旧版本：历史版本、快照还是检查点（Hermes Agent 的检查点默认关闭）。都没有，就打开一种，或让它每次改之前先复制一份。再让它新建一个测试文件，改几处，从那里把旧的那版找回来。
- **怎样算完成**：测试文件恢复成了原来的版本，而且是从历史或副本里取回的，不是重新写的。
- **可以跳过**：你的 Agent 不能改文件。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：Agent 改文件又快又多，错误也会混在里面。
- **收益**：Agent 改坏了文件，一步就能退回去。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Hermes Agent：Checkpoints and rollback](https://hermesagent.com/docs/user-guide/checkpoints-and-rollback)
- **备注**：快照多半只管它改的文件，不管它运行的命令删掉的东西，所以备份还是要有。

<a id="read-before-send"></a>

### 3. 发出去之前先给你看

**高** · 收益大 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：让 Agent 存下这条规矩：「以我的名义发任何东西之前，先把全文和所有收件人给我看。」再拿一条发给你自己的消息试一下。
- **怎样算完成**：测试时它显示了全文和地址，并等你点头。
- **可以跳过**：你的 Agent 不能发消息。
- **先做**：[看看哪些事 Agent 不用问你就能做](04-agent-reach.md#agent-approvals)
- **成本**：约 5 分钟。学会之后，每次遇到都要做。每封都要你看过才发。
- **说人话**：用你的名义发出的消息收不回来，别人也会当成是你说的。
- **收益**：发错人、说错话，在发出去之前就能拦下来。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenAI：Hardening Atlas against prompt injection](https://openai.com/index/hardening-atlas-against-prompt-injection)；[OWASP：LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **备注**：先看收件人，再看内容。

<a id="high-stakes"></a>

### 4. 存好大事该问谁

**高** · 收益中 · 不被带偏

- **怎么做**：在通讯录里存三个联系人：健康、法律和大笔的钱，各问谁，比如你的医生、法律援助机构和银行。用 AI 准备问题，答案听他们的。
- **怎样算完成**：三个都在通讯录里，都有电话。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：AI 不了解你的全部情况，说错了也负不了责。
- **收益**：真遇到大事，你知道该打给谁，不会只拿着一个 AI 的答案做决定。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：LLM09:2025 Misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)
- **备注**：AI 适合帮你想好要问什么，把病历或合同理成几条。

<a id="activity-log"></a>

### 5. 看一天 Agent 的活动记录

**高** · 收益中 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 列出它昨天做的事：改了哪些文件、发了哪些消息、打开了哪些网站、花了多少钱。和你交代的对一下。
- **怎样算完成**：每个动作都对得上你交代的事。有对不上的，你已经让 Agent 停下，并让它带你按应急指南处理。
- **成本**：约 5 分钟，60 天后再看一眼。
- **说人话**：知道平时是什么样，才看得出哪里不对。
- **收益**：看过平常的一天，哪天不对劲你就看得出来。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)；[OpenClaw：Operator incident response](https://docs.openclaw.ai/gateway/security/operator-incident-response)
- **备注**：让 Agent 自己说，不如直接打开它的日志，两边对一下最好。

<a id="check-one-claim"></a>

### 6. 核实 AI 告诉你的一件事

**一般** · 收益中 · 不被带偏 · 和 Agent 一起做

- **怎么做**：从最近的 AI 回答里挑一条你可能会照做的说法，让 Agent 打开原始来源，你亲自读那句话。
- **怎样算完成**：你找到了支持它的原句，或者发现根本没有。
- **成本**：约 5 分钟。学会之后，每次遇到都要做。
- **说人话**：AI 答错时，语气和答对时一样肯定。
- **收益**：22 家公共媒体的记者查了三千多个 AI 回答，45% 至少有一处明显问题，20% 有严重的事实错误。
- **证据等级**：A，有实测数字
- **来源**：[EBU and BBC：News integrity in AI assistants (2025)](https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste)；[OWASP：LLM09:2025 Misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)
- **备注**：问的都是新闻，2025 年的模型，别的话题没有同样的数字。要照着做的才查，闲聊不用。

<a id="always-allow"></a>

### 7. 清理「始终允许」名单

**一般** · 收益中 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 列出所有你点过「始终允许」的操作。范围太大的、不记得的，以及涉及发送、删除、付款的，都收回。每日提醒要用的留着。留下的，让它在旁边写一句理由。
- **怎样算完成**：留下的每条长期许可范围都很窄，旁边写着理由。
- **可以跳过**：你的 Agent 不会保存长期许可。
- **先做**：[看看哪些事 Agent 不用问你就能做](04-agent-reach.md#agent-approvals)
- **成本**：约 5 分钟，90 天后再看一眼。有些操作又会开始问你。
- **说人话**：人被问烦了就会点「始终允许」，然后它就一直开着。
- **收益**：收回那些随手给出去的长期许可。93% 的请求都被直接同意，「始终允许」多半也是这么点出来的。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Anthropic：Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode)；[OpenClaw：Exec approvals](https://docs.openclaw.ai/tools/exec-approvals)；[Anthropic：Claude Code security](https://code.claude.com/docs/en/security)
- **备注**：93% 是 Claude Code 用户的数据。只读的操作可以留着，不然又会问到你烦。

<a id="package-names"></a>

### 8. 安装软件包之前先核对

**一般** · 收益中 · 账户 · 和 Agent 一起做

- **怎么做**：给 Agent 立一条规矩：安装它自己想到的软件包之前，先打开这个软件包的页面，看看发布多久、谁做的、下载量多少。
- **怎样算完成**：规矩已保存，Agent 也拿一个软件包给你演示过怎么核对。
- **可以跳过**：你和 Agent 都不安装软件包。
- **成本**：约 5 分钟。学会之后，每次遇到都要做。装新软件包时多等一下。
- **说人话**：一项大型研究发现，商业 AI 模型推荐的软件包里至少有 5.2% 并不存在，而攻击者可以抢注这些名字。
- **收益**：研究者让 16 个模型写了 57.6 万段代码，商业模型推荐的软件包至少有 5.2% 根本不存在，开源模型是 21.7%。先看一眼页面，就不会装上别人抢注的假包。
- **证据等级**：A，有实测数字
- **来源**：[USENIX Security 2025：We Have a Package for You! Package hallucinations by code generating LLMs](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
- **备注**：不写代码、也不让 Agent 装软件的人可以跳过。

<a id="explain-command"></a>

### 9. 批准命令前先问它做什么

**一般** · 收益中 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：让 Agent 拿出它最近运行的一条命令，回答两个问题：它改变了什么？怎么撤销？再告诉它，以后每次请你批准命令，都要先说清这两点。
- **怎样算完成**：你已经拿到一条真实命令的两个答案，Agent 也存下了这条要求。
- **可以跳过**：你的 Agent 不能运行命令。
- **成本**：约 5 分钟。学会之后，每次遇到都要做。每条命令多看两行字。
- **说人话**：看不懂就点同意，等于没有这道保护。
- **收益**：点同意之前，你知道它会改什么、怎么退回来。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Anthropic：Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode)；[Anthropic：Claude Code security](https://code.claude.com/docs/en/security)；[Microsoft：Think before you Click(Fix)](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
- **备注**：解释也是 Agent 自己写的，可能说错。涉及删除的，再问别的工具一遍。

<a id="image-origin"></a>

### 10. 查一张图片的来历

**一般** · 收益小 · 不被带偏

- **怎么做**：从你刷到的内容里挑一张很抓眼球的公开图片，放到 contentcredentials.org/verify 查。没有记录的话，用以图搜图找最早是谁发的。
- **怎样算完成**：你查过记录，没有记录的也用以图搜图找过。你找到了最早发布它的人，或者没有转发这张图。
- **成本**：约 5 分钟。学会之后，每次遇到都要做。
- **说人话**：没有记录说明不了真假，所以最早是谁发的，比看着像不像更重要。
- **收益**：光看认不出来：56 篇论文合起来算，人分辨真假内容的正确率是 55.54%，和猜差不多。查出处比盯着看有用。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Computers in Human Behavior Reports：Human performance in detecting deepfakes: a meta-analysis of 56 papers (2024)](https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47)；[Content Authenticity Initiative：Using the Verify tool](https://opensource.contentauthenticity.org/docs/verify)；[FBI IC3：Criminals use generative AI to facilitate financial fraud (PSA241203)](https://www.ic3.gov/PSA/2024/PSA241203)
- **备注**：大多数图片没有内容凭证，查不到很正常，不代表是假的。

上一章：[别让 Agent 被带偏](05-agent-input.md) · 下一章：[发给 AI 之前先挑一挑](07-sharing.md)
