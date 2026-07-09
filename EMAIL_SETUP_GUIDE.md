# � URGENT: Fix Gmail Authentication Error

## ❌ Current Error
```
Failed to send email: (535, b'5.7.8 Username and Password not accepted.
For more information, go to https://support.google.com/mail/?p=BadCredentials
```

## 🔧 IMMEDIATE SOLUTION

### Step 1: Enable Gmail 2-Factor Authentication (2FA)
1. Go to https://myaccount.google.com/
2. Click **Security** in the left sidebar
3. Under "Signing in to Google", click **2-Step Verification**
4. Follow the steps to enable 2FA

### Step 2: Generate Gmail App Password
1. Go to https://myaccount.google.com/apppasswords
2. Sign in with your Gmail account
3. Select **Mail** as the app
4. Select **Other (custom name)** as the device
5. Enter **"HealthPredict AI"** as the custom name
6. Click **Generate**
7. **COPY the 16-character password** (ignore spaces)

### Step 3: Update Django Settings
Edit `Personalized_Predictive_Healthcare_Using_ML _Generative_AI/settings.py`:

```python
# REPLACE THESE LINES WITH YOUR REAL GMAIL CREDENTIALS:
EMAIL_HOST_USER = 'adminteam198@gmail.com'        # Your actual Gmail address
EMAIL_HOST_PASSWORD = 'lieummpidxrbpspi'          # The 16-char app password
DEFAULT_FROM_EMAIL = 'HealthPredict AI <adminteam198@gmail.com>'  # Your Gmail
```

**Example:**
```python
EMAIL_HOST_USER = 'adminteam198@gmail.com'
EMAIL_HOST_PASSWORD = 'lieummpidxrbpspi'
DEFAULT_FROM_EMAIL = 'HealthPredict AI <adminteam198@gmail.com>'
```

### Step 4: Test the Configuration
Run this test command:

```bash
cd "c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy"
python manage.py shell -c "
from django.core.mail import send_mail
from django.conf import settings

# Test email
result = send_mail(
    'Test Email',
    'This is a test email from HealthPredict AI.',
    settings.DEFAULT_FROM_EMAIL,
    ['adminteam198@gmail.com'],  # Replace with your test email
    fail_silently=False
)
print('Email sent successfully:', result)
"
```

## 🔍 Common Issues & Solutions

### Issue 1: "Username and Password not accepted"
**Solution:** Use Gmail App Password instead of regular password

### Issue 2: "Application-specific password required"
**Solution:** Enable 2FA and generate App Password

### Issue 3: "Less secure app blocked"
**Solution:** Use App Password (not regular password)

### Issue 4: Still not working?
1. Check if 2FA is enabled
2. Verify App Password is exactly 16 characters
3. Try generating a new App Password
4. Check Gmail security settings

## 🧪 Test Users Available
- **alex** / alex@gmail.com
- **datapoint** / datapoint@gmail.com
- **dummy** / dummy@gmail.com

## 📧 Expected Email Content
```
Subject: Your Password Recovery - HealthPredict AI

Hello [User Name],

Your login credentials are:
Username: [loginid]
Password: [password]

Please keep this information secure and do not share it with anyone.

Best regards,
HealthPredict AI Team
```

## ✅ Success Indicators
- No authentication errors
- Email appears in recipient's inbox
- Password recovery works for all test users

**Once configured, the forgot password feature will work perfectly!** 🎉</content>
<parameter name="filePath">c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\EMAIL_SETUP_GUIDE.md