# 🧠 dailybuddy — Your Local AI Agent for Mac Terminal

<p align="center">
  <img src="https://img.shields.io/badge/platform-macOS-lightgrey?logo=apple" alt="macOS">
  <img src="https://img.shields.io/badge/python-3.9%2B-blue?logo=python" alt="Python 3.9+">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="PRs Welcome">
  <img src="https://img.shields.io/badge/DeepSeek-supported-4B6BFB?logo=deepseek" alt="DeepSeek">
  <img src="https://img.shields.io/badge/OpenAI-supported-00A67E?logo=openai" alt="OpenAI">
</p>

**A tiny, bring-your-own-key AI agent that lives in your Mac's terminal.** Ask natural-language questions about weather, news, and daily facts — dailybuddy decides when to search the web or check the weather, fetches live data, and summarizes it in a friendly, readable answer. Works with **DeepSeek** (ideal for India/Asia, very cost-effective) or **OpenAI** (default for US/UK/Europe). No Python required if you download the pre-built binary. No Docker. No cloud dependencies beyond your own API key.

> Built for readers of **[Fun AI Buddy](https://funaibuddy.com)** — this is the hands-on companion to the blog post: *"One Agent, Two Brains: Build a Daily AI Assistant That Works with OpenAI or DeepSeek."*

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 🔄 **Dual LLM Provider** | Bring your own **DeepSeek** or **OpenAI** API key — works with both seamlessly |
| 🌐 **Live Web Search** | Fetches real-time news and information via DuckDuckGo (zero extra API keys) |
| ☁️ **Instant Weather** | Gets current weather for any city worldwide via wttr.in (no sign-up needed) |
| 🧠 **Function-Calling Agent** | The LLM intelligently decides when to call the search or weather tool |
| 🖥️ **Fully Local** | Runs entirely on your Mac — only LLM and tool requests leave your machine |
| 📦 **Tiny Codebase** | ~80 lines of Python — easy to read, audit, and extend |
| 🔑 **BYOK (Bring Your Own Key)** | No subscriptions, no vendor lock-in, no data shared with third parties |
| 🌍 **Geography-Aware** | Switch between DeepSeek and OpenAI based on your region, budget, or preference |

---

## 🎯 Who Is This For?

- **Busy professionals** who want a lightweight daily briefing in their terminal
- **AI tinkerers & developers** learning about LLM function-calling, tools, and agents
- **Privacy-conscious users** who prefer local tools with their own API keys
- **Students & learners** who want a concrete, minimal agent project to study and extend
- **Readers of [Fun AI Buddy](https://funaibuddy.com)** following the build-along tutorial

---

## 📥 Download (Pre-built macOS Binary)

> Zero dependencies — just download, chmod, and run. No Python, no pip, no Docker.

1. Go to the **[Releases page](https://github.com/psachdev/dailybuddy/releases)**
2. Download the `dailybuddy` binary from the latest release (universal2 — works on Apple Silicon & Intel)
3. Open **Terminal** and make it executable:
   ```bash
   cd ~/Downloads
   chmod +x dailybuddy
