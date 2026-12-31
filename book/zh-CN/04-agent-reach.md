# 4. 别让 Agent 想动什么就动什么

[全部章节](../../README.zh-CN.md) · [评级规则](../rules.zh-CN.md) · [English](../en/04-agent-reach.md)

它能用哪些工具、看哪些文件、花多少钱、听谁的话。用不着 Agent 的可以跳过第 4、5 章。

<a id="agent-who-can-talk"></a>

### 1. 看看谁能给 Agent 发消息

**极高** · 收益大 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 列出每个聊天软件里谁可以给它发消息。只留你点名的人，别对所有人开放。
- **怎样算完成**：名单里只有你和你选的人；陌生人要先配对，或者得不到回复。
- **可以跳过**：你的 Agent 没有接任何聊天软件。
- **成本**：约 5 分钟，90 天后再看一眼。
- **说人话**：能给 Agent 发消息的人，都可以试着对它下命令。
- **收益**：陌生人发来的话，Agent 不再当命令听。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenClaw：Access control and allowlists](https://docs.openclaw.ai/gateway/security/access-control)；[Hermes Agent：Security](https://hermesagent.com/docs/user-guide/security)
- **备注**：群聊也算。拉进一个新群，群里的人可能都能对它说话。

<a id="agent-exposed"></a>

### 2. 确认 Agent 没有暴露在公网上

**极高** · 收益大 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 检查：它的网页或网关是不是只有这台电脑能打开，要不要登录。外面的人也能连上的话，就关掉外部访问，或者要求登录。OpenClaw 可以用 `openclaw security audit` 来查。
- **怎样算完成**：只有你自己的电脑或私有网络能打开它，或者必须登录才能用。
- **可以跳过**：你的 Agent 由服务商托管，你只是登录使用。
- **成本**：约 3 分钟，90 天后再看一眼。
- **说人话**：谁都能连上的 Agent，等于谁都能用的电脑。
- **收益**：外面的人连不上，你电脑上的文件和账户就不会被陌生人拿去用。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenClaw：Running the security audit](https://docs.openclaw.ai/gateway/security/running-the-audit)；[OpenClaw：Gateway security](https://docs.openclaw.ai/gateway/security)
- **备注**：自己搭在电脑或服务器上的都要查，用浏览器打开的也算。只有服务商托管的才可以跳过。

<a id="agent-approvals"></a>

### 3. 看看哪些事 Agent 不用问你就能做

**高** · 收益大 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 读一遍自己的设置，列出它不用你点头就能做的事：运行命令、改文件、删文件、发消息、买东西。你挑出哪些必须先问，让它照着改。
- **怎样算完成**：你挑出来的每一类，设置里都改成了先问你；没有这种设置的，已经写进 Agent 的长期指令。
- **成本**：约 5 分钟，90 天后再看一眼。重要的几类操作要等你点头。
- **说人话**：Agent 难免会理解错。重要的事要先问你，错了也能早点拦住。
- **收益**：发送、删除、付款这几样先问过你，Agent 听错一句话也闯不了大祸。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Anthropic：Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode)；[OWASP：LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)；[OpenClaw：Exec approvals](https://docs.openclaw.ai/tools/exec-approvals)；[Hermes Agent：Security](https://hermesagent.com/docs/user-guide/security)；[Anthropic：Claude Code security](https://code.claude.com/docs/en/security)
- **备注**：别样样都要问。Anthropic 自己的数据里，用户对弹出的请求有 93% 直接点了同意，问太多就没人看了。

<a id="agent-folders"></a>

### 4. 只给 Agent 一个文件夹

**高** · 收益大 · 隐私 · 和 Agent 一起做

- **怎么做**：给 Agent 指定一个工作文件夹，收回它对个人目录其他部分的权限，尤其是放证件扫描件、合同和税务材料的地方。每日提醒要用的文件夹给它留着。再让它打开外面一个无关紧要的文件试试。
- **怎样算完成**：设置里写着这个文件夹；让它打开外面的文件时，它先问了你，或者打不开。
- **可以跳过**：你的 Agent 读不到你设备上的文件。
- **先做**：[备份 Agent 的配置](08-devices.md#agent-backup)
- **成本**：约 10 分钟，做一次就行。要让它看别的文件时，得先拷进来。
- **说人话**：Agent 能打开的东西，被骗时就可能发出去。
- **收益**：Agent 被骗时，你电脑上的文件它只拿得到这个文件夹里的。连着的账户要另外管。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Anthropic：Claude Code security](https://code.claude.com/docs/en/security)；[Hermes Agent：Security](https://hermesagent.com/docs/user-guide/security)
- **备注**：只在指令里写「别看别的文件夹」不算数，要在设置里限制，再试一次。

<a id="agent-keys"></a>

### 5. 找出散落在文件里的密钥

**高** · 收益大 · 账户 · Agent 可以替你查

- **怎么做**：让 Agent 在自己的配置、笔记和工作文件夹里找 API 密钥和令牌，只报告文件名和种类，也说清哪些文件夹没法查。每找到一个，你就去那个服务的网站上建一把新的，自己放进密钥存储，确认能用，再作废旧的，并把它从文件里删掉。
- **怎样算完成**：它查过的文件里已经没有密钥，Agent 规定用来存密钥的那个文件除外。
- **可以跳过**：你的 Agent 由服务商托管，你也没给过它密钥。
- **成本**：约 15 分钟，180 天后再看一眼。
- **说人话**：写在文本文件里的密钥，谁看到文件谁就能用。
- **收益**：散在文件里的密钥是最好偷的东西。有人扫过 ClawHub 上的技能，10.9% 里面直接写着密钥。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Snyk：ToxicSkills: malicious AI agent skills (February 2026)](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)；[OpenClaw：Secrets, storage, and logs](https://docs.openclaw.ai/gateway/security/secrets-and-storage)；[OWASP：LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **备注**：那个数字说的是公开的技能，不是你的电脑。光删文件不够，旧密钥一定要去网站上作废。

<a id="agent-spend-cap"></a>

### 6. 给 AI 账户设一个花费上限

**高** · 收益中 · 钱

- **怎么做**：在 AI 服务商的账单页面设好每月上限和用量提醒，看清到了上限是真的停用，还是只提醒你。先充值再用的，关掉自动充值，或给它设上限。真正的上限会让 Agent 停下，所以要够平常一个月用。
- **怎样算完成**：页面上显示着到了就停用的上限，或者自动充值已经关掉、设了上限。服务商只有提醒的，提醒已经打开。
- **可以跳过**：你用的是免费版或固定月费，不会多扣钱。
- **成本**：约 5 分钟，做一次就行。
- **说人话**：一个死循环、一把泄露的密钥或一个长任务，一夜就能跑出一大笔账单。
- **收益**：上限要是真能停用，密钥被偷、任务跑疯了，也就花到你定的数为止。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- **备注**：有的服务商到了只发提醒，不会停，设的时候看清楚。

<a id="agent-tools"></a>

### 7. 要一份 Agent 的完整工具清单

**高** · 收益中 · Agent 听你的 · Agent 可以替你查

- **怎么做**：让 Agent 列出它能用的全部工具、连接器和账户，分成四类：能看的、能改的、能发的、能花钱的。你给每一项标上「留」或「去掉」，让它把标好的清单存下来。
- **怎样算完成**：存下来的清单上，每一行都有你标的「留」或「去掉」。
- **成本**：约 5 分钟，90 天后再看一眼。
- **说人话**：没见过的东西没法限制，而工具总在不知不觉中变多。
- **收益**：你会看到一张完整的单子，知道它到底能动什么，后面几条都用得上。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **备注**：Agent 说自己有什么工具，偶尔会漏。和设置页面对一下。

<a id="agent-unused"></a>

### 8. 断开已经不用的工具

**高** · 收益中 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：打开标好的那份清单，没有就让 Agent 重新列。不想再给它用的，还有它最近一个月没用过的，都在设置里断开。每日提醒要用的留着。
- **怎样算完成**：让 Agent 重新列一遍，上面只剩你要留的。
- **先做**：[要一份 Agent 的完整工具清单](#agent-tools)
- **成本**：约 10 分钟，做一次就行。
- **说人话**：没人用的工具，在骗过 Agent 的人手里照样好用。
- **收益**：少一个工具，就少一条能被人利用的路。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **备注**：断开前看看每日提醒还用不用得着它。

<a id="agent-sandbox"></a>

### 9. 让命令在沙箱里跑

**一般** · 收益大 · 文件 · 和 Agent 一起做

- **怎么做**：打开 Agent 的沙箱或容器设置，让它运行的命令碰不到电脑的其他部分。让它在里面跑一条无害的命令，再看看每日提醒还能不能用。
- **怎样算完成**：设置已打开，Agent 也给你看了测试命令是在沙箱里跑的。
- **可以跳过**：你的 Agent 不能运行命令，在你的系统上没有沙箱，或者由服务商托管、碰不到你的电脑。
- **先做**：[备份 Agent 的配置](08-devices.md#agent-backup)
- **成本**：约 20 分钟，做一次就行。有些任务会因为碰不到外面而失败，要单独放行。
- **说人话**：有了沙箱，命令出了错也只影响沙箱里面，碰不到你的电脑。
- **收益**：命令跑错了，坏的是沙箱里面，你的电脑没事。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenClaw：Prompt injection](https://docs.openclaw.ai/gateway/security/prompt-injection)；[Hermes Agent：Security](https://hermesagent.com/docs/user-guide/security)；[Anthropic：Claude Code security](https://code.claude.com/docs/en/security)
- **备注**：你放进沙箱的文件夹和联网权限仍然是通的，沙箱不管那部分。

<a id="agent-own-accounts"></a>

### 10. 给 Agent 单独的账户

**一般** · 收益中 · 隐私 · 和 Agent 一起做

- **怎么做**：挑一件 Agent 现在用你自己的账户做的事，比如管日历或处理某一类邮件。给它单独开一个账户，只共享或转发这件事需要的内容，登录和银行邮件不要转。先连上新的，让它做一次，没问题再断开你的。
- **怎样算完成**：Agent 已经用新账户做过一次这件事，你自己的账户也断开了。
- **可以跳过**：你的 Agent 没有用你的任何账户，或者它的工作就是看你自己的邮箱。
- **成本**：约 15 分钟，做一次就行。多管一个账户，要给它看的东西得转过去。
- **说人话**：单独的账户限制了它能看到的东西，停掉它也不会把你自己锁在外面。
- **收益**：它出了错，受影响的是它自己的账户，不是你十年的邮件。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OWASP：LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/)；[OWASP：LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **备注**：共享和转发时别图省事把整个邮箱都给它。

<a id="agent-grants"></a>

### 11. 从账户那边查你给过的权限

**一般** · 收益中 · 隐私

- **怎么做**：打开邮箱或云账户的已关联应用页面（Google 是 myaccount.google.com/linkedapps），找到你的 Agent，去掉不需要的权限；只需要读的，服务提供只读就用只读重连。QQ、163 这类用授权码的邮箱，只删确定没有东西在用的授权码；你手机和电脑上的邮件 App 可能也各用着一个，删了就收不到信。
- **怎样算完成**：那里只剩你在用的应用或授权码，Agent 也没有超出它工作的权限。
- **先做**：[给 Agent 单独的账户](#agent-own-accounts)
- **成本**：约 10 分钟，180 天后再看一眼。
- **说人话**：在 Agent 里删掉一个工具，账户那边给出去的权限不一定跟着取消。
- **收益**：收回授权之后，就算 Agent 那边忘了删，它也读不到你的东西了。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：Manage links between your Google Account and other apps](https://support.google.com/accounts/answer/13533235)；[Model Context Protocol：Security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- **备注**：去掉还在用的授权，那个功能会停，重新连一次就好。

上一章：[别被假的声音和消息骗了](03-fakes.md) · 下一章：[别让 Agent 被带偏](05-agent-input.md)
