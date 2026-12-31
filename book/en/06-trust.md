# 6. Don't take AI's word for everything

[All chapters](../../README.md) · [How entries are rated](../rules.md) · [简体中文](../zh-CN/06-trust.md)

AI is just as confident when it's wrong. This chapter is about when to check, and how to undo what it did.

<a id="phone-numbers"></a>

### 1. Get support numbers from the company itself

**Exceptional** · Large benefit · Money

- **What to do**: Pick a company you may need to call one day, such as your internet provider or an airline. Take its support number from its app, a bill or its own website, not from an AI answer, an ad or a pop-up, and save it.
- **Done when**: The number is in your contacts, and it came from the company itself.
- **Cost**: About 5 minutes, once.
- **In plain words**: Scammers plant fake support numbers where people and AI tools look for them.
- **Benefit**: Asked for the sign-in pages of 50 brands, an AI model gave domains of which 34% didn't belong to the brand. The same goes for phone numbers: get them from the company.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Netcraft: Large language models are falling for phishing scams (2025)](https://www.netcraft.com/blog/large-language-models-are-falling-for-phishing-scams); [FTC: How to spot, avoid, and report tech support scams](https://www.consumer.ftc.gov/articles/0346-tech-support-scams)
- **Notes**: The test was about web addresses and not phone numbers. The FTC says that scammers also buy search ads with fake support lines.

<a id="undo-files"></a>

### 2. Make sure you can undo its edits

**Exceptional** · Large benefit · Files · With your agent

- **What to do**: Ask your agent what keeps old versions of files it edits: version history, snapshots or checkpoints (off at first in Hermes Agent). Nothing? Turn one on, or have it copy each file before editing. Then have it create a test file, change it, and restore the old version from there.
- **Done when**: The test file is back to its old version, taken from that history or copy and not typed again.
- **Skip if**: Your agent can't change files.
- **Cost**: About 10 minutes, once.
- **In plain words**: Agents edit many files quickly, and mistakes come along with the rest.
- **Benefit**: If your agent ruins a file, you're one step from the old version.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Hermes Agent: Checkpoints and rollback](https://hermesagent.com/docs/user-guide/checkpoints-and-rollback)
- **Notes**: Snapshots usually cover files it edits and not what its commands delete, so you still need a backup.

<a id="read-before-send"></a>

### 3. See it before it goes out

**High** · Large benefit · Control of your agent · With your agent

