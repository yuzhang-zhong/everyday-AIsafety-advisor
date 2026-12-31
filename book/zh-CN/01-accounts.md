# 1. 别让人进你的账户

[全部章节](../../README.zh-CN.md) · [评级规则](../rules.zh-CN.md) · [English](../en/01-accounts.md)

改密码、开两步验证、清理登录设备。主邮箱最要紧：谁进了它，谁就能重置其他账户。

<a id="email-sign-in"></a>

### 1. 先锁好主邮箱

**极高** · 收益大 · 账户

- **怎么做**：打开主邮箱的安全设置；用 QQ 之类的账户登录邮箱的，就打开那个账户的。先看找回用的手机号或邮箱还是不是你的，不是就换掉。再开启两步验证，有的叫登录保护或设备锁。有通行密钥的话也加上。
- **怎样算完成**：安全页面上，两步验证或类似的新设备验证显示已开启，找回用的手机号或邮箱也是现在在用的。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：谁进了你的邮箱，谁就能重置你大部分其他账户的密码。
- **收益**：微软拿被盯上的企业账户算过：开了多重验证，被盗风险低 99.22%；密码已经泄露的，也低 98.56%。
- **证据等级**：A，有实测数字
- **来源**：[Microsoft Research：How effective is multifactor authentication at deterring cyberattacks? (2023)](https://arxiv.org/abs/2305.00945)；[Google：How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)；[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)；[CISA：Multifactor authentication](https://www.cisa.gov/MFA)
- **备注**：以后只有在新设备上登录才多一步。微软的数字来自企业账户；谷歌 2019 年统计自家账户，结论一致，短信验证码挡住了 76% 的定向攻击。验证码也能被假网页骗走，有通行密钥就优先用它。

<a id="backup-codes"></a>

### 2. 把备用验证码打印出来

**极高** · 收益大 · 账户

- **怎么做**：看看重要证件里有没有写着主邮箱备用验证码的那张纸。没有就生成一组，打印或抄下来，要先开着两步验证才行。新的一组会让旧的失效。不要拍照，不要交给 Agent，下载过的文件也删掉。
- **怎样算完成**：写着现用这组码的纸，放在你存证件的地方，没有电子副本。
- **可以跳过**：你的邮箱不提供备用验证码。
- **先做**：[先锁好主邮箱](#email-sign-in)
- **成本**：约 5 分钟，做一次就行。
- **说人话**：手机丢了的时候，靠这些码才能重新登录。
- **收益**：手机丢了、坏了、掉水里，这张纸就是你自己回到邮箱的路，不用等客服。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：Sign in with backup codes](https://support.google.com/accounts/answer/1187538)
- **备注**：谁拿到这张纸和你的密码，谁也能进。别放钱包里，也别拍照。

<a id="recovery-info"></a>

### 3. 试一次找回用的手机号和邮箱

**极高** · 收益大 · 账户

- **怎么做**：找到主邮箱用来找回账户的手机号和邮箱，有的叫密保手机、备用邮箱。拨一下这个号码，打开这个邮箱；只有其中一样的，试那一样就行。哪个用不了，就先加上现在在用的，填好收到的验证码，再删掉旧的。
- **怎样算完成**：页面上的每个找回手机号和邮箱今天都能用，至少有一个，也没有留着旧的。
- **成本**：约 5 分钟，365 天后再看一眼。
- **说人话**：旧号码换了主人，新主人就可能拿到你的账户。
- **收益**：谷歌的实测：账户加了找回手机号，挡住了 100% 的自动程序、99% 的群发钓鱼和 66% 的定向攻击。
- **证据等级**：A，有实测数字
- **来源**：[Google：How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)；[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)；[Google：Set up recovery options](https://support.google.com/accounts/answer/183723)
- **备注**：这是谷歌账户 2019 年的数据，别家邮箱没有公布过。号码停用或换人之后，这层保护就反过来帮了别人。

<a id="mail-forwarding"></a>

### 4. 查有没有你没设过的邮件规则

**极高** · 收益大 · 账户

- **怎么做**：打开邮箱设置里的自动转发和收信规则（Gmail 叫过滤器）。会转走或隐藏邮件、又不是你设的，就删掉，再改密码、退出其他设备。电脑上的 Gmail：设置 → 查看所有设置，再看「转发」和「过滤器」两个标签页。
- **怎样算完成**：这些页面上的每条转发和规则都是你设的。如果发现过别人设的，密码也已经换了。
- **成本**：约 5 分钟，180 天后再看一眼。
- **说人话**：一条隐藏规则能在你改完密码后继续把邮件抄送给别人。
- **收益**：找出并删掉别人留下的规则，才算真的把邮箱拿回来。美国联邦贸易委员会的找回步骤里就有这一项。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)；[Google：Automatically forward Gmail messages to another account](https://support.google.com/mail/answer/10957)；[Google：Create rules to filter your emails](https://support.google.com/mail/answer/6579)
- **备注**：大多数人打开看到的是空的，两分钟就结束。手机版邮箱常常没有这一页，用电脑看。

<a id="bank-sign-in"></a>

### 5. 用银行提供的最强登录方式

**极高** · 收益大 · 钱

- **怎么做**：在银行 App 的安全设置里，开启它提供的最强登录方式：有通行密钥就选它，其次是在 App 里确认，或者用指纹、面容。银行只提供短信验证码的，就把它打开。
- **怎样算完成**：App 的安全页面显示这一项已开启。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：短信验证码可能被截获，也可能被人骗走。通行密钥在假页面上用不了。
- **收益**：谷歌的数据里，手机上点确认挡住了 90% 的定向攻击，短信验证码是 76%。只用安全密钥的人，没有一个被钓走。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)；[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)；[CISA：Multifactor authentication](https://www.cisa.gov/MFA)
- **备注**：这是谷歌账户的数字，不是银行的。银行用哪种方式由它定，你能做的是选它给的最好的那种。

<a id="password-manager"></a>

### 6. 用密码管理器保管密码

**高** · 收益大 · 账户

- **怎么做**：选一个手机和电脑浏览器都能用的密码管理器。手机自带的就行，锁屏密码要有六位以上。用单独的 App，就设一个长密码，打开两步验证，把长密码和恢复码抄在纸上放家里。然后把最重要的五个账户的密码存进去。
- **怎样算完成**：里面存了五个账户的密码，你在手机上也打开过它。
- **成本**：约 20 分钟，做一次就行。头几周登录各个网站时，要顺手把密码存进去。
- **说人话**：你只需要记住一个好密码，而且管理器不会在假网站上自动填。
- **收益**：美国国家标准与技术研究院要求网站允许使用密码管理器。它按网址填密码，换成假网站就不填，你也不用再记几十个密码。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)；[CISA：Secure Yourself & Your Family](https://www.cisa.gov/secure-yourself-your-family)
- **备注**：所有密码放在一处，所以主密码和恢复码一定要写在纸上。忘了主密码，多数管理器也帮不了你。

<a id="reused-passwords"></a>

### 7. 换掉重复使用的密码

**高** · 收益大 · 账户

- **怎么做**：找出你在好几个地方都用过的那个密码。先在最重要的三个账户上换掉，新密码让管理器生成。Agent 连着其中哪个账户的话，改完重新连一次，让它试着读一封邮件。
- **怎样算完成**：这三个账户各有一个别处没用过的密码。
- **先做**：[用密码管理器保管密码](#password-manager)
- **成本**：约 15 分钟，做一次就行。
- **说人话**：一个网站泄露后，盗号的人会拿同一个密码到处去试。
- **收益**：谷歌清点过 33 亿条外泄的账户密码，带 Gmail 地址的那些里，有 7% 的密码在 Gmail 上照样能用，就因为重复使用。
- **证据等级**：A，有实测数字
- **来源**：[Google：Understanding the root cause of account takeover (2017)](https://security.googleblog.com/2017/11/new-research-understanding-root-cause.html)；[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)；[FTC：How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)
- **备注**：数据是 2016 到 2017 年的。先换邮箱、银行和支付这三个，其他的以后登录时顺手换。

<a id="signed-in-devices"></a>

### 8. 退出你不认识的设备

**高** · 收益中 · 账户

- **怎么做**：打开主邮箱或云账户的设备列表。先问 Agent 哪一条是它，由服务商托管的可能显示在陌生城市。其他不认识的、已经不在你手里的都退出。真有陌生设备，就再改密码，并把 Agent 重新连上。
- **怎样算完成**：列表里的每台设备都是你自己的，或者是 Agent 在用的。
- **成本**：约 5 分钟，90 天后再看一眼。
- **说人话**：还保持登录的设备不需要密码。
- **收益**：陌生设备一退出，它手里那份登录就作废了，对方得重新过密码和验证。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google：See devices with account access](https://support.google.com/accounts/answer/3067630)
- **备注**：地点常常不准，Agent 和 VPN 会显示在别的城市。先对一遍再退，别把自己的退掉。

<a id="recovery-contact"></a>

### 9. 选一个能帮你找回账户的人

**高** · 收益中 · 账户

- **怎么做**：Apple 账户：设置 → 你的姓名 → 登录与安全性 → 恢复联系人。Google 账号：安全与登录 → 恢复联系人。加一个你信任的人。
- **怎样算完成**：页面上能看到这个人，对方也答应了。
- **可以跳过**：你的主要账户都没有这个功能。
- **成本**：约 5 分钟，做一次就行。要开口请一个人帮忙。
- **说人话**：恢复联系人只能给你一个代码，打不开你的账户。
- **收益**：多一个人能帮你拿到恢复码。苹果和谷歌都说，这个人看不到你的账户内容。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Apple：Set up a recovery contact for your Apple Account](https://support.apple.com/102641)；[Google：Set up recovery options](https://support.google.com/accounts/answer/183723)
- **备注**：选换手机号会告诉你的人。关系变了，记得换掉。

<a id="phone-number-lock"></a>

### 10. 锁住你的手机号

**高** · 收益中 · 账户

- **怎么做**：在运营商 App 里或打客服电话，把服务密码设成别人猜不到的，再问能不能限制别人补办你的卡、把你的号码转走，能就开启。
- **怎样算完成**：运营商确认新密码或限制已生效，或者告诉你它没有这项限制。
- **成本**：约 10 分钟，做一次就行。
- **说人话**：别人把你的号码转到自己手机上，就能收到你的验证码。
- **收益**：研究者试过美国五家预付费运营商，五家补办号码时的核对方式都能轻易骗过。锁住号码，等于在柜台那边多加一道。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[USENIX SOUPS 2020：An empirical study of wireless carrier authentication for SIM swaps](https://www.usenix.org/conference/soups2020/presentation/lee)；[FTC：SIM swap scams: how to protect yourself](https://consumer.ftc.gov/consumer-alerts/2019/10/sim-swap-scams-how-protect-yourself)；[FCC：Rules to protect consumers' cell phone accounts](https://www.fcc.gov/node/262577)
- **备注**：研究是 2020 年在美国做的，各地规矩不同。国内补卡一般要本人带身份证，风险小一些，但服务密码还是该改掉默认的。

<a id="linked-chats"></a>

### 11. 看看聊天软件连着哪些设备

**高** · 收益中 · 隐私

- **怎么做**：在你最常用的聊天软件里打开已登录设备列表。微信：我 → 设置 → 账号安全 → 登录设备管理；WhatsApp、Signal：已关联的设备；Telegram：设备。Agent 也在用这个软件的话，先问它哪一条是它。其他不认识的都移除。
- **怎样算完成**：列表里只有你自己的设备，以及你让它接入的 Agent。
- **成本**：约 3 分钟，90 天后再看一眼。
- **说人话**：扫错一个二维码，别人就能从此看到你的每条消息。
- **收益**：谷歌的安全团队见过这种手法：把恶意二维码做成群邀请，扫了之后，新消息会同时发到对方那里。看一眼列表就能发现。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Google Threat Intelligence：Signals of trouble: linked device phishing](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)
- **备注**：那份报告讲的是 Signal 和针对特定人群的攻击，其他聊天软件的「关联设备」道理相同。

下一章：[别让钱被转走](02-money.md)
