# 🤖 Kita AI — Discord Bot with AI Memory

Kita AI is a Discord bot that integrates an AI model (Gemini / ChatGPT-style) to provide conversational responses, with support for **multiple chats per user** and **persistent local memory**.

The goal of this project is to explore how conversational AI can maintain **contextual memory** across different chats while keeping user data isolated and private.

---

## ✨ Features

- 🧠 AI-powered responses using Gemini API
- 💬 Slash commands and prefix commands support
- 👤 User-specific memory (each user has isolated data)
- 🗂️ Multiple chats per user, each with its own context
- 📝 Local persistent memory (CSV-based, simple and transparent)
- 🔍 Chat listing and chat renaming (WIP)
- ⚙️ Modular and scalable architecture

---

## 🏗️ Project Structure

```text
Kita_AI/
├── Kita_AI.py              # Bot entry point
│
├── commands/               # Discord commands
│   ├── ask_commands.py
│   └── chat_commands.py
│
├── events/                 # Discord events
│   ├── basic_events.py
│   └── message_events.py
│
├── ai/                     # AI integration
│   └── gemini_client.py
│
├── memory/                 # Memory system
│   ├── memory_manager.py
│   ├── storage/            # CSV / persistence layer
│   └── models/             # Chat / message models
│
├── data/                   # Persistent data (ignored by git)
│   └── memory/
│
├── .env
├── .env.example
└── .gitignore