- **What to do**: Have your agent save this rule: "Before you send anything in my name, show me the full text and every recipient." Test it with a message to yourself.
- **Done when**: The test showed the whole text and the address, and it waited for your yes.
- **Skip if**: Your agent can't send messages.
- **Do first**: [See what your agent can do without asking](04-agent-reach.md#agent-approvals)
- **Cost**: About 5 minutes to learn, then each time it comes up. Nothing goes out until you've read it.
- **In plain words**: A message sent in your name can't be unsent, and it reads as yours.
- **Benefit**: A wrong name or a wrong sentence gets caught before anyone reads it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenAI: Hardening Atlas against prompt injection](https://openai.com/index/hardening-atlas-against-prompt-injection); [OWASP: LLM06:2025 Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/)
- **Notes**: Read the recipients first, then the text.

<a id="high-stakes"></a>

### 4. Save who you'd ask about serious things

**High** · Medium benefit · Not being misled

- **What to do**: Save three contacts: who you would ask about health, about the law and about a large sum of money, such as your doctor, a legal advice service and your bank. Use AI to prepare your questions, and let them give the answer.
- **Done when**: All three are in your contacts with a phone number.
- **Cost**: About 10 minutes, once.
- **In plain words**: AI doesn't know your full situation and can't answer for being wrong.
- **Benefit**: When it matters you know who to call, and you don't decide on an AI answer alone.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM09:2025 Misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)
- **Notes**: AI is good for working out your questions and sorting the paperwork beforehand.

<a id="activity-log"></a>

### 5. Read one day of your agent's activity

**High** · Medium benefit · Control of your agent · Your agent can look

- **What to do**: Have your agent show what it did yesterday: files changed, messages sent, sites opened, money spent. Compare it with what you asked for.
- **Done when**: Every action matches something you asked for. If one doesn't, you have told your agent to stop and to walk you through its incident guide.
- **Cost**: About 5 minutes, and another look after 60 days.
- **In plain words**: You notice something odd only if you know what normal looks like.
- **Benefit**: Once you've seen a normal day, an odd one stands out.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/); [OpenClaw: Operator incident response](https://docs.openclaw.ai/gateway/security/operator-incident-response)
- **Notes**: Its log is better evidence than its own account. Compare the two if you can.

<a id="check-one-claim"></a>

### 6. Check one thing AI told you

**Moderate** · Medium benefit · Not being misled · With your agent

- **What to do**: Take one claim from a recent AI answer that you might act on. Have your agent open the original source, and read the sentence yourself.
- **Done when**: You found the sentence that supports it, or you found out that there isn't one.
- **Cost**: About 5 minutes to learn, then each time it comes up.
- **In plain words**: AI writes a wrong answer in the same confident voice as a right one.
- **Benefit**: Journalists from 22 public broadcasters checked more than 3,000 AI answers: 45% had at least one significant problem and 20% had major errors of fact.
- **Evidence**: A, measured
- **Sources**: [EBU and BBC: News integrity in AI assistants (2025)](https://www.ebu.ch/news/2025/10/ai-s-systemic-distortion-of-news-is-consistent-across-languages-and-territories-international-study-by-public-service-broadcaste); [OWASP: LLM09:2025 Misinformation](https://genai.owasp.org/llmrisk/llm092025-misinformation/)
- **Notes**: The questions were about news and the models were from 2025. Check what you're going to act on and let small talk be.

<a id="always-allow"></a>

### 7. Clear out your "always allow" list

**Moderate** · Medium benefit · Control of your agent · Your agent can look

- **What to do**: Have your agent list everything you once approved for good. Take back whatever is broad, whatever you don't remember, and anything that sends, deletes or pays. Keep what this reminder needs. Have it write a short reason next to each one you keep.
- **Done when**: Each permanent approval left is narrow, and the reason for it is written next to it.
- **Skip if**: Your agent doesn't keep permanent approvals.
- **Do first**: [See what your agent can do without asking](04-agent-reach.md#agent-approvals)
- **Cost**: About 5 minutes, and another look after 90 days. Some actions start asking again.
- **In plain words**: People press "always" when they are tired of being asked, and it stays that way.
- **Benefit**: You take back standing permissions you gave in passing. People accept 93% of requests, and "always allow" often happens the same way.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Anthropic: Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode); [OpenClaw: Exec approvals](https://docs.openclaw.ai/tools/exec-approvals); [Anthropic: Claude Code security](https://code.claude.com/docs/en/security)
- **Notes**: The 93% is about Claude Code users. Keep the ones that only read, or it will pester you again.

<a id="package-names"></a>

### 8. Check a package before it is installed

**Moderate** · Medium benefit · Accounts · With your agent

- **What to do**: Give your agent a rule: before installing a software package it thought of itself, open the package's page and check its age, its maker and its downloads.
- **Done when**: The rule is saved, and your agent showed you the check on one package.
- **Skip if**: Neither you nor your agent installs software packages.
- **Cost**: About 5 minutes to learn, then each time it comes up. A short wait with each new package.
- **In plain words**: In one large study, at least 5.2% of the packages suggested by commercial AI models didn't exist. Attackers can register such names.
- **Benefit**: Researchers had 16 models write 576,000 pieces of code. At least 5.2% of the packages suggested by commercial models didn't exist, and 21.7% for open-source ones. A look at the page keeps you from installing one that someone registered under such a name.
- **Evidence**: A, measured
- **Sources**: [USENIX Security 2025: We Have a Package for You! Package hallucinations by code generating LLMs](https://www.usenix.org/conference/usenixsecurity25/presentation/spracklen)
- **Notes**: Skip this if you don't write code and your agent installs nothing.

<a id="explain-command"></a>

### 9. Ask what a command does before you approve it

**Moderate** · Medium benefit · Control of your agent · With your agent

- **What to do**: Ask your agent for the last command it ran, and two answers about it: what did it change, and how would you undo it? Then tell it to give both answers whenever it asks you to approve a command.
- **Done when**: You have both answers for one real command, and your agent has saved the instruction.
- **Skip if**: Your agent can't run commands.
- **Cost**: About 5 minutes to learn, then each time it comes up. Two more lines to read per command.
- **In plain words**: Approving something you can't read protects nobody.
- **Benefit**: Before you approve, you know what it changes and how to undo it.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Anthropic: Claude Code auto mode](https://www.anthropic.com/engineering/claude-code-auto-mode); [Anthropic: Claude Code security](https://code.claude.com/docs/en/security); [Microsoft: Think before you Click(Fix)](https://www.microsoft.com/en-us/security/blog/2025/08/21/think-before-you-clickfix-analyzing-the-clickfix-social-engineering-technique)
- **Notes**: The explanation comes from the same agent and can be wrong. For anything that deletes, ask a second tool.

<a id="image-origin"></a>

### 10. Look up where a picture came from

**Moderate** · Small benefit · Not being misled

- **What to do**: Take a striking public picture from your feed and open it at contentcredentials.org/verify. If it has no record, use an image search to look for who published it first.
- **Done when**: You ran the check, and an image search if there was no record. You have the name of whoever published it first, or you left it unshared.
- **Cost**: About 5 minutes to learn, then each time it comes up.
- **In plain words**: A missing record proves nothing either way, so the first publisher matters more than how real it looks.
- **Benefit**: Looking won't tell you: across 56 papers, people told real from fake 55.54% of the time, about as good as guessing. Finding the source works better.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Computers in Human Behavior Reports: Human performance in detecting deepfakes: a meta-analysis of 56 papers (2024)](https://doaj.org/article/a2803c8a1b9441458f000fd0fe82ea47); [Content Authenticity Initiative: Using the Verify tool](https://opensource.contentauthenticity.org/docs/verify); [FBI IC3: Criminals use generative AI to facilitate financial fraud (PSA241203)](https://www.ic3.gov/PSA/2024/PSA241203)
- **Notes**: Most pictures carry no credentials. Finding none is normal and doesn't make it a fake.

Previous: [Keep your agent from being led astray](05-agent-input.md) · Next: [Choose what you give to AI](07-sharing.md)
