# Everyday AI Safety Advisor

[English](README.md) | **简体中文**

这是给个人 Agent 使用的 AI 安全 Skill：按 1 到 100 的顺序，每个本地日历日提供一项行动，记录进度，并持续跟进未完成事项。默认使用英文；你可以随时切换中文。进度追踪器不需要外部依赖或账户。

## 开始

1. 将 `skills/everyday-aisafety-advisor/` 复制到你的 Agent 的 skills 目录（GitHub Copilot CLI 通常为 `~/.copilot/skills/everyday-aisafety-advisor/`）。其中包含 Skill、建议、脚本和参考文档。跟踪器需要 Python 3.9+。
2. 对 Agent 说：**“请用中文开始每天的 AI 安全建议。”** 默认英文；如果希望英文，直接说 **“Start my daily AI safety advisor in English.”**
3. 完成时提供最少的、非敏感的证据；未完成时说 **“暂缓”** 或 **“被阻塞”**。不会自动跳过；只有明确豁免才可前进，并与完成分别统计。
4. 通过 Agent 的调度器设置每日提醒；查看 [调度指南](skills/everyday-aisafety-advisor/references/scheduling.md)。Skill 不能自行唤醒空闲 Agent，也不能强迫用户行动。

```bash
python skills/everyday-aisafety-advisor/scripts/advisor.py start --lang zh-CN
python skills/everyday-aisafety-advisor/scripts/advisor.py today --lang zh-CN
python skills/everyday-aisafety-advisor/scripts/advisor.py status --lang zh-CN
```

## 100 项行动

- [英文：完整 100 项建议](skills/everyday-aisafety-advisor/references/advice.en.md)
- [简体中文：完整 100 项建议](skills/everyday-aisafety-advisor/references/advice.zh-CN.md)
- [中文：证据与提醒协议](skills/everyday-aisafety-advisor/references/protocol.zh-CN.md)
- [中文：事件应对](skills/everyday-aisafety-advisor/references/incident.zh-CN.md)
- [中文：调度与集成](skills/everyday-aisafety-advisor/references/scheduling.zh-CN.md)
- [English: scheduling and integrations](skills/everyday-aisafety-advisor/references/scheduling.md)

内容从资金与账户开始，再到 AI 诈骗、身份、设备恢复、数据与 Agent 权限，最后是事件演练和复查。每项都有验收标准；用户自报和工具验证分开标识。只有明确豁免才可跳过确实不适用的项目。

## 安全和隐私

- 默认只在本机保存进度：`~/.copilot/everyday-aisafety-advisor/state.json`，可用 `AI_SAFETY_STATE` 或 `--state` 更改。
- 不要输入密码、一次性验证码、通行密钥、恢复码、API 令牌、财务标识、私人消息或敏感文件。脚本只能识别常见的敏感格式，不能代替用户判断。
- 提醒不等于完成，不能强制用户行动，也不能保证绝对安全。不要把个人进度发布到 GitHub issue 或其他公共位置。

## 开发

```bash
python -m unittest discover -s tests -v
python skills/everyday-aisafety-advisor/scripts/advisor.py render
```

权威目录为 `skills/everyday-aisafety-advisor/references/advice.json`，两种 Markdown 目录由它生成。GitHub Actions 只运行测试，不发送提醒。

## 许可

[MIT](LICENSE)
