# 📧 STEP-BY-STEP: Get Gmail App Password (Very Easy!)

## 🚨 IMPORTANT: You need 2 things:
1. **Gmail Account:** adminteam198@gmail.com
2. **App Password:** 16-character code from Gmail

---

## 📱 STEP 1: Enable 2-Factor Authentication (2FA)

### Go to Gmail Security Settings:
1. Open your web browser
2. Go to: https://myaccount.google.com/security
3. Sign in with: **adminteam198@gmail.com**

### Find "2-Step Verification":
- Look for **"2-Step Verification"** or **"Two-factor authentication"**
- If it's **OFF** → Click it and turn it **ON**
- If it's already **ON** → Go to Step 2

### How to Turn ON 2FA:
1. Click **"Get started"**
2. Choose your phone number method
3. Enter your phone number
4. Google will send a code to your phone
5. Enter the code to verify
6. **✅ 2FA is now enabled!**

---

## 🔑 STEP 2: Generate App Password

### Go to App Passwords Page:
1. In the same browser, go to: https://myaccount.google.com/apppasswords
2. Sign in again with: **adminteam198@gmail.com** (if asked)

### Create App Password:
1. Under **"Select app"** → Choose **"Mail"**
2. Under **"Select device"** → Choose **"Other (custom name)"**
3. In the text box, type: **HealthPredict**
4. Click **"Generate"**

### Get Your Password:
- Gmail will show you a **16-character password**
- It looks like: `lieu-mmpi-dxrb-pspi`
- **COPY this password** (don't close the page yet!)
- **SAVE it somewhere safe**

---

## ⚡ STEP 3: Run Setup Command

### Open Command Prompt/Terminal:
1. Press **Windows key + R**
2. Type **cmd** and press Enter
3. Navigate to your project folder:
   ```
   cd "c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy"
   ```

### Run the Setup Command:
Replace `YOUR_APP_PASSWORD` with the 16-character code you just got:

```
python quick_setup.py adminteam198@gmail.com YOUR_APP_PASSWORD
```

**Example:**
```
python quick_setup.py adminteam198@gmail.com lieu-mmpi-dxrb-pspi
```

---

## ✅ STEP 4: Verify It Works

After running the command, you should see:
```
✅ SUCCESS: Test email sent!
🎉 SETUP COMPLETE! Forgot password feature is now working.
```

### Test the Forgot Password:
1. Start Django server: `python manage.py runserver`
2. Go to: http://127.0.0.1:8000/ForgotPassword/
3. Enter:
   - Login ID: `alex`
   - Email: `alex@gmail.com`
4. Click submit
5. **Check Gmail** - you should receive the password!

---

## ❓ STILL CONFUSED? Here's what the App Password looks like:

```
┌─────────────────────────────────────┐
│ Your app password for HealthPredict │
│                                     │
│ lieu mmpi dxrb pspi                 │
│                                     │
│ This password will work only for   │
│ this app and device.               │
└─────────────────────────────────────┘
```

**Use:** `lieummpidxrbpspi` (remove spaces)

---

## 🚨 NEED HELP?

If you get stuck:
1. **Take a screenshot** of where you're stuck
2. **Tell me the exact error message**
3. **I can guide you through each step**

**The App Password is the key to making emails work!** 🎉</content>
<parameter name="filePath">c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\SIMPLE_GMAIL_SETUP.md