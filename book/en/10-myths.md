# 10. Advice you can drop

[All chapters](../../README.md) · [How entries are rated](../rules.md) · [简体中文](../zh-CN/10-myths.md)

Safety advice that everyone repeats and the evidence doesn't support. Spend the time on the other chapters.

<a id="myth-sms-codes"></a>

### 1. "Text codes aren't safe, so skip them": switch them on if that's all there is

**Exceptional** · Large benefit · Accounts

- **Cost**: You wait for one text when you sign in.
- **In plain words**: Texts are the weakest second step, and still far better than none.
- **Benefit**: In Google's data, a text code stopped 100% of bots, 96% of bulk phishing and 76% of targeted attacks.
- **Evidence**: A, measured
- **Sources**: [Google: How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html)
- **Notes**: Move to a passkey or an in-app prompt when you can. Never give a code to anyone who asks.

<a id="myth-deepfake-eye"></a>

### 2. "Look at the hands and you'll spot the fake": ask the person instead

**Exceptional** · Large benefit · Not being misled

- **Cost**: You save yourself the tutorials.
- **In plain words**: There are plenty of articles about counting fingers. AI gets better every month, and your eyes don't.
- **Benefit**: Pooling 56 papers and 86,155 people, the hit rate was 55.54%, not clearly better than guessing. Audio did a little better at 62.08%.
- **Evidence**: A, measured
- **Sources**: [Computers in Human Behavior Reports: Human performance in detecting deepfakes: a meta-analysis of 56 papers (2024)](https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47); [Scientific Reports, preprint: People are poorly equipped to detect AI-powered voice clones (2025)](https://arxiv.org/abs/2410.03791v2)
- **Notes**: If you see a flaw, treat it as fake. If you see none, that proves nothing.

<a id="myth-padlock"></a>

### 3. "A padlock means it's real": read the address and not the lock

**Exceptional** · Large benefit · Not being misled

- **Cost**: One more look at the address.
- **In plain words**: The lock says that nobody is listening on the way. It doesn't say who is at the other end. Scam sites have one too.
- **Benefit**: The Chrome team says that nearly all phishing sites use an encrypted connection and show the lock. In its study only 11% of people knew what the icon meant, and Chrome has since dropped it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Chromium: An update on the lock icon (2023)](https://blog.chromium.org/2023/05/an-update-on-lock-icon.html); [FTC: Are public Wi-Fi networks safe? What you need to know](https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know)
- **Notes**: Still don't type a password on a site without encryption.

<a id="myth-typos"></a>

### 4. "Scams have typos": check it however well it's written

**Exceptional** · Large benefit · Not being misled

- **Cost**: You can no longer judge at a glance.
- **In plain words**: Scams written by AI have no typos, and they know your name and your company.
- **Benefit**: In an experiment with 101 people, 54% clicked a phishing mail written entirely by AI. That equals the experts', against 12% for an ordinary one.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Heiding et al.: Evaluating large language models' capability to launch fully automated spear phishing campaigns (2024)](https://arxiv.org/abs/2412.00586)
- **Notes**: It was a small group, so take it as a rough size. One with typos can still be a scam.

<a id="myth-password-expiry"></a>

### 5. "Change your password every three months": wait until you suspect a leak

**High** · Medium benefit · Time

- **Cost**: One recurring chore less.
- **In plain words**: People who are made to change it add a 1 to the old one. Whoever knows the old one guesses the new one.
- **Benefit**: Researchers tried it with old passwords from 7,752 university accounts: 17% of the new ones fell in fewer than five guesses. NIST now says that sites must not demand regular changes.
- **Evidence**: A, measured
- **Sources**: [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators); [FTC: Time to rethink mandatory password changes (2016)](https://www.ftc.gov/policy/advocacy-research/tech-at-ftc/2016/03/time-rethink-mandatory-password-changes)
- **Notes**: If there's a sign of a leak, change it at once. If your employer demands regular changes, follow that.

<a id="myth-phishing-training"></a>

### 6. "I've done the training, I won't fall for it": change the settings too

**High** · Medium benefit · Not being misled

- **Cost**: No time, only a change of mind.
- **In plain words**: Everyone is tired or rushed at some point. A second step at sign-in and a transfer limit never are.
- **Benefit**: At a hospital with 19,500 staff, 10 test campaigns over eight months: training made people only about 2% less likely to click. By month eight, more than half had clicked at least once.
- **Evidence**: A, measured
- **Sources**: [UC San Diego: Understanding the efficacy of phishing training in practice (2025)](https://today.ucsd.edu/story/cybersecurity-training-programs-dont-prevent-employees-from-falling-for-phishing-scams)
- **Notes**: This was the usual workplace kind. The study doesn't tell whether practising in person helps.

<a id="myth-password-symbols"></a>

### 7. "It needs capitals, digits and symbols": make it longer instead

**High** · Medium benefit · Time

- **Cost**: No more memorising "P@ssw0rd!".
- **In plain words**: P@ssw0rd looks complicated, and guessing programs try it in the first round. Four unrelated words are longer and easier to remember.
- **Benefit**: NIST says that sites must not force a mix of characters, and that a password used on its own needs at least 15 of them.
- **Evidence**: B, recommended or partly measured
- **Sources**: [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators)
- **Notes**: Many sites haven't caught up, so give them what they ask for. Easiest of all is to let a password manager make one.

<a id="myth-incognito"></a>

### 8. "Incognito hides me": it only leaves no trace on this computer

**Moderate** · Small benefit · Privacy

- **Cost**: None.
- **In plain words**: The site, your employer's network and your provider still see you. It hides things from the next person at this computer.
- **Benefit**: In a study of 460 people, more than half thought Google wouldn't log their searches even while they were signed in, and 27% thought it protects against viruses. Neither is true.
- **Evidence**: B, recommended or partly measured
- **Sources**: [University of Chicago: Private browsing is not as secure as most think (2018)](https://news.uchicago.edu/story/private-internet-browsing-not-secure-most-think-researchers-find)
- **Notes**: It's still worth using when you sign in on someone else's computer.

<a id="myth-public-wifi"></a>

### 9. "Public Wi-Fi will rob you": most of the time it's fine

**Moderate** · Small benefit · Time

- **Cost**: You don't need a VPN for a cup of coffee.
- **In plain words**: It used to be risky. Today nearly all sites and apps encrypt, so the person next to you can't read along.
- **Benefit**: The FTC now says that because encryption is so widespread, connecting to public Wi-Fi is usually safe.
- **Evidence**: B, recommended or partly measured
- **Sources**: [FTC: Are public Wi-Fi networks safe? What you need to know](https://consumer.ftc.gov/articles/are-public-wi-fi-networks-safe-what-you-need-know)
- **Notes**: Close any page that wants you to install something or type a password. If the browser warns about a certificate, don't continue.

<a id="myth-juice-jacking"></a>

### 10. "Public chargers steal your data": nobody can show a real case

**Moderate** · Small benefit · Time

- **Cost**: You can leave the special cable at home.
- **In plain words**: The story has gone round for over ten years, one old report quoting another.
- **Benefit**: Reporters asked the FBI and the FCC, and neither named a case. The Electronic Frontier Foundation traced the sources and found the same.
- **Evidence**: B, recommended or partly measured
- **Sources**: [EFF: Be skeptical of FBI warnings about phone chargers (2023)](https://www.eff.org/deeplinks/2023/04/be-skeptical-fbi-warnings-about-phone-chargers-0); [Krebs on Security: Why is juice jacking suddenly back in the news? (2023)](https://krebsonsecurity.com/2023/04/why-is-juice-jacking-suddenly-back-in-the-news/)
- **Notes**: It's technically possible, just not seen. If the phone asks whether to trust this computer, say no.

Previous: [Get ready for the bad day](09-incident.md)
