# 🗂️  · ·  Claude Chatbot

A small desktop chatbot built with Python and CustomTkinter, powered by Claude through the Anthropic API.


## 🍃 · · Screenshots

![screenshot1](screenshots/screenshot1.jpg)


## 🍋‍🟩  · ·  Features

- Chat bubbles for you and the bot
- Answers stream in live, word by word
- Remembers the conversation so you can ask follow-up questions
- The window stays responsive while the bot is answering
- Press Enter to send
- 🧹 button to clear the chat and start over

## 🧃 · ·  Requirements

- An Anthropic API key ([get one here](https://console.anthropic.com/))
- Python 3.8+ (only if you run it from source)

## 📦 · ·  Download

Grab the latest version from the [Releases page](https://github.com/Gemmiee/claude-chatbot/releases/latest), no Python needed!

- **Windows**: download `Chatbot-windows.exe` and double-click it.
  If Windows shows "Windows protected your PC", click **More info → Run anyway** (the app just isn't signed).
- **Debian Linux**: download the `.deb` file and double-click it, then click **Install**.
  The app shows up in your menu as **Chatbot**. To remove it later: `sudo apt remove chatbot`
- **Other Linux**: download `Chatbot-linux`, then make it runnable and start it:
  ```bash
  chmod +x Chatbot-linux
  ./Chatbot-linux
  ```

**The app needs your API key.** Save it once so the app finds it every time you open it:

- **Windows** (Command Prompt or PowerShell), then reopen the app:
  ```
  setx ANTHROPIC_API_KEY "your-key-here"
  ```
- **Linux**: add this line to the end of `~/.profile`, then log out and back in:
  ```bash
  export ANTHROPIC_API_KEY="your-key-here"
  ```

## 📗 · ·  Run from source

1. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

2. Set your API key as an environment variable:

   ```bash
   # Linux / macOS
   export ANTHROPIC_API_KEY="your-key-here"

   # Windows (PowerShell)
   $env:ANTHROPIC_API_KEY="your-key-here"
   ```

3. Run the app:

   ```bash
   python claude_chatbot.py
   ```

## ♻️ · ·  Customizing

At the top of `claude_chatbot.py` you can change:

- `MODEL`: which Claude model to use
- `SYSTEM`: the bot's personality and instructions

## 💚 · ·  Built with

- 🐍 Python
- 🎨 [CustomTkinter](https://github.com/TomSchimansky/CustomTkinter) for the interface
- 🧼 [Anthropic Python SDK](https://github.com/anthropics/anthropic-sdk-python)
