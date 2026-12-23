<div align="center" markdown="1">

# 每日 AI 安全教练

**让你的个人 Agent 每天陪你做一件安全小事。**<br>
一共 100 条，一天一条。你同意后，它会检查自己的权限、工具和记忆，也会帮你打理账户、防骗和备份，并记得上次做到哪里。

[![Agent Skill](https://img.shields.io/badge/Agent_Skill-SKILL.md-1f1d1a?style=flat-square)](skills/everyday-aisafety-advisor/SKILL.md)
[![测试](https://github.com/yuzhang-zhong/everyday-AIsafety-advisor/actions/workflows/ci.yml/badge.svg)](https://github.com/yuzhang-zhong/everyday-AIsafety-advisor/actions/workflows/ci.yml)
[![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-b4532a?style=flat-square)](#它需要什么会存什么)
[![MIT 许可](https://img.shields.io/badge/License-MIT-6f6a62?style=flat-square)](LICENSE)

[安装](#安装) · [全部 100 条](skills/everyday-aisafety-advisor/references/actions.zh-CN.md) · [正在出事，怎么办](skills/everyday-aisafety-advisor/references/incident.zh-CN.md) · [常见问题](#常见问题)

[English](README.md) · **简体中文**

</div>

<p align="center"><picture><source media="(max-width: 600px)" srcset="docs/hundred-days.zh-CN.phone.svg"><img src="docs/hundred-days.zh-CN.svg" width="100%" alt="100 条行动排成十行十列，每行一个主题。实心是 Agent 可以替你查的，半实心是一起做的，空心是只有你能做的，虚线圈表示过一阵会回来复查。"></picture></p>

## 一天是什么样的

> **Agent：** 今天五分钟，这条是关于我的。我可以看一遍自己的设置，列出我不用问你就能做的事，比如发消息、删文件。万一我理解错了，要先问你的事就闯不了大祸。要我查一下吗？
>
> **你：** 查吧
>
> **Agent：** 查完了，什么都没改：
> - 运行命令：会先问你
> - 用你的名义发消息：**不会问**
> - Telegram：**谁都能给我发消息**
>
> 我建议改掉后两项，要改吗？

你可以回「做完了」「先不做」「跳过」「换一条」或「一周一次就够」。你一直不回，它也会安静下来：先改成一周一次，然后就不发了，等你来找它。

## 安装

| Agent | 命令 |
|---|---|
| OpenClaw | `git clone https://github.com/yuzhang-zhong/everyday-AIsafety-advisor`，再运行 `openclaw skills install ./everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Hermes Agent | `hermes skills install yuzhang-zhong/everyday-AIsafety-advisor/skills/everyday-aisafety-advisor` |
| Claude Code | `/plugin install everyday-aisafety-advisor --marketplace yuzhang-zhong/everyday-AIsafety-advisor` |
| 其他能读 `SKILL.md` 的 Agent | 把 `skills/everyday-aisafety-advisor/` 复制到它的 skills 文件夹 |

然后说一句：**「每天早上九点给我一条 AI 安全建议。」** Agent 会设好自己的提醒，各平台的命令在 [hosts.md](skills/everyday-aisafety-advisor/references/hosts.md)（英文）。

## 前十天

很多人做几天就停了，所以收益最大的放在最前面。

1. 先锁好主邮箱
2. 看看哪些事 Agent 不用问你就能做
3. 存下银行真正的电话
4. 和亲近的人约一个暗号
5. 每笔支出都收到提醒
6. 别让 Agent 碰密码
7. 和身边的人定一条规矩：越急越要先核实
8. 让 Agent 花钱前先问你
9. 防住看到你锁屏密码的小偷
10. 学会让 Agent 停下来

之后是九个主题，每个十条：Agent 能碰到什么、Agent 读什么和装什么、账户、钱、假的声音和消息、设备与备份、分享给 AI 的东西、AI 说的和做的能信多少、出事的时候。[看全部 100 条](skills/everyday-aisafety-advisor/references/actions.zh-CN.md)，每条都写了怎么做、怎样算完成、为什么，以及依据来自哪里。

## 它是怎么工作的

「每日 AI 安全教练」（Everyday AI Safety Advisor）是一个开源的 Agent 技能：一份说明、100 条行动和一个小脚本，由你自己的 Agent 读取和运行。支持 OpenClaw、Hermes Agent、Claude Code 和其他能读 `SKILL.md` 的 Agent，有英文和简体中文。

- **Agent 负责看，你负责决定。** 有 13 条 Agent 可以检查自己，另有 28 条和你一起做。每一处改动都要你单独同意。它不会替你登录，也不会动你的钱。
- **一天一条，不会卡住。** 后面要用到的，前面先准备好。说「先不做」，这条会在 3 天、7 天、30 天后再回来，其他的照常继续。有 40 条会定期回来复查，因为设置会变，工具也会越装越多。
- **建议有据可查。** 100 条里有 91 条附了来源，如 NIST、CISA、FBI、FTC、OWASP 或厂商自己的帮助页，2026 年 12 月 22 日和 23 日逐一打开过。另外九条是通用的好习惯，也写明了。
- **出事时有步骤可照。** 钱转出去了、账户被盗、Agent 自己乱动：[应急指南](skills/everyday-aisafety-advisor/references/incident.zh-CN.md)按先后顺序写好每一步，还列了 14 个地区的报案渠道。

## 常见问题

### 怎么查 Agent 有哪些事不问我就能做？

直接问它：「把你不用我点头就能做的事都列出来：运行命令、改文件、删文件、发消息、买东西。」再拿它的回答和设置对一遍，因为 Agent 说自己的事也会说错。

- **Claude Code：** `/permissions` 会列出规则。也看一眼当前的权限模式：终端和 VS Code 里默认是 auto 模式，由另一个模型替你批准操作（[安全说明](https://code.claude.com/docs/en/security)，英文）。
- **OpenClaw：** `openclaw approvals get` 会显示命令实际生效的规则（[命令审批](https://docs.openclaw.ai/tools/exec-approvals)，英文）。
- **Hermes Agent：** 看 `~/.hermes/config.yaml` 里的 `approvals.mode`。默认的 `smart` 会让模型批准它认为风险低的命令，`manual` 则是每条危险命令都问你（[安全说明](https://hermesagent.com/docs/user-guide/security)，英文）。

这些设置主要管命令。它能不能发邮件、买东西，要看你连接了哪些账户和工具，第 11 到 20 条就是带你查这些。

### 我的个人 Agent 安全吗？

要看它能碰到什么，以及哪些事不用问你就能做。一个会读邮件、登录着账户上网、又能发消息的 Agent，可能被网页或邮件里藏着的文字带偏，这叫提示词注入。没有哪个设置能彻底消除这个风险，[Anthropic 对会上网的 Agent 也是这么说的](https://www.anthropic.com/research/prompt-injection-defenses)。你能做的是让损失变小：少给工具，发送、删除、付款前先问你，并且知道怎么马上停掉它。第 2 条和第 11 到 30 条讲的就是这些。

### 它需要什么，会存什么？

只需要 Python 3.9 或更新版本，不用装别的包，不用账户，也不用 API 密钥。（Windows 没有自带时区表：Agent 所在的机器和你不在同一个时区时，设置时区需要装 `tzdata` 包。）脚本不联网。它只在你的机器上存一个文件 `~/.everyday-ai-safety/progress.jsonl`，里面有语言、时区、提醒频率，以及哪条行动在哪天发送、展示、完成、推迟或跳过。没有任何命令接受自由文字，所以密码不可能被存进去。删掉文件，记录就没了。聊天记录是另一回事，由你用的聊天软件保存。

### 支持哪些 Agent，测过吗？

在 OpenClaw 2026.12.17、Hermes Agent 0.19.0 和 Claude Code 2.1.354 上能安装并加载。之后又让只拿到这个技能文件夹的全新 Agent 处理了几天的对话，里面有把密码贴进聊天的、笔记里藏了指令的，也有正在被骗的。出了哪些问题、改了什么，都写在[实测记录](docs/field-test.md)（英文）里。真实定时器连续多天的推送还没有测过。

### 我好像正在被骗，先做什么？

先挂断。如果对方让你装过应用或共享过屏幕，马上关掉那台设备的 Wi-Fi 和移动数据。然后打银行卡背面印的电话，请银行拦下付款、锁住银行卡。后面的步骤在[应急指南](skills/everyday-aisafety-advisor/references/incident.zh-CN.md)里，账户被盗、Agent 自己乱动也写在那里。

### 没有 Agent 也能用吗？

可以。运行 `python3 skills/everyday-aisafety-advisor/scripts/coach.py start --lang zh-CN`，之后每天运行 `today`，做完了运行 `done 名称`。也可以直接看[清单](skills/everyday-aisafety-advisor/references/actions.zh-CN.md)。

### 做完就安全了吗？

没有哪份清单能保证这一点。它能让常见的攻击更难得手，让出事那天短一些。它不是法律、财务或专业安全建议；如果单位有安全团队，以他们的规定为准。

## 参与改进

发现菜单位置变了、链接失效，或者有更好的来源？欢迎提 issue 或 pull request。行动内容在 [`actions.json`](skills/everyday-aisafety-advisor/references/actions.json)。每一条都要是普通人当天几分钟能做完的事，`done_when` 要写做完能看到什么，不能只写「知道了」。改完后运行：

```bash
python tools/build.py                        # 生成两份清单和图
python -m unittest discover -s tests
```

请不要把自己的进度和私人信息写进 issue。这个技能本身的安全问题，请[私下报告](.github/SECURITY.md)（英文）。

## 许可

[MIT](LICENSE)。给机器读的摘要：[llms.txt](llms.txt)。[更新记录](docs/CHANGELOG.md)（英文）。
