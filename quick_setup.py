#!/usr/bin/env python
"""
Quick Gmail Setup for HealthPredict AI
Usage: python quick_setup.py your-gmail@gmail.com your-app-password
"""

import sys
import os
import re

def quick_setup_gmail(gmail_address, app_password):
    print("🔧 Quick Gmail Setup for HealthPredict AI")
    print("=" * 50)

    # Validate inputs
    if not re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', gmail_address):
        print(f"❌ Invalid Gmail address: {gmail_address}")
        return False

    if len(app_password) != 16 or not re.match(r'^[a-zA-Z0-9]+$', app_password):
        print(f"❌ Invalid App Password: must be exactly 16 characters")
        return False

    print(f"✅ Gmail: {gmail_address}")
    print(f"✅ App Password: {'*' * 16}")

    # Update settings.py
    settings_file = r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\settings.py'

    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Replace the placeholder values
        content = content.replace(
            "EMAIL_HOST_USER = 'your-actual-gmail@gmail.com'  # 🔴 REPLACE: Your Gmail address",
            f"EMAIL_HOST_USER = '{gmail_address}'  # ✅ Configured"
        )

        content = content.replace(
            "EMAIL_HOST_PASSWORD = 'your-16-char-app-password'  # 🔴 REPLACE: Gmail app password",
            f"EMAIL_HOST_PASSWORD = '{app_password}'  # ✅ Configured"
        )

        content = content.replace(
            "DEFAULT_FROM_EMAIL = 'HealthPredict AI <your-actual-gmail@gmail.com>'  # 🔴 REPLACE: Your Gmail address",
            f"DEFAULT_FROM_EMAIL = 'HealthPredict AI <{gmail_address}>'  # ✅ Configured"
        )

        with open(settings_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print("✅ Settings updated successfully!")
        return True

    except Exception as e:
        print(f"❌ Error updating settings: {e}")
        return False

def test_email_configuration():
    """Test the email configuration"""
    try:
        import django
        sys.path.append(r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy')
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')
        django.setup()

        from django.core.mail import send_mail
        from django.conf import settings

        # Send test email
        result = send_mail(
            subject='HealthPredict AI - Setup Complete!',
            message='''Hello!

Your Gmail SMTP configuration is working perfectly!

The forgot password feature is now fully functional.

Test it by:
1. Visit: http://127.0.0.1:8000/ForgotPassword/
2. Enter Login ID and Email
3. User will receive password via email

Available test users:
- alex / alex@gmail.com
- datapoint / datapoint@gmail.com
- dummy / dummy@gmail.com

Best regards,
HealthPredict AI Team''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False
        )

        if result == 1:
            print("✅ SUCCESS: Test email sent!")
            print(f"   Check your Gmail: {settings.EMAIL_HOST_USER}")
            print()
            print("🎉 SETUP COMPLETE! Forgot password feature is now working.")
            return True
        else:
            print("❌ Email test failed")
            return False

    except Exception as e:
        print(f"❌ Email test failed: {e}")
        return False

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python quick_setup.py your-gmail@gmail.com your-16-char-app-password")
        print()
        print("Example: python quick_setup.py john@gmail.com abcd1234efgh5678")
        print()
        print("Need an App Password?")
        print("1. Enable 2FA: https://myaccount.google.com/security")
        print("2. Generate App Password: https://myaccount.google.com/apppasswords")
        sys.exit(1)

    gmail_address = sys.argv[1]
    app_password = sys.argv[2]

    if quick_setup_gmail(gmail_address, app_password):
        print()
        test_email_configuration()
    else:
        print("❌ Setup failed. Please check your inputs and try again.")