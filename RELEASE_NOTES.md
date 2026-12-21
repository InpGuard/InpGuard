# Release Notes

## v1.0.0 — 2026-12-21 · 首个公开版本 · First Public Release

面向 AI 投喂场景的本地前置脱敏工具。纯本地离线运行，不上传原文。
A local-first text redaction tool for AI workflows. Runs fully offline; no original text is uploaded.

### 功能 · Added

- 实时脱敏：左侧粘贴原文，右侧即时展示脱敏结果
  Real-time redaction: paste raw text on the left, masked result on the right
- 内置可开关正则规则：
  Toggleable built-in regex rules:
  - 中国大陆手机号 → `[手机号]` · Chinese mainland phone number
  - 18 位身份证号 → `[身份证]` · 18-digit ID card
  - 邮箱地址 → `[邮箱]` · Email address
  - 长串密钥 / API Key → `[密钥]` · Long secret / API key
- 自定义敏感关键词：增 / 删 / 改，规则保存到本地 JSON，下次自动加载
  Custom sensitive keywords: add / edit / delete, persisted to local JSON and auto-loaded
- 规则单独开关，可启用 / 关闭某一类内置规则
  Per-rule toggle for each built-in rule
- 一键复制、清空；内置「关于」页与免责声明
  One-click copy / clear; about dialog with disclaimer
- PyInstaller 单文件 Windows 构建（`--onefile --windowed --noconsole`）
  Single-file Windows build via PyInstaller

### 隐私 · Privacy

- 全程本地运行，无网络请求，无后台剪贴板监听
  Runs fully offline; no network requests, no background clipboard monitoring
- 所有规则与文本均保存在本机
  All rules and text remain local

### 已知限制 · Known Limitations

- 辅助筛查工具，不保证 100% 检出全部敏感内容，重要机密请人工二次确认
  Assistive screening only; full coverage is not guaranteed. Review important confidential information manually
- 密钥按长度识别（32 位以上连续字母数字 / `_` / `-`），长英文串可能被误判
  Secret detection is length-based; long English strings may be masked by mistake
- 基础版不含图片 OCR 与批量文档扫描（后续版本规划）
  Basic version does not include image OCR or batch document scanning (planned for later releases)
- 预编译包面向 Windows；macOS / Linux 可从源码运行
  Prebuilt package targets Windows; macOS / Linux can run from source

### 下载 · Download

- `InpGuard_v1.0.0_Windows.zip`（单文件 exe，Windows 运行）
  Single-file exe for Windows

### 协议 · License

- 基于 MIT 许可证开源 · Released under the MIT License
