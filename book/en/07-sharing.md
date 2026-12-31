# 7. Choose what you give to AI

[All chapters](../../README.md) · [How entries are rated](../rules.md) · [简体中文](../zh-CN/07-sharing.md)

What never to paste, what to clean first, and how to tidy up what's already there.

<a id="no-secrets-in-chat"></a>

### 1. Keep passwords out of your agent

**High** · Large benefit · Accounts · With your agent

- **What to do**: Give your agent a standing rule: never ask for, save or repeat passwords, one-time codes or recovery codes. Have it search its memory and say where any are, without the value. For each, change the password or make new codes yourself. Then have it delete the old entry.
- **Done when**: The rule is saved, its memory holds none of these any more, and every password or recovery code it had is replaced.
- **Cost**: About 10 minutes, and another look after 180 days.
- **In plain words**: Chats, logs and memory files are kept, and they are copied to places you don't see.
- **Benefit**: If its memory leaks, there's no password in it. For old chats, see [chapter 7, entry 6](#old-chats).
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: For one you've already sent, deleting the chat doesn't help. Change the password.

<a id="work-data"></a>

### 2. Find your workplace's AI rule

**High** · Large benefit · Privacy

- **What to do**: Look up which AI tools your employer or school allows. If you can't find it, send this question: "Which AI tools may I use for work, and what must not go into them?" Until you know, keep work material out of personal AI apps.
- **Done when**: The rule is in front of you, or your question is sent.
- **Skip if**: You don't work or study anywhere.
- **Cost**: About 10 minutes, once. Some work material can no longer go into your AI app.
- **In plain words**: Company and client information isn't yours to share.
- **Benefit**: Company and client data doesn't leave because it was convenient, and you don't end up answering for it.
- **Evidence**: C, good practice
- **Sources**: Ordinary good practice, no source of its own.
- **Notes**: We found no public figure to quote. Rules differ, so go by what's in writing.

<a id="shared-links"></a>

### 3. Take back shared chat links

**High** · Medium benefit · Privacy

