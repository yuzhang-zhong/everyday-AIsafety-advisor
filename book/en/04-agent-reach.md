# 4. Limit what your agent can touch

[All chapters](../../README.md) · [How entries are rated](../rules.md) · [简体中文](../zh-CN/04-agent-reach.md)

Which tools, files and money it gets, and who may talk to it. If you don't use an agent, skip chapters 4 and 5.

<a id="agent-who-can-talk"></a>

### 1. See who can message your agent

**Exceptional** · Large benefit · Control of your agent · Your agent can look

- **What to do**: Have your agent show who is allowed to write to it in each messaging app. Keep it to people you name, and don't leave it open to everyone.
- **Done when**: The list holds only you and people you chose. Strangers get a pairing step or no reply.
- **Skip if**: Your agent isn't connected to any messaging app.
- **Cost**: About 5 minutes, and another look after 90 days.
- **In plain words**: Anyone who can message your agent can try to give it orders.
- **Benefit**: Your agent stops taking orders from strangers.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenClaw: Access control and allowlists](https://docs.openclaw.ai/gateway/security/access-control); [Hermes Agent: Security](https://hermesagent.com/docs/user-guide/security)
- **Notes**: Groups count too. Add it to one, and everyone there may be able to talk to it.

<a id="agent-exposed"></a>

### 2. Make sure your agent isn't open to the internet

**Exceptional** · Large benefit · Control of your agent · Your agent can look

- **What to do**: Have your agent check whether its web page or gateway answers only on this machine and whether it needs a sign-in. If others can reach it, close it off or require a sign-in. On OpenClaw, `openclaw security audit` reports this.
- **Done when**: It answers only on your own machine or private network, or it requires a sign-in.
- **Skip if**: A company hosts your agent and you only sign in to it.
- **Cost**: About 3 minutes, and another look after 90 days.
- **In plain words**: An agent anyone can reach is a computer anyone can use.
- **Benefit**: If strangers can't connect, they can't use your computer's files and accounts.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenClaw: Running the security audit](https://docs.openclaw.ai/gateway/security/running-the-audit); [OpenClaw: Gateway security](https://docs.openclaw.ai/gateway/security)
- **Notes**: This is for agents you run on your own computer or server, even if you open them in a browser. Skip it only if a company hosts yours.

<a id="agent-approvals"></a>

### 3. See what your agent can do without asking

**High** · Large benefit · Control of your agent · Your agent can look

- **What to do**: Let your agent read its own settings and list every kind of action it can take without your yes: running commands, changing or deleting files, sending messages, buying things. Pick the ones that must ask first, and have it change those.
- **Done when**: Everything you picked now asks first in the settings. Where there is no such setting, it is in the agent's standing instructions.
- **Cost**: About 5 minutes, and another look after 90 days. A few kinds of action wait for you.
- **In plain words**: If your agent misreads one instruction, having to ask first keeps the mistake small.
- **Benefit**: With sending, deleting and paying behind your yes, one misread sentence can't do much harm.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Anthropic: Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode); [OWASP: LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/); [OpenClaw: Exec approvals](https://docs.openclaw.ai/tools/exec-approvals); [Hermes Agent: Security](https://hermesagent.com/docs/user-guide/security); [Anthropic: Claude Code security](https://code.claude.com/docs/en/security)
- **Notes**: Don't make it ask about everything. By Anthropic's own count, users accept 93% of the requests that pop up. Ask too often and nobody reads them.

<a id="agent-folders"></a>

### 4. Give your agent one folder

**High** · Large benefit · Privacy · With your agent

- **What to do**: Set a working folder for your agent and take away access to the rest of your home folder, above all ID scans, contracts and tax papers. Leave it the folders this reminder needs. Then ask it to open a harmless file outside.
- **Done when**: The settings name the folder, and the file outside it made the agent ask or fail.
- **Skip if**: Your agent has no access to files on your devices.
- **Do first**: [Back up your agent's setup](08-devices.md#agent-backup)
- **Cost**: About 10 minutes, once. To show it another file, you copy it in.
- **In plain words**: Whatever an agent can open, a trick can make it send.
- **Benefit**: If your agent is tricked, the only files on your computer it can take are the ones in this folder. Connected accounts are separate.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Anthropic: Claude Code security](https://code.claude.com/docs/en/security); [Hermes Agent: Security](https://hermesagent.com/docs/user-guide/security)
- **Notes**: Writing "don't look elsewhere" in its instructions doesn't count. Limit it in the settings, then test it.

<a id="agent-keys"></a>

### 5. Find keys lying in plain files

**High** · Large benefit · Accounts · Your agent can look

- **What to do**: Have your agent search its config, notes and workspace for API keys and tokens, reporting only file, kind and folders it couldn't search. For each, create a new key at the service, store it in the secret store yourself, test it, cancel the old one and delete it there.
- **Done when**: No key is left in the files it searched, apart from the one where your agent is meant to keep its keys.
- **Skip if**: A company hosts your agent and you never gave it a key.
- **Cost**: About 15 minutes, and another look after 180 days.
- **In plain words**: A key in a text file works for whoever reads the file.
- **Benefit**: Keys lying in files are the easiest thing to steal. A scan of the skills on ClawHub found keys written straight into 10.9% of them.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Snyk: ToxicSkills: malicious AI agent skills (February 2026)](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/); [OpenClaw: Secrets, storage, and logs](https://docs.openclaw.ai/gateway/security/secrets-and-storage); [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: That figure is about published skills, not your computer. Deleting the file isn't enough: cancel the old key on the service's site.

<a id="agent-spend-cap"></a>

### 6. Set a spending limit on your AI account

**High** · Medium benefit · Money

- **What to do**: On your AI provider's billing page, set a monthly limit and a usage alert. Check whether the limit stops use or only warns you. If you buy credit in advance, turn off automatic top-up or cap it. A real limit stops your agent, so leave room for a normal month.
- **Done when**: The page shows a limit that stops use, or automatic top-up is off or capped. If your provider only offers warnings, one is on.
- **Skip if**: You use a free plan or pay a flat price, and can't be charged more.
- **Cost**: About 5 minutes, once.
- **In plain words**: A loop, a leaked key or a long task can run up a bill overnight.
- **Benefit**: If the limit really stops use, a stolen key or a runaway task ends at the number you chose.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM10:2025 Unbounded Consumption](https://genai.owasp.org/llmrisk/llm102025-unbounded-consumption/)
- **Notes**: Some providers only send a warning and don't stop, so check which it is.

<a id="agent-tools"></a>

### 7. Get the full list of your agent's tools

**High** · Medium benefit · Control of your agent · Your agent can look

- **What to do**: Ask your agent for every tool, connector and account it can use, sorted into four groups: read, change, send, spend. Mark each one "keep" or "remove", and have it save the marked list.
- **Done when**: Every line on the saved list has your "keep" or "remove" next to it.
- **Cost**: About 5 minutes, and another look after 90 days.
- **In plain words**: You can't limit what you haven't seen, and tools pile up quietly.
- **Benefit**: You get one full list of what it can touch, and the next entries use it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **Notes**: Agents sometimes leave a tool out when they list their own. Compare it with the settings page.

<a id="agent-unused"></a>

### 8. Disconnect what it no longer uses

**High** · Medium benefit · Control of your agent · With your agent

- **What to do**: Open the list you marked, or ask your agent for a new one. In its settings, disconnect what you want gone and anything it hasn't needed in the last month. Keep what this reminder needs.
- **Done when**: Your agent lists its tools again, and only what you want to keep is there.
- **Do first**: [Get the full list of your agent's tools](#agent-tools)
- **Cost**: About 10 minutes, once.
- **In plain words**: A tool nobody uses still works for someone who tricks the agent.
- **Benefit**: One tool less is one way less to misuse it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **Notes**: Check first whether your daily reminder needs it.

<a id="agent-sandbox"></a>

### 9. Run its commands in a sandbox

**Moderate** · Large benefit · Files · With your agent

- **What to do**: Turn on your agent's sandbox or container setting, so its commands can't touch the rest of your computer. Have it run one harmless command there, then check that this reminder still works.
- **Done when**: The setting is on, and your agent showed that the test command ran inside it.
- **Skip if**: Your agent can't run commands, has no sandbox on your system, or a company hosts it away from your computer.
- **Do first**: [Back up your agent's setup](08-devices.md#agent-backup)
- **Cost**: About 20 minutes, once. Some tasks fail because they can't reach outside, and you allow them one by one.
- **In plain words**: A sandbox turns a bad command into a mess in one box.
- **Benefit**: If a command goes wrong, it breaks things in the sandbox and not on your computer.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenClaw: Prompt injection](https://docs.openclaw.ai/gateway/security/prompt-injection); [Hermes Agent: Security](https://hermesagent.com/docs/user-guide/security); [Anthropic: Claude Code security](https://code.claude.com/docs/en/security)
- **Notes**: Folders and network access you let into the sandbox stay open. It doesn't protect those.

<a id="agent-own-accounts"></a>

### 10. Give your agent its own account

**Moderate** · Medium benefit · Privacy · With your agent

- **What to do**: Pick one job your agent does in your own account, such as your calendar or one kind of mail. Set up a separate account for it, and share or forward only what that job needs, never sign-in or bank mail. Connect it, have the job done once, then disconnect yours.
- **Done when**: Your agent has done that job once from the new account, and yours is disconnected.
- **Skip if**: Your agent uses none of your accounts, or its job is to watch your own mailbox.
- **Cost**: About 15 minutes, once. One more account to look after, and you pass on what it needs to see.
- **In plain words**: Its own account limits what it can see, and you can switch it off without locking yourself out.
- **Benefit**: If it makes a mistake, it happens in its own account and not in ten years of your mail.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM01:2025 Prompt Injection](https://genai.owasp.org/llmrisk/llm01-prompt-injection/); [OWASP: LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **Notes**: Don't share the whole mailbox because it's easier.

<a id="agent-grants"></a>

### 11. Check what you granted from the account's side

**Moderate** · Medium benefit · Privacy

- **What to do**: Open the connected apps page of your email or cloud account (Google: myaccount.google.com/linkedapps). Remove access your agent doesn't need, or reconnect it read-only where offered. Mail with authorization codes: delete only codes you're sure nothing uses. The mail apps on your phone and computer may each need one.
- **Done when**: Only apps you use are left there, and nothing lets your agent do more than its job.
- **Do first**: [Give your agent its own account](#agent-own-accounts)
- **Cost**: About 10 minutes, and another look after 180 days.
- **In plain words**: Removing a tool from the agent doesn't always cancel the permission your account gave it.
- **Benefit**: Once the grant is gone, your agent can't read your things, even if the tool is still installed.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Google: Manage links between your Google Account and other apps](https://support.google.com/accounts/answer/13533235); [Model Context Protocol: Security best practices](https://modelcontextprotocol.io/docs/tutorials/security/security_best_practices)
- **Notes**: Removing one you still use stops that feature. Connect it again and it works.

Previous: [Don't fall for fake voices and messages](03-fakes.md) · Next: [Keep your agent from being led astray](05-agent-input.md)
