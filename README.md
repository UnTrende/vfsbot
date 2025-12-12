# 🤖 Telegram Appointment Slot Monitor Bot

A simple, free bot that monitors appointment websites and notifies you instantly via Telegram when slots become available!

## 🎯 What Does This Bot Do?

- **Monitors** any appointment website 24/7
- **Detects** when new slots become available
- **Notifies** you instantly on Telegram
- **Runs free** on cloud hosting (PythonAnywhere)

---

## 📋 Quick Start Guide (For Non-Technical Users)

### Step 1️⃣: Create Your Telegram Bot (5 minutes)

1. **Open Telegram** on your phone or computer
2. **Search for** `@BotFather` and start a chat
3. **Send** `/newbot` command
4. **Choose a name** for your bot (e.g., "My Appointment Monitor")
5. **Choose a username** (must end with 'bot', e.g., "my_appointment_bot")
6. **Copy the TOKEN** - it looks like: `123456789:ABCdefGHIjklMNOpqrsTUVwxyz`
   - ⚠️ Save this somewhere safe! You'll need it later

### Step 2️⃣: Get Your Chat ID (2 minutes)

1. **Start a chat** with your newly created bot (click the link BotFather gave you)
2. **Send** `/start` to your bot
3. **Search for** `@userinfobot` in Telegram
4. **Click Start** and it will show you a number called "Id"
5. **Copy this number** (e.g., `123456789`)
   - ⚠️ Save this too!

### Step 3️⃣: Configure the Bot (3 minutes)

1. **Find the file** called `.env.example` in this folder
2. **Make a copy** of it and rename the copy to `.env` (just `.env`, no `.example`)
3. **Open** `.env` in any text editor (Notepad, TextEdit, etc.)
4. **Fill in your information**:
   ```
   BOT_TOKEN=paste_your_token_here
   CHAT_ID=paste_your_chat_id_here
   URL_TO_MONITOR=https://the-appointment-website.com
   ```
5. **Save the file**

> **📝 Note:** For `KEYWORD_NO_SLOTS`, you need to inspect the appointment website and find what text appears when there are NO slots. Common examples:
> - "No slots available"
> - "No appointments available"
> - "Fully booked"
> - "All slots taken"

---

## 🖥️ Running the Bot Locally (Test Before Hosting)

### On Mac/Linux:

1. **Open Terminal**
2. **Navigate to the bot folder**:
   ```bash
   cd /Users/apple/Desktop/bot
   ```
3. **Install dependencies**:
   ```bash
   pip3 install -r requirements.txt
   ```
4. **Run the bot**:
   ```bash
   python3 bot.py
   ```

### On Windows:

1. **Open Command Prompt**
2. **Navigate to the bot folder**:
   ```cmd
   cd C:\Users\YourName\Desktop\bot
   ```
3. **Install dependencies**:
   ```cmd
   pip install -r requirements.txt
   ```
4. **Run the bot**:
   ```cmd
   python bot.py
   ```

You should receive a Telegram message saying "Bot Started Successfully!" ✅

---

## ☁️ Hosting the Bot 24/7 (Free on PythonAnywhere)

See the detailed **[SETUP_GUIDE.md](SETUP_GUIDE.md)** file for complete PythonAnywhere hosting instructions.

**Quick summary:**
1. Sign up at [PythonAnywhere.com](https://www.pythonanywhere.com) (free account)
2. Upload your files
3. Install dependencies
4. Set up environment variables
5. Create a scheduled task to run the bot

---

## ⚙️ Configuration Options

Edit your `.env` file to customize:

| Setting | Description | Example |
|---------|-------------|---------|
| `BOT_TOKEN` | Your bot's token from BotFather | `123456:ABCdef...` |
| `CHAT_ID` | Your Telegram user ID | `123456789` |
| `URL_TO_MONITOR` | Website to check | `https://appointments.com` |
| `CHECK_INTERVAL_MINUTES` | How often to check (minutes) | `1` |
| `KEYWORD_NO_SLOTS` | Text that appears when NO slots available | `"No slots available"` |

---

## 🆘 Troubleshooting

### Bot doesn't send messages
- ✅ Make sure you started a chat with your bot (sent `/start`)
- ✅ Check that `BOT_TOKEN` and `CHAT_ID` are correct in `.env`

### Bot says "Configuration Error"
- ✅ Make sure you created `.env` file (not `.env.example`)
- ✅ Check that all required values are filled in
- ✅ Remove any quotes around values in `.env`

### Bot doesn't detect slots
- ✅ The `KEYWORD_NO_SLOTS` might be wrong
- ✅ Visit the website manually and find the exact text that shows when no slots are available
- ✅ Update `KEYWORD_NO_SLOTS` in `.env` with that exact text

### Website blocks the bot
- Some websites block automated scripts
- Try changing `CHECK_INTERVAL_MINUTES` to `5` or higher to avoid detection

---

## 📞 Need Help?

If you get stuck, check the [SETUP_GUIDE.md](SETUP_GUIDE.md) for more detailed instructions!

---

## ⚖️ Legal Notice

This bot is for personal use only. Always respect the website's Terms of Service. Some websites prohibit automated access. Use responsibly!
# vfsbot
