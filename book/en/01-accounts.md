# 1. Keep people out of your accounts

[All chapters](../../README.md) · [How entries are rated](../rules.md) · [简体中文](../zh-CN/01-accounts.md)

Passwords, a second step at sign-in, strange devices. Your main mailbox matters most: whoever is in it can reset the rest.

<a id="email-sign-in"></a>

### 1. Lock down your main email

**Exceptional** · Large benefit · Accounts

- **What to do**: Open the security settings of your main email, or of the account you sign in to it with. Check that the recovery phone or email is still yours; if not, replace it. Turn on two-step verification, which some call login protection. Then add a passkey if it offers one.
- **Done when**: The security page shows two-step verification, or a similar check for new devices, switched on, and a recovery phone or email you still use.
- **Cost**: About 10 minutes, once.
- **In plain words**: Whoever gets into your email can reset the password on most of your other accounts.
- **Benefit**: Microsoft measured it on business accounts that had been targeted: with multifactor sign-in, the risk of a break-in was 99.22% lower, and 98.56% lower where the password had already leaked.
- **Evidence**: A, measured
- **Sources**: [Microsoft Research: How effective is multifactor authentication at deterring cyberattacks? (2023)](https://arxiv.org/abs/2305.00945); [Google: How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html); [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators); [CISA: Multifactor authentication](https://www.cisa.gov/MFA)
- **Notes**: Afterwards only a new device takes an extra step. Microsoft's figures come from business accounts. Google's 2019 study of its own accounts points the same way: a text code stopped 76% of targeted attacks. A fake page can still talk you out of a code, so take a passkey where you can.

<a id="backup-codes"></a>

### 2. Print your backup codes

**Exceptional** · Large benefit · Accounts

- **What to do**: Look among your important documents for the paper with your main email's backup codes. No paper? Create a set and write it down; two-step verification has to be on. A new set cancels the old one. Don't photograph them or give them to your agent, and delete any downloaded file.
- **Done when**: The paper with the current codes is where you keep documents, and no digital copy exists.
- **Skip if**: Your email doesn't offer backup codes.
- **Do first**: [Lock down your main email](#email-sign-in)
- **Cost**: About 5 minutes, once.
- **In plain words**: If you lose your phone, these codes are how you get back in.
- **Benefit**: If the phone is lost, broken or drowned, this sheet gets you back into your mail without waiting for support.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Google: Sign in with backup codes](https://support.google.com/accounts/answer/1187538)
- **Notes**: Anyone with the sheet and your password gets in too. Keep it out of your wallet and don't photograph it.

<a id="recovery-info"></a>

### 3. Test your recovery phone and email

**Exceptional** · Large benefit · Accounts

- **What to do**: Look up the recovery phone and email of your main email account. Ring the number and open the mailbox. If your account has only one of them, test that one. If one fails, add one you use now, enter the code it receives, and only then remove the old one.
- **Done when**: Every recovery phone and email on the page works today, there is at least one, and no old one is left.
- **Cost**: About 5 minutes, and another look after 365 days.
- **In plain words**: An old number that now belongs to someone else can hand them your account.
- **Benefit**: In Google's own data, adding a recovery phone number blocked 100% of automated bots, 99% of bulk phishing and 66% of targeted attacks.
- **Evidence**: A, measured
- **Sources**: [Google: How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html); [FTC: How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account); [Google: Set up recovery options](https://support.google.com/accounts/answer/183723)
- **Notes**: That is Google Accounts in 2019; other mail services haven't published theirs. Once the number belongs to someone else, it works for them instead.

<a id="mail-forwarding"></a>

### 4. Look for mail rules you didn't make

**Exceptional** · Large benefit · Accounts

- **What to do**: In your email settings, open forwarding and filters. Delete any rule that sends or hides mail and isn't yours, then change the password and sign out other devices. Gmail on a computer: Settings, See all settings, then the Forwarding and Filters tabs.
- **Done when**: Every forwarding address and rule on those pages is yours. If one wasn't, the password is new.
- **Cost**: About 5 minutes, and another look after 180 days.
- **In plain words**: A hidden rule can copy your mail to someone else even after you change the password.
- **Benefit**: A mailbox isn't yours again until rules someone else left behind are gone. The FTC lists this among the steps for recovering a hacked account.
- **Evidence**: B, recommended or partly measured
- **Sources**: [FTC: How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account); [Google: Automatically forward Gmail messages to another account](https://support.google.com/mail/answer/10957); [Google: Create rules to filter your emails](https://support.google.com/mail/answer/6579)
- **Notes**: Most people find an empty page and are done in two minutes. Phone apps often lack it, so use a computer.

<a id="bank-sign-in"></a>

### 5. Use your bank's strongest sign-in

**Exceptional** · Large benefit · Money

- **What to do**: In your bank's app, turn on the strongest sign-in it offers: passkey first, then approval in the app, then a code by text.
- **Done when**: The app's security page shows that option switched on.
- **Cost**: About 10 minutes, once.
- **In plain words**: Codes sent by text can be intercepted or talked out of you. A passkey won't work on a fake page.
- **Benefit**: In Google's data, a prompt on your phone stopped 90% of targeted attacks and a text code 76%. Nobody who used only security keys was phished.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Google: How effective is basic account hygiene at preventing hijacking (2019)](https://security.googleblog.com/2019/05/new-research-how-effective-is-basic.html); [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators); [CISA: Multifactor authentication](https://www.cisa.gov/MFA)
- **Notes**: Those are Google's figures, not a bank's. The bank decides what it offers; you can only pick the best of it.

<a id="password-manager"></a>

### 6. Put your passwords in a manager

**High** · Large benefit · Accounts

- **What to do**: Choose one password manager for your phone and computer browser. The phone's own is fine with a screen passcode of six digits or more. For a separate app, set a long passphrase and two-step verification, and keep passphrase and recovery code on paper. Save your five most important logins.
- **Done when**: Five logins are saved in it, and it opened on your phone.
- **Cost**: About 20 minutes, once. For the first weeks you save each password as you sign in.
- **In plain words**: You only have to remember one good password, and a manager won't fill it in on a fake site.
- **Benefit**: NIST requires sites to let you use a password manager. It fills by web address, so it stays silent on a fake site, and you stop having to remember dozens of passwords.
- **Evidence**: B, recommended or partly measured
- **Sources**: [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators); [CISA: Secure Yourself & Your Family](https://www.cisa.gov/secure-yourself-your-family)
- **Notes**: Everything is now in one place, so write the main password and recovery code on paper. If you forget it, most managers can't help you.

<a id="reused-passwords"></a>

### 7. Replace the password you reuse

**High** · Large benefit · Accounts

- **What to do**: Find the password you have used in more than one place. Change it on your three most important accounts first, and let the manager make the new ones. If your agent is connected to one of them, connect it again and have it read one email.
- **Done when**: Those three accounts each have a password used nowhere else.
- **Do first**: [Put your passwords in a manager](#password-manager)
- **Cost**: About 15 minutes, once.
- **In plain words**: When one site leaks, thieves try the same password everywhere.
- **Benefit**: Google went through 3.3 billion leaked logins. Where the record held a Gmail address, 7% of the passwords also opened that Gmail account, because they had been reused.
- **Evidence**: A, measured
- **Sources**: [Google: Understanding the root cause of account takeover (2017)](https://security.googleblog.com/2017/11/new-research-understanding-root-cause.html); [NIST: Digital Identity Guidelines: Authenticators (SP 800-63B-4)](https://pages.nist.gov/800-63-4/sp800-63b/authenticators); [FTC: How to recover your hacked email or social media account](https://consumer.ftc.gov/articles/how-recover-your-hacked-email-or-social-media-account)
- **Notes**: The data is from 2016 and 2017. Do mail, bank and payments first, and the rest whenever you next sign in there.

<a id="signed-in-devices"></a>

### 8. Sign out devices you don't know

**High** · Medium benefit · Accounts

- **What to do**: Open the devices list of your main email or cloud account. Ask your agent which entry is its own; a hosted agent can show a strange city. Sign out anything else you don't recognise or no longer own. If a stranger was there, change the password and reconnect your agent.
- **Done when**: Every device on the list is one you own, or one your agent uses.
- **Cost**: About 5 minutes, and another look after 90 days.
- **In plain words**: A device that is still signed in needs no password.
- **Benefit**: Signing a strange device out ends its access. Whoever holds it has to get past the password and the second step again.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Google: See devices with account access](https://support.google.com/accounts/answer/3067630)
- **Notes**: Locations are often wrong, and an agent or a VPN can show up in another city. Check before you remove something of your own.

<a id="recovery-contact"></a>

### 9. Choose someone who can help you back in

**High** · Medium benefit · Accounts

- **What to do**: Apple Account: Settings, your name, Sign-In & Security, Recovery Contacts. Google Account: Security & sign-in, Recovery contacts. Add someone you trust.
- **Done when**: The person appears on the page and has agreed to help.
- **Skip if**: None of your main accounts offers this.
- **Cost**: About 5 minutes, once. You have to ask someone.
- **In plain words**: A recovery contact can give you a code but can't open your account.
- **Benefit**: One more person can help you get a recovery code. Apple and Google both say that this person can't see into your account.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Apple: Set up a recovery contact for your Apple Account](https://support.apple.com/102641); [Google: Set up recovery options](https://support.google.com/accounts/answer/183723)
- **Notes**: Pick someone who would tell you about a new number, and change it if things between you change.

<a id="phone-number-lock"></a>

### 10. Lock your phone number

**High** · Medium benefit · Accounts

- **What to do**: Ask your mobile carrier, in its app or by calling, to put a PIN on your account and to block SIM swaps and number transfers.
- **Done when**: The carrier confirms the lock or PIN is active, or tells you it has none.
- **Cost**: About 10 minutes, once.
- **In plain words**: Someone who moves your number to their phone receives your codes.
- **Benefit**: Researchers tried five US prepaid carriers, and all five used checks that an attacker could easily get past before moving a number. A lock adds a step on the carrier's side.
- **Evidence**: B, recommended or partly measured
- **Sources**: [USENIX SOUPS 2020: An empirical study of wireless carrier authentication for SIM swaps](https://www.usenix.org/conference/soups2020/presentation/lee); [FTC: SIM swap scams: how to protect yourself](https://consumer.ftc.gov/consumer-alerts/2019/10/sim-swap-scams-how-protect-yourself); [FCC: Rules to protect consumers' cell phone accounts](https://www.fcc.gov/node/262577)
- **Notes**: The study is from the US in 2020, and rules differ by country. Where the shop asks for your ID in person the risk is lower, but a default service password still needs changing.

<a id="linked-chats"></a>

### 11. Check who is linked to your chats

**High** · Medium benefit · Privacy

- **What to do**: In WhatsApp, Signal, Telegram or the app you use most, open Linked devices (Telegram calls it Devices). If your agent uses this app too, ask it which entry is its own. Unlink anything else you don't recognise.
- **Done when**: The list shows only your own devices and, if you use it there, your agent.
- **Cost**: About 3 minutes, and another look after 90 days.
- **In plain words**: One scanned QR code can show someone every message from then on.
- **Benefit**: Google's security team has seen malicious QR codes dressed up as group invites. Once scanned, new messages reach the attacker at the same moment. One look at the list shows it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Google Threat Intelligence: Signals of trouble: linked device phishing](https://cloud.google.com/blog/topics/threat-intelligence/russia-targeting-signal-messenger)
- **Notes**: The report is about Signal and targeted groups. Linked devices work the same way in other chat apps.

Next: [Keep your money where it is](02-money.md)