- **What to do**: Open the list of links you have shared. ChatGPT: Settings, Data Controls, Shared links. Delete the ones nobody needs any more.
- **Done when**: The list holds only links you still want working.
- **Skip if**: You have never shared a chat.
- **Cost**: About 5 minutes, and another look after 180 days.
- **In plain words**: Anyone who has the link can open the chat.
- **Benefit**: Chats you shared and forgot can no longer be opened.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenAI: ChatGPT shared links FAQ](https://help.openai.com/en/articles/7925741-chatgpt-shared-links-faq)
- **Notes**: Copies that others saved stay with them.

<a id="meeting-recorders"></a>

### 4. Check which AI joins your calls

**High** · Medium benefit · Privacy

- **What to do**: Look in your calendar and meeting apps for AI note-takers. Turn off joining every meeting automatically, and tell people when you use one.
- **Done when**: Automatic joining is switched off in every note-taker you found.
- **Skip if**: You don't use online meetings.
- **Cost**: About 5 minutes, and another look after 90 days.
- **In plain words**: A note-taker that joins by itself also records the conversations you would rather keep private.
- **Benefit**: No uninvited note taker turns up in your calls.
- **Evidence**: C, good practice
- **Sources**: Ordinary good practice, no source of its own.
- **Notes**: We found no public figure. In some places everyone has to agree to a recording, so ask first.

<a id="photo-location"></a>

### 5. Share photos without the place

**Moderate** · Medium benefit · Privacy

- **What to do**: iPhone: choose a photo, tap Share, then Options, and turn off Location. Android: Google Photos leaves the place out unless you add it; in other galleries, look in the sharing options. Email one photo to yourself this way. If it still shows a place, send a screenshot of it instead.
- **Done when**: The details of the photo you received show no place.
- **Cost**: About 5 minutes to learn, then each time it comes up.
- **In plain words**: A photo taken at home can carry your address.
- **Benefit**: People who get the photo can't tell where you live.
- **Evidence**: B, recommended or partly measured
- **Sources**: [Apple: Manage location metadata in Photos](https://support.apple.com/guide/personal-safety/ips0d7a5df82); [Google: How Google Photos protects your location data](https://support.google.com/photos/answer/11190100)
- **Notes**: A street sign or the view from the window gives it away too. Look before you send.

<a id="old-chats"></a>

### 6. Delete the chats you'd hate to see leaked

**Moderate** · Medium benefit · Privacy

- **What to do**: Search your AI chats for your bank's name, your doctor, your address and the word password; without a search box, go through the titles. If a password turns up, change it first. Delete what you don't need. For the next private question, use a temporary chat or delete it afterwards.
- **Done when**: Those searches come back empty, or show only chats you want to keep.
- **Cost**: About 15 minutes, and another look after 180 days. Deleted chats are gone for you too.
- **In plain words**: Anyone who gets into your AI account can read all of it.
- **Benefit**: If someone gets into the account, there's far less to find.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenAI: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq); [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: Deleting doesn't clear the company's servers at once. That usually takes a while.

<a id="sharing-rule"></a>

### 7. Write your three-line sharing rule

**Moderate** · Small benefit · Privacy · With your agent

- **What to do**: Write three lines: never goes into AI, goes in with names removed, fine to share. On each, name one kind of thing from your own life, such as "my passport number", without the thing itself. Give the rule to your agent.
- **Done when**: Your agent can repeat your three lines back to you.
- **Cost**: About 5 minutes, and another look after 365 days.
- **In plain words**: Deciding once is easier than deciding in the middle of a task.
- **Benefit**: Next time you wonder whether you can paste something, you look at three lines.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: A rule doesn't stop a slip. For what really matters, don't give access at all.

<a id="redact-once"></a>

### 8. Clean one document before AI sees it

**Moderate** · Medium benefit · Privacy

- **What to do**: Take a document you would like help with and make a copy. Before your agent sees it, replace names, addresses and account numbers yourself with labels like NAME-1. Then share only the copy.
- **Done when**: The copy still makes sense, and nobody in it can be identified.
- **Do first**: [Write your three-line sharing rule](#sharing-rule)
- **Cost**: About 10 minutes to learn, then each time it comes up. A few minutes of work per document.
- **In plain words**: Most questions about a contract or a letter don't need to say whose it is.
- **Benefit**: AI can still help with the contract without knowing whose it is.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: Blacking out a picture may not be enough, so replace the text. The file's properties can hold a name as well.

<a id="training-setting"></a>

### 9. Decide whether AI companies train on your chats

**Moderate** · Small benefit · Privacy

- **What to do**: In each AI app, find the setting. ChatGPT: Settings, Data Controls. Claude: Settings, Privacy. Set it the way you want it.
- **Done when**: In every AI app you use that has this setting, it now shows what you picked.
- **Cost**: About 5 minutes, and another look after 180 days.
- **In plain words**: The default was chosen by the company, not by you.
- **Benefit**: Whether your chats are used for training is your choice and not the default.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OpenAI: Data controls FAQ](https://help.openai.com/en/articles/7730893-data-controls-faq); [Anthropic: How do I change my model improvement privacy settings?](https://privacy.claude.com/en/articles/12109829)
- **Notes**: With it off, companies still keep chats for a while for safety and operations.

<a id="others-in-chats"></a>

### 10. Delete what you told AI about other people

**Moderate** · Small benefit · Privacy

- **What to do**: Search your AI chats for the names of two people close to you, or go through the titles. For each photo, message or health detail about them, delete the chat or ask them whether it may stay.
- **Done when**: Each chat you found is deleted, or the person said that it may stay.
- **Skip if**: You have never told AI anything about another person.
- **Do first**: [Write your three-line sharing rule](#sharing-rule)
- **Cost**: About 10 minutes, once.
- **In plain words**: It is their information, and they never got to choose where it is kept.
- **Benefit**: Other people's health, photos and messages are no longer in your AI account.
- **Evidence**: B, recommended or partly measured
- **Sources**: [OWASP: LLM02:2025 Sensitive Information Disclosure](https://genai.owasp.org/llmrisk/llm022025-sensitive-information-disclosure/)
- **Notes**: From now on, write "a friend" instead of the name.

<a id="voice-history"></a>

### 11. Clear your voice assistant's recordings

**Moderate** · Small benefit · Privacy

- **What to do**: Find your voice assistant's saved recordings, delete them, and set how long new ones are kept. Google: Google Account, Data & privacy, Web & App Activity, Manage activity. Others: look for voice history in the app's privacy settings.
- **Done when**: The history is empty or set to delete itself.
- **Skip if**: You have no smart speaker or voice assistant.
- **Cost**: About 10 minutes, and another look after 180 days.
- **In plain words**: Speakers sometimes wake up by mistake and save what they hear.
- **Benefit**: In a lab test with TV shows playing, smart speakers woke by mistake 0.95 times an hour. Clear the history and those clips are no longer kept.
- **Evidence**: B, recommended or partly measured
- **Sources**: [PoPETs 2020: When speakers are all ears: misactivations of smart speakers](https://petsymposium.org/popets/2020/popets-2020-0072.php); [Google: Manage audio recordings in your Web & App Activity](https://support.google.com/accounts/answer/6030020)
- **Notes**: The models were from 2020, and an ordinary home should get fewer.

Previous: [Don't take AI's word for everything](06-trust.md) · Next: [Be ready to lose a phone or a laptop](08-devices.md)
