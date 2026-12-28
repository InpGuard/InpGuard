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

