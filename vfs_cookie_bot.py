#!/usr/bin/env python3
"""
VFS Cookie Bot - Portable Session Management
---------------------------------------------
Login once → Save cookies → Deploy anywhere with same cookies
"""

import time
import random
import json
import pickle
from datetime import datetime
from pathlib import Path
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.chrome.options import Options
import undetected_chromedriver as uc
import requests
from config_vfs import ConfigVFS

class VFSCookieBot:
    """VFS bot with portable cookie management"""
    
    def __init__(self):
        self.config = ConfigVFS()
        self.driver = None
        self.check_count = 0
        
        # Cookie file location (portable!)
        self.cookie_file = "/Users/apple/Desktop/bot/vfs_cookies.pkl"
        
    def setup_driver(self):
        """Setup Chrome browser"""
        print("🔧 Setting up browser...")
        
        options = uc.ChromeOptions()
        options.add_argument('--disable-blink-features=AutomationControlled')
        options.add_argument('--start-maximized')
        
        if self.config.HEADLESS:
            options.add_argument('--headless=new')
        
        self.driver = uc.Chrome(options=options, use_subprocess=True)
        self.driver.implicitly_wait(10)
        print("✅ Browser ready!")
        
    def save_cookies(self):
        """Save cookies to file"""
        try:
            cookies = self.driver.get_cookies()
            with open(self.cookie_file, 'wb') as f:
                pickle.dump(cookies, f)
            
            # Also save as JSON for easy viewing/transfer
            with open(self.cookie_file.replace('.pkl', '.json'), 'w') as f:
                json.dump(cookies, f, indent=2)
            
            print(f"✅ Cookies saved to:")
            print(f"   📁 {self.cookie_file}")
            print(f"   📁 {self.cookie_file.replace('.pkl', '.json')}")
            return True
        except Exception as e:
            print(f"❌ Error saving cookies: {e}")
            return False
    
    def load_cookies(self):
        """Load cookies from file"""
        try:
            if not Path(self.cookie_file).exists():
                print("📝 No saved cookies found")
                return False
            
            # First navigate to VFS domain (required to set cookies)
            self.driver.get("https://visa.vfsglobal.com")
            time.sleep(2)
            
            # Load and add cookies
            with open(self.cookie_file, 'rb') as f:
                cookies = pickle.load(f)
            
            for cookie in cookies:
                try:
                    self.driver.add_cookie(cookie)
                except Exception as e:
                    # Some cookies might fail, that's ok
                    pass
            
            print("✅ Cookies loaded successfully!")
            return True
        except Exception as e:
            print(f"❌ Error loading cookies: {e}")
            return False
    
    def is_logged_in(self):
        """Check if session is valid"""
        try:
            self.driver.get(self.config.VFS_BOOKING_URL)
            time.sleep(3)
            
            current_url = self.driver.current_url
            
            # If redirected to login page, not logged in
            if "login" in current_url.lower():
                return False
            
            # If we're on appointment/booking page, logged in!
            if "appointment" in current_url.lower() or "application" in current_url.lower():
                return True
            
            return False
        except:
            return False
    
    def manual_login_and_save(self):
        """User logs in manually, then we save cookies"""
        print("\n" + "="*60)
        print("🔐 COOKIE SETUP - ONE TIME ONLY!")
        print("="*60)
        print("\n📋 Instructions:\n")
        print("1. Browser will open to VFS login page")
        print("2. Login with your NEW account")
        print("3. Navigate to the appointment booking page")
        print("4. Come back here and press Enter")
        print("\n💾 Cookies will be saved to a file")
        print("   You can copy this file to ANY server!")
        print("="*60)
        
        # Open VFS login page
        self.driver.get("https://visa.vfsglobal.com/are/en/prt/login")
        
        input("\n👆 Press ENTER after you've logged in and are on booking page...")
        
        # Verify login
        if self.is_logged_in():
            print("\n✅ Great! You're logged in!")
            
            # Save cookies
            if self.save_cookies():
                print("\n🎉 SUCCESS! Cookies saved!")
                print("\n📦 TO DEPLOY ON CLOUD SERVER:")
                print(f"   1. Copy this file: {self.cookie_file}")
                print(f"   2. Upload to your server")
                print(f"   3. Update COOKIE_FILE path in server's vfs_cookie_bot.py")
                print(f"   4. Run bot on server - it will use your saved session!")
                return True
            else:
                print("\n❌ Failed to save cookies")
                return False
        else:
            print("\n⚠️  Not logged in. Please try again.")
            return False
    
    def send_telegram(self, message):
        """Send Telegram alert"""
        try:
            url = f'https://api.telegram.org/bot{self.config.BOT_TOKEN}/sendMessage'
            data = {'chat_id': self.config.CHAT_ID, 'text': message, 'parse_mode': 'HTML'}
            requests.post(url, data=data, timeout=10)
            print("✓ Telegram sent")
        except:
            pass
    
    def check_slots(self):
        """Check for availability by interacting with dropdown (no page refresh!)"""
        self.check_count += 1
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        print(f"\n{'='*60}")
        print(f"🔍 Check #{self.check_count} - {timestamp}")
        print(f"{'='*60}")
        
        try:
            # Check if session expired
            if "login" in self.driver.current_url.lower():
                print("⚠️  Session expired!")
                self.send_telegram("⚠️ VFS session expired. Cookies need refresh.")
                return "expired"
            
            # Instead of refreshing, interact with dropdown to trigger slot check
            # This mimics human behavior and avoids detection!
            try:
                # Find the center dropdown
                center_dropdown = self.driver.find_element(By.XPATH, 
                    "//select[contains(@formcontrolname, 'center') or contains(@class, 'center')]")
                
                # Get current value
                from selenium.webdriver.support.ui import Select
                select = Select(center_dropdown)
                current_value = select.first_selected_option.get_attribute('value')
                
                # Get all options
                options = [opt.get_attribute('value') for opt in select.options if opt.get_attribute('value')]
                
                if len(options) > 1:
                    # Change to different center (temporarily)
                    alternate = [opt for opt in options if opt != current_value][0]
                    
                    print(f"🔄 Changing center (human-like action)...")
                    select.select_by_value(alternate)
                    time.sleep(random.uniform(2, 4))
                    
                    # Change back to original
                    select.select_by_value(current_value)
                    time.sleep(random.uniform(3, 5))
                    print("✓ Center toggled (triggers slot check without refresh)")
                else:
                    # If only one option, just re-select it
                    select.select_by_value(current_value)
                    time.sleep(random.uniform(3, 5))
                    print("✓ Center reselected (triggers slot check)")
                    
            except Exception as e:
                # If dropdown interaction fails, fall back to gentle scroll
                # (also triggers dynamic content loading without full refresh)
                print(f"⚠️  Dropdown not found, using scroll method...")
                self.driver.execute_script("window.scrollBy(0, 200)")
                time.sleep(1)
                self.driver.execute_script("window.scrollBy(0, -200)")
                time.sleep(random.uniform(2, 4))
            
            # Now check the page
            page_source = self.driver.page_source
            
            if self.config.NO_SLOTS_MESSAGE in page_source:
                print("○ No slots available")
                return False
            else:
                print("🎉 SLOT DETECTED!")
                
                message = (
                    f"🚨 <b>VFS APPOINTMENT AVAILABLE!</b>\n\n"
                    f"Portugal Visa - Dubai\n"
                    f"⏰ {timestamp}\n\n"
                    f"🔗 {self.config.VFS_BOOKING_URL}\n\n"
                    f"⚡ BOOK NOW!"
                )
                self.send_telegram(message)
                
                # Screenshot
                screenshot = f"/Users/apple/Desktop/bot/slot_{int(time.time())}.png"
                self.driver.save_screenshot(screenshot)
                print(f"📸 Screenshot: {screenshot}")
                
                return True
                
        except Exception as e:
            print(f"❌ Error: {e}")
            return False
    
    def run(self):
        """Main bot loop"""
        print("="*60)
        print("🍪 VFS COOKIE BOT - PORTABLE SESSION")
        print("="*60)
        print(f"📁 Cookie file: {self.cookie_file}")
        print(f"📍 Monitoring: Portugal Visa - Dubai")
        print(f"⏱️  Interval: {self.config.CHECK_INTERVAL_MINUTES} min")
        print("="*60)
        
        try:
            self.setup_driver()
            
            # Try to load existing cookies
            print("\n🔍 Checking for saved cookies...")
            
            if self.load_cookies():
                print("✅ Found saved cookies! Verifying...")
                
                if self.is_logged_in():
                    print("✅ Session is valid! No login needed!")
                    self.send_telegram(
                        f"✅ <b>VFS Bot Started!</b>\n\n"
                        f"Using saved cookies\n"
                        f"Monitoring: Portugal - Dubai\n"
                        f"Interval: {self.config.CHECK_INTERVAL_MINUTES} min"
                    )
                else:
                    print("⚠️  Saved cookies expired. Need new login.")
                    if not self.manual_login_and_save():
                        print("\n❌ Setup failed")
                        return
                    
                    self.send_telegram(
                        f"✅ <b>VFS Bot Setup Complete!</b>\n\n"
                        f"New cookies saved\n"
                        f"Monitoring: Portugal - Dubai\n"
                        f"Interval: {self.config.CHECK_INTERVAL_MINUTES} min"
                    )
            else:
                # No cookies, need first-time setup
                print("📝 No cookies found. First-time setup...")
                
                if not self.manual_login_and_save():
                    print("\n❌ Setup failed")
                    return
                
                self.send_telegram(
                    f"✅ <b>VFS Bot Setup!</b>\n\n"
                    f"Cookies saved successfully\n"
                    f"Monitoring: Portugal - Dubai\n"
                    f"Interval: {self.config.CHECK_INTERVAL_MINUTES} min"
                )
            
            print("\n✅ Bot monitoring! Press Ctrl+C to stop.\n")
            
            # Monitor loop
            while True:
                result = self.check_slots()
                
                if result == "expired":
                    print("\n⚠️  Session expired. Please restart and login again.")
                    break
                
                if result == True:
                    print("\n🎉 SLOT FOUND! Check Telegram!")
                    print("Bot continues monitoring...")
                
                # Safe random delay
                delay = self.config.CHECK_INTERVAL_MINUTES + random.uniform(-3, 3)
                delay = max(delay, 30)  # Minimum 30 minutes to avoid blocks!
                
                print(f"\n⏳ Next check in {delay:.1f} minutes...")
                time.sleep(delay * 60)
                
        except KeyboardInterrupt:
            print("\n\n⏹️  Stopped by user")
            self.send_telegram("⏹️ VFS Bot stopped")
        except Exception as e:
            print(f"\n❌ Fatal error: {e}")
            self.send_telegram(f"❌ Bot crashed: {e}")
        finally:
            if self.driver:
                print("\n🔒 Closing browser...")
                print(f"💾 Cookies saved at: {self.cookie_file}")
                self.driver.quit()

if __name__ == "__main__":
    bot = VFSCookieBot()
    bot.run()
