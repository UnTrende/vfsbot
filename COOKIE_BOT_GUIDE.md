# 🍪 VFS Cookie Bot - PERFECT for New Account!

## ✨ How It Works:

1. **You login ONCE** with new account
2. **Cookies saved** to file (`vfs_cookies.pkl`)
3. **Bot reuses cookies** forever
4. **Deploy ANYWHERE** - copy cookie file to any server!

---

## 🚀 First Time Setup (After Creating New Account)

### Step 1: Run the bot

```bash
cd /Users/apple/Desktop/bot
python3 vfs_cookie_bot.py
```

### Step 2: Login manually

- Browser opens to VFS login page
- Login with your **NEW account**
- Navigate to appointment booking page
- Come back and press Enter

### Step 3: Done!

Cookies saved automatically! ✅

---

## 📦 Cookies Saved To:

- `vfs_cookies.pkl` - Binary file (for bot to use)
- `vfs_cookies.json` - Text file (human-readable, for backup)

---

## ☁️ Deploy to Cloud Server

### Copy Files to Server:

```bash
# Copy these files to your server:
1. vfs_cookie_bot.py
2. config_vfs.py
3. vfs_cookies.pkl  ← YOUR LOGIN SESSION!
4. requirements_vfs.txt
5. .env
```

### On Server:

```bash
# Install dependencies
pip3 install -r requirements_vfs.txt

# Run bot
python3 vfs_cookie_bot.py
```

**Bot will use your saved cookies - NO login needed on server!** 🎉

---

## ⚙️ Safe Settings (Updated!)

Your `.env` now has:
```
CHECK_INTERVAL_MINUTES=60
```

**60 minutes = VERY SAFE**
- VFS won't detect automation
- Won't block your account
- Still checks every hour (24 times/day)

---

## 🔄 When Cookies Expire

VFS cookies can last **days or weeks**, but if they expire:

1. Bot will alert: "Session expired"
2. Restart bot: `python3 vfs_cookie_bot.py`
3. Login manually again
4. New cookies saved automatically

---

## 💡 Recommended Workflow

**Today:** 
- Create new VFS account
- Wait 24 hours (old account unblocks)

**Tomorrow:**
- Run `python3 vfs_cookie_bot.py`
- Login with NEW account
- Cookies saved
- Bot monitors with 60-min intervals

**Deploy to cloud:**
- Upload bot + cookies to server
- Runs 24/7 
- Telegram alerts you

---

## 🎯 Why This is Perfect:

✅ **One-time login** - manual, safe  
✅ **Portable cookies** - deploy anywhere  
✅ **60-min intervals** - won't get blocked  
✅ **Telegram alerts** - instant notifications  
✅ **Works while you sleep** - 24/7 monitoring  

---

## 📝 Ready to Use!

**After you create new account, just run:**

```bash
python3 vfs_cookie_bot.py
```

**That's it! 🚀**
