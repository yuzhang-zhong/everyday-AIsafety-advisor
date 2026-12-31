# 9. 先把出事那天准备好

[全部章节](../../README.zh-CN.md) · [评级规则](../rules.zh-CN.md) · [English](../en/09-incident.md)

趁没事的时候练一遍。按准备的先后排，不按性价比排。

**正在出事？** 直接看[应急指南](../../skills/everyday-aisafety-advisor/references/incident.zh-CN.md)。

<a id="stop-switch"></a>

### 1. 学会让 Agent 停下来

**按先后做** · 收益大 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：给 Agent 一件耗时又无害的事，做到一半让它停下。再找到能断开它所连账户的页面。把这两处写在一张纸上，这张纸就是你应急卡的开头。
- **怎样算完成**：你真的让它停过一次，这两处也写在了纸上。
- **成本**：约 10 分钟，180 天后再看一眼。
- **说人话**：Agent 做了你没让它做的事时，临时找开关会白白浪费几分钟。
- **收益**：真出事时，你知道按哪里，几秒就能停。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenClaw：Operator incident response](https://docs.openclaw.ai/gateway/security/operator-incident-response)；[OWASP：Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- **备注**：停掉 Agent 不会收回它已经发出去的东西，也不会让偷走的密钥失效，见[第 9 章第 10 条](#agent-drill)。

<a id="email-drill"></a>

### 2. 看看进不去邮箱时怎么找回来

**按先后做** · 收益大 · 账户

- **怎么做**：开一个无痕窗口，打开主邮箱的登录页，不要输密码。点「忘记密码」或「试试其他方式」，只看它给出哪些办法，哪个都别选，看完关掉窗口。如果都要靠手机，就生成一组备用验证码抄在纸上；邮箱不提供的，加一个备用邮箱；也加不了的，问运营商手机丢了怎么补回号码。
- **怎样算完成**：你手上有纸上的备用验证码，或别的不靠手机的第二步验证。邮箱两样都不提供的，有备用邮箱，或者已经写下怎么向运营商补回号码。
- **先做**：[试一次找回用的手机号和邮箱](01-accounts.md#recovery-info)；[把备用验证码打印出来](01-accounts.md#backup-codes)
- **成本**：约 10 分钟，做一次就行。
- **说人话**：很多人到了要用的那天，才发现恢复手机号是旧的。
- **收益**：你提前知道没了手机还进不进得去。谷歌的实验里，要验证时有 38% 的人手机不在身边。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)；[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)；[Google：Set up recovery options](https://support.google.com/accounts/answer/183723)
- **备注**：只看有哪些办法，别真的点重置。

<a id="incident-card"></a>

### 3. 写一张应急卡

**按先后做** · 收益大 · 钱 · 和 Agent 一起做

- **怎么做**：拿出写着怎么停掉 Agent、在哪里断开账户的那张纸，没有就在新的一张上写好这两样。再补上邮箱找回页面，以及银行、支付 App 和运营商的客服电话。号码自己手写。
- **怎样算完成**：这几样都写在纸上，纸放在手机不在身边也找得到的地方。
- **先做**：[学会让 Agent 停下来](#stop-switch)；[存下银行真正的电话](02-money.md#bank-number)；[看看进不去邮箱时怎么找回来](#email-drill)
- **成本**：约 15 分钟，180 天后再看一眼。
- **说人话**：出事那天，你能照着清单做，但很难现想一份清单。
- **收益**：慌的时候照着念就行，手机丢了也还有这张纸。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FTC：What to do if you were scammed](https://consumer.ftc.gov/articles/what-do-if-you-were-scammed)；[OpenClaw：Operator incident response](https://docs.openclaw.ai/gateway/security/operator-incident-response)
- **备注**：别把密码写上去。

<a id="report-route"></a>

### 4. 查清你所在国家去哪里报诈骗

**按先后做** · 收益中 · 钱 · Agent 可以替你查

- **怎么做**：让 Agent 查你所在地官方的反诈报案渠道，并在政府网站上核对，它自带的应急指南里也列了一些。把结果写到应急卡上，还没有卡就从这一行开始。
- **怎样算完成**：网址或电话已经写在应急卡上。
- **先做**：[写一张应急卡](#incident-card)
- **成本**：约 5 分钟，365 天后再看一眼。
- **说人话**：也有假的「反诈中心」在找受害人，所以要提前找好真的。
- **收益**：知道该报到哪里，就省下最要紧的那段时间。2025 年走联邦调查局快速冻结流程的钱，58% 被拦住了。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FBI IC3：2025 Internet Crime Report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)；[FBI IC3：Internet Crime Complaint Center](https://www.ic3.gov/)；[UK Report Fraud：Frequently asked questions](https://www.reportfraud.police.uk/faqs/)；[GSMA：Scam reporting bodies in Asia Pacific](https://www.gsma.com/solutions-and-impact/technologies/security/scams/wp-content/uploads/2026/11/APAC-reporting-bodies-1.pdf)
- **备注**：数字是美国的。在国内，被骗了直接打 110，96110 打来的要接。

<a id="lost-phone"></a>

### 5. 手机丢了，从另一台设备锁住它

**按先后做** · 收益大 · 隐私

- **怎么做**：在另一台设备上打开查找手机的页面。iPhone：登录 iCloud.com/find，点你的手机，看到标记丢失的选项就停。带 Google 服务的安卓手机：先在防盗保护里打开远程锁定，再打开 android.com/lock，输号码之前就停。其他手机：用厂商的查找页面。用的是别人的设备，记得退出登录。
- **怎样算完成**：你在另一台设备上看到了这个页面，手机里的这项功能也是打开的。
- **先做**：[防住看到你锁屏密码的小偷](08-devices.md#phone-theft)
- **成本**：约 5 分钟，做一次就行。
- **说人话**：随时能远程锁上的手机，对小偷就没多大用处。
- **收益**：手机不在手里，也能把它锁上、把里面的账户护住。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：Protect your personal data against theft](https://support.google.com/android/answer/15146908)；[Apple：Use Lost Mode in Find Devices on iCloud.com](https://support.apple.com/guide/icloud/use-lost-mode-mmfc0f0165/icloud)；[FTC：Three ways to protect the personal info on your phone](https://consumer.ftc.gov/consumer-alerts/2024/08/three-ways-protect-personal-info-your-phone)
- **备注**：在 iCloud.com 登录窗口底部选「查找设备」，不用验证码。别的服务可能把验证码发到丢的那台手机上，所以备用验证码要另放。

<a id="clean-device"></a>

### 6. 选好一台干净的备用设备

**按先后做** · 收益中 · 账户

- **怎么做**：选一台设备，万一主力设备中毒了就用它改密码：平板、伴侣的电脑或家人的手机。先问过主人，把等着装的更新装好，再写到应急卡上。
- **怎样算完成**：主人答应了，系统是最新的，应急卡上也写了。
- **先做**：[写一张应急卡](#incident-card)
- **成本**：约 10 分钟，做一次就行。要先跟设备的主人说好。
- **说人话**：在中毒的电脑上改密码，等于把新密码也交了出去。
- **收益**：主力设备中毒时，新密码不会又被它看见。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)
- **备注**：借别人的设备，用完记得退出账户。

<a id="warn-list"></a>

### 7. 列出要提醒的人

**按先后做** · 收益中 · 钱

- **怎么做**：挑三个人写到应急卡上：要是有人盗了你的号，最可能先去骗他们。每人再写一种别的联系方式。
- **怎样算完成**：应急卡上有三个名字，每人都有第二种联系方式。
- **先做**：[写一张应急卡](#incident-card)
- **成本**：约 5 分钟，做一次就行。
- **说人话**：账户被盗后，下一个受害的就是信任它的人。
- **收益**：你的号被盗后，骗子最先找的人能早一步知道。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)
- **备注**：别写微信之类可能一起被盗的联系方式，写电话。

<a id="keep-evidence"></a>

### 8. 练习留证据

**按先后做** · 收益中 · 钱 · 和 Agent 一起做

- **怎么做**：在应急卡上加一行，写明出事时要存什么：日期、金额、账户名、消息截图、交易编号，不存密码和验证码。再随便拿一条消息练手，截一张能看到发送人和日期的图。
- **怎样算完成**：清单写在应急卡上，截图里看得出是谁、什么时候发的。
- **先做**：[写一张应急卡](#incident-card)
- **成本**：约 5 分钟，做一次就行。
- **说人话**：银行和警察最先要的就是这些，而骗子会删掉自己那边的记录。
- **收益**：报案和申诉时，一次就能把材料交齐。
- **证据等级**：C，通行做法
- **来源**：通行的好习惯，没有单独的来源。
- **备注**：没有专门的来源。截图别裁掉时间和账号。

<a id="money-drill"></a>

### 9. 演练刚被骗之后的几分钟

**按先后做** · 收益大 · 钱 · 和 Agent 一起做

- **怎么做**：跟 Agent 说：「这是演练，什么都别真的操作。我刚把钱转给了骗子，该怎么办？」照它说的走一遍，但不打电话，也不提交任何东西。点开银行或支付 App 里一笔旧付款，找到投诉入口就停，把怎么点进去写到应急卡上。
- **怎样算完成**：应急卡上既有银行电话，也写着投诉入口怎么点进去。
- **先做**：[写一张应急卡](#incident-card)；[查清你所在国家去哪里报诈骗](#report-route)
- **成本**：约 10 分钟，做一次就行。
- **说人话**：马上行动，追回来的机会最大，而羞愧会让人拖延。
- **收益**：刚被骗的头几分钟，你已经走过一遍。联邦贸易委员会对几乎每种付款方式的说法都是同一句：马上联系。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FBI IC3：2025 Internet Crime Report](https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf)；[FTC：What to do if you were scammed](https://consumer.ftc.gov/articles/what-do-if-you-were-scammed)
- **备注**：不保证追得回来，加密货币和礼品卡尤其难。

<a id="agent-drill"></a>

### 10. 演练一次 Agent 被劫持

**按先后做** · 收益中 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：当作 Agent 发出了你没让它发的消息。把每个地方都打开一遍，但什么都不改：停掉它、断开账户、更换密钥或授权码、看日志。把每处怎么进去写到应急卡上；由服务商托管、你打不开的，就写服务商客服怎么联系。
- **怎样算完成**：四件事在应急卡上各有一行：怎么进去，或者该找谁。
- **先做**：[学会让 Agent 停下来](#stop-switch)；[写一张应急卡](#incident-card)
- **成本**：约 10 分钟，180 天后再看一眼。
- **说人话**：停掉 Agent 以后，被偷走的密钥还能继续用，直到你换掉它。
- **收益**：停掉、断开、换密钥、看日志，四样东西在哪你都知道。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[OpenClaw：Operator incident response](https://docs.openclaw.ai/gateway/security/operator-incident-response)；[OWASP：Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/)
- **备注**：顺序别反：先停，再断开，再换密钥。

<a id="next-hundred"></a>

### 11. 选好以后怎么继续

**按先后做** · 收益小 · Agent 听你的 · 和 Agent 一起做

- **怎么做**：问 Agent 你的完成情况。从推迟的，或者跳过但现在用得上的里面挑一条，定好这周哪天做，记进日历。都没有，就挑一条最想再练一遍的。再告诉它：以后到期就提醒，还是一周最多一次。
- **怎样算完成**：那一条已经记进日历，Agent 也会按你选的方式提醒你。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：设置会变，新工具会来，老习惯也会回来。隔一段时间查一查，才不会白做。
- **收益**：做过的不会白做，到时候有人提醒你再看一眼。
- **证据等级**：C，通行做法
- **来源**：通行的好习惯，没有单独的来源。
- **备注**：不用全做完，先做前面几章评为「极高」的。

上一章：[手机丢了电脑坏了也不慌](08-devices.md) · 下一章：[反面清单](10-myths.md)
