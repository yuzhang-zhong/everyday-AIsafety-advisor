# 10. 反面清单

[全部章节](../../README.zh-CN.md) · [评级规则](../rules.zh-CN.md) · [English](../en/10-myths.md)

到处都在传、但证据站不住的安全建议。把这些时间省下来，用在前面几章。

<a id="myth-sms-codes"></a>

### 1. 「短信验证码不安全，干脆不开」：有就先开着

**极高** · 收益大 · 账户

- **成本**：登录时多等一条短信。
- **说人话**：短信确实是几种办法里最弱的，但比什么都没有强太多。
- **收益**：谷歌的实测里，短信验证码挡住了 100% 的自动程序、96% 的群发钓鱼和 76% 的定向攻击。
- **证据等级**：A，有实测数字
- **来源**：[Google：How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)
- **备注**：有通行密钥或 App 内确认就换过去。验证码谁要都别给。

<a id="myth-deepfake-eye"></a>

### 2. 「盯着脸和手就能看出 AI 造假」：别练眼力，去问本人

**极高** · 收益大 · 不被带偏

- **成本**：省下看教程的时间。
- **说人话**：教你数手指的文章很多，但 AI 每个月都在进步，你的眼睛没有。
- **收益**：56 篇论文、86,155 人合起来算，分辨的正确率是 55.54%，和瞎猜没有明显差别。声音稍好，也只有 62.08%。
- **证据等级**：A，有实测数字
- **来源**：[Computers in Human Behavior Reports：Human performance in detecting deepfakes: a meta-analysis of 56 papers (2024)](https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47)；[Scientific Reports, preprint：People are poorly equipped to detect AI-powered voice clones (2025)](https://arxiv.org/abs/2410.03791v2)
- **备注**：看出破绽可以当假的，没看出来不能当真的。

<a id="myth-padlock"></a>

### 3. 「有小锁就是真网站」：看网址，别看锁

**极高** · 收益大 · 不被带偏

- **成本**：多看一眼网址。
- **说人话**：小锁只说明路上没人偷看，不说明对面是谁。骗子的网站也有锁。
- **收益**：Chrome 团队说，几乎所有钓鱼网站都用加密连接，都有锁；他们的研究里只有 11% 的人真懂它的意思。后来 Chrome 把这个图标撤了。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Chromium：An update on the lock icon (2023)](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html)；[FTC：Are public Wi-Fi networks safe? What you need to know](https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know)
- **备注**：没有加密的网站还是不要填密码。

<a id="myth-typos"></a>

### 4. 「有错别字才是假的」：写得再好也要核对

**极高** · 收益大 · 不被带偏

- **成本**：不能再靠一眼判断。
- **说人话**：AI 写的骗局没有错别字，还知道你的名字和公司。
- **收益**：一项 101 人的实验里，AI 全自动写的钓鱼邮件有 54% 的人点了，和专家写的一样，普通群发的是 12%。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[Heiding et al.：Evaluating large language models' capability to launch fully automated spear phishing campaigns (2024)](https://arxiv.org/abs/2412.00586)
- **备注**：人数少，看个大概。有错别字的照样可能是骗子。

<a id="myth-password-expiry"></a>

### 5. 「密码要三个月一换」：不用，怀疑泄露了再换

**高** · 收益中 · 时间

- **成本**：省掉一件一直在做的事。
- **说人话**：被逼着换，大家就在旧密码后面加个 1。知道旧的，新的也猜得到。
- **收益**：研究者拿一所大学 7,752 个账户的旧密码试过：17% 的新密码五次之内就猜中。美国国家标准与技术研究院现在明文规定，网站不得要求定期更换。
- **证据等级**：A，有实测数字
- **来源**：[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)；[FTC：Time to rethink mandatory password changes (2016)](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2016/03/time-rethink-mandatory-password-changes)
- **备注**：有迹象说明泄露了，就马上换。单位要求定期换的，照单位的来。

<a id="myth-phishing-training"></a>

### 6. 「上过防骗培训就不会中招」：把设置改好，别只靠自觉

**高** · 收益中 · 不被带偏

- **成本**：不花时间，换个想法。
- **说人话**：人总有累的时候、急的时候。两步验证和转账限额不会累。
- **收益**：一家医院 19,500 名员工、10 次模拟钓鱼、八个月：培训过的人只少点了约 2%。到第八个月，一半以上的人至少点过一次。
- **证据等级**：A，有实测数字
- **来源**：[UC San Diego：Understanding the efficacy of phishing training in practice (2025)](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams)
- **备注**：测的是公司里常见的那种培训。面对面练一次有没有用，这项研究没说。

<a id="myth-password-symbols"></a>

### 7. 「密码要有大写、数字和符号」：长一点更管用

**高** · 收益中 · 时间

- **成本**：不用再背「P@ssw0rd!」。
- **说人话**：P@ssw0rd 看着复杂，猜密码的程序第一批就会试它。四个不相干的词又长又好记。
- **收益**：美国国家标准与技术研究院规定，网站不得强制混用字符种类；只靠密码登录的，至少要 15 位。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[NIST：Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)
- **备注**：很多网站还没改，照它的要求填就行。最省事的是让密码管理器生成。

<a id="myth-incognito"></a>

### 8. 「开了无痕模式就没人知道」：它只是不在这台电脑上留记录

**一般** · 收益小 · 隐私

- **成本**：不花时间。
- **说人话**：网站、公司网络和宽带公司照样看得到。它挡的是下一个用这台电脑的人。
- **收益**：460 人的研究里，一半以上以为登录着谷歌也不会记下搜索，27% 以为它能防病毒，都不对。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[University of Chicago：Private browsing is not as secure as most think (2018)](https://news.uchicago.edu/story/private-internet-browsing-not-secure-most-think-researchers-find)
- **备注**：用别人的电脑登录账户时，无痕窗口还是值得开。

<a id="myth-public-wifi"></a>

### 9. 「公共 Wi-Fi 一连就被偷」：多数时候没事

**一般** · 收益小 · 时间

- **成本**：不用为了喝杯咖啡买 VPN。
- **说人话**：以前确实危险，现在绝大多数网站和 App 都加密了，旁边的人看不到内容。
- **收益**：美国联邦贸易委员会现在的说法是：因为加密已经普及，连公共 Wi-Fi 通常是安全的。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[FTC：Are public Wi-Fi networks safe? What you need to know](https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know)
- **备注**：弹出页面让你装东西或填密码的，关掉。浏览器警告证书有问题时，别点继续。

<a id="myth-juice-jacking"></a>

### 10. 「公共充电口会偷数据」：找不到一起真实案例

**一般** · 收益小 · 时间

- **成本**：不用随身带专门的防护线。
- **说人话**：这个说法传了十几年，每次都是旧新闻转新闻。
- **收益**：记者追问过联邦调查局和联邦通信委员会，两家都拿不出具体案例。电子前哨基金会查了出处，结论一样。
- **证据等级**：B，有权威建议或部分数据
- **来源**：[EFF：Be skeptical of FBI warnings about phone chargers (2023)](https://www.eff.org/deeplinks/2023/04/be-skeptical-fbi-warnings-about-phone-chargers-0)；[Krebs on Security：Why is juice jacking suddenly back in the news? (2023)](https://krebsonsecurity.com/2023/04/why-is-juice-jacking-suddenly-back-in-the-news/)
- **备注**：技术上做得到，只是没人见过。手机问要不要「信任此电脑」时选否。

上一章：[先把出事那天准备好](09-incident.md)
