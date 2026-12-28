# InpGuard | 本地前置脱敏工具 · Local AI Pre-Desensitization Tool

![Version](https://img.shields.io/badge/version-v1.0.0-brightgreen)
![License](https://img.shields.io/badge/license-MIT-blue)
![Platform](https://img.shields.io/badge/platform-Windows-0078D6)
![Python](https://img.shields.io/badge/python-3.11+-yellow)
![Qt](https://img.shields.io/badge/PySide6-6.5+-green)

## 简介 | Introduction

### 中文

本工具是 **Windows 本地离线 AI 输入脱敏工具**，面向开发者、AI 用户与 Agent 使用者。
在把文本、代码发送给任意大模型、AI Agent、智能助手之前，**在本机提前过滤隐私与机密内容**，降低泄密风险。
全程**纯本地运算、不上传原文、无云端通信、无后台联网**。

![InpGuard 主界面](docs/screenshot-main.png)

### English

A fully **local offline Windows desensitization tool** for developers and AI / Agent users.
Detect and mask private & confidential content **before submitting any text or code to LLMs or AI Agents**.
All processing runs locally. No original text is uploaded to the cloud, and there is no background network activity.

## 快速上手 | Quick Start

1. 从 [GitHub Releases](https://github.com/InpGuard/InpGuard/releases/latest) 下载 `InpGuard_v1.0.0_Windows.zip`，解压后双击 `InpGuard.exe`
2. 把要发给 AI 的文本粘贴到左侧输入框
3. 右侧实时显示脱敏结果，确认后点「复制结果」，再粘贴到大模型 / Agent 对话框

## 脱敏示例 | Example

> 以下号码、邮箱、密钥均为虚构演示数据，不对应真实个人或账号。

**原始文本：**
```
联系人：张伟，手机 13812345678，身份证 110101199003077758，
邮箱 zhangwei@example.com，备用邮箱 zhang.wei_2026@test.org，
API Key sk-ABCdef1234567890abcdef1234567890XYZ，
访问令牌 Ak_9x-Zp_2026abcdEfghIjklMnopQrstuv，
项目代号：极光计划，内部资料请勿外发。
```

**脱敏结果：**

```
联系人：张伟，手机 [手机号]，身份证 [身份证]，
邮箱 [邮箱]，备用邮箱 [邮箱]，
API Key [密钥]，访问令牌 [密钥]，
项目代号：[敏感词]，内部资料请勿外发。
```
**脱敏结果：**
联系人：张伟，手机 [手机号]，身份证 [身份证]，
邮箱 [邮箱]，备用邮箱 [邮箱]，
API Key [密钥]，访问令牌 [密钥]，
项目代号：[敏感词]，内部资料请勿外发。


## 核心定位 | Core Positioning

### 中文

- **不是企业重型 DLP**
- **不是云端风控审核**
- **专为个人 AI 输入场景设计的前置防护工具**

针对 AI 使用中的常见痛点：粘贴即泄密、无意识泄密、代码与密钥泄密、工作资料外泄。

### English

- Not an enterprise DLP
- Not a cloud security gateway
- A personal pre-protection tool for daily AI usage

Addresses the common AI security pain points: accidental leakage of keys, ID numbers, phone numbers, and internal project data.

## 功能亮点 | Key Features

### 中文

- 文本一键脱敏：手机号 / 身份证号 / 邮箱 / API 密钥（可单独开关）
- 支持自定义敏感词、项目代号、内部标识
- 实时预览脱敏结果，一键复制干净内容
- 完全离线运行，规则与文本均保存在本地
- 粘贴到 ChatGPT、Kimi、通义千问或各类自定义 Agent 之前，可先在本机脱敏

### English

- Auto mask: phone number, ID card, email, API key (each rule toggleable)
- Custom sensitive keywords, project codenames, internal identifiers
- Real-time preview and one-click copy of the sanitized text
- Runs fully offline; rules and text stay local
- Sanitize locally before pasting into ChatGPT, Kimi, Qwen, or any custom Agent

### 内置规则 | Built-in Rules

| 规则 | 占位符 |
|---|---|
| 中国大陆手机号 | `[手机号]` |
| 18 位身份证号 | `[身份证]` |
| 邮箱地址 | `[邮箱]` |
| 长串密钥 / API Key | `[密钥]` |
| 自定义敏感关键词 | `[敏感词]` |

## 优势 | Advantages

- ✅ **纯本地**：不联网、不上传原文，无后台剪贴板监听
- ✅ **中文原生适配**：针对手机号、身份证号等中文敏感信息优化
- ✅ **轻量化 GUI**：无需代码基础，开箱即用
- ✅ **面向 AI 投喂场景**：专注把文本粘贴进大模型 / Agent 之前的前置脱敏

## 版本规划 | Version Plan

### 免费基础版（当前已实现）

- 基础敏感规则识别（手机号 / 身份证 / 邮箱 / 密钥）
- 单段文本快速脱敏
- 自定义关键词屏蔽
- 规则本地 JSON 持久化

### 专业付费版（后续规划）

- 批量文本 / 文档扫描
- 规则组导入导出
- 脱敏报告导出
- 批量图片 / 截图脱敏（规划中，当前版本不含 OCR）

### Version Plan

- **Free Edition:** basic text sanitization + custom rules
- **Pro Edition (planned):** batch document scan, rule import/export, report export, batch image processing

## 适用人群 | Target Users

- 独立开发者
- AI Agent 研究者
- 经常粘贴代码、工作资料进 AI 的用户
- 需要隐私隔离的个人用户

## 安全声明 | Disclaimer

### 中文

本工具为**辅助隐私筛查工具**，不保证 100% 覆盖敏感内容，不构成企业级安全合规方案。重要机密请人工二次确认。

### English

This is an assistive privacy screening tool. It does not guarantee full coverage of sensitive content and is not an enterprise-level compliance solution. Please review important confidential information manually.

## 下载 | Download

Release：[GitHub Releases](https://github.com/InpGuard/InpGuard/releases/latest)

## 开源协议 | License

本项目基于 **[MIT 许可证](LICENSE)** 开源，允许自由使用、修改与再分发。
请在遵守许可证的前提下使用，不得将本程序用于捆绑搭售、恶意篡改后分发等用途。

