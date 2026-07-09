#!/usr/bin/env python
"""
Interactive Gmail SMTP Setup for HealthPredict AI
This script will help you configure Gmail SMTP settings properly.
"""

import os
import re

def setup_gmail_smtp():
    print("🔧 HealthPredict AI - Gmail SMTP Setup")
    print("=" * 50)
    print()

    print("📧 This will configure Gmail SMTP for sending password recovery emails.")
    print("   You need a Gmail account with 2-Factor Authentication enabled.")
    print()

    # Get Gmail address
    while True:
        gmail_address = input("Enter your Gmail address (e.g., john@gmail.com): ").strip()
        if re.match(r'^[a-zA-Z0-9._%+-]+@gmail\.com$', gmail_address):
            break
        print("❌ Invalid Gmail address. Please enter a valid Gmail address.")

    print()

    # Get App Password
    while True:
        app_password = input("Enter your 16-character Gmail App Password: ").strip().replace(' ', '')
        if len(app_password) == 16 and re.match(r'^[a-zA-Z0-9]+$', app_password):
            break
        print("❌ Invalid App Password. It should be exactly 16 characters (letters and numbers only).")

    print()
    print("✅ Configuration received!")
    print(f"   Gmail: {gmail_address}")
    print(f"   App Password: {'*' * 16} (hidden for security)")
    print()

    # Update settings.py
    settings_file = r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\settings.py'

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
        print(f"   File: {settings_file}")
        print()

        # Test the configuration
        print("🧪 Testing email configuration...")
        test_email_configuration(gmail_address)

    except Exception as e:
        print(f"❌ Error updating settings: {e}")

def test_email_configuration(gmail_address):
    """Test the email configuration"""
    try:
        import sys
        import django

        # Setup Django
        sys.path.append(r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI')
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')
        django.setup()

        from django.core.mail import send_mail
        from django.conf import settings

        # Send test email
        result = send_mail(
            subject='HealthPredict AI - Configuration Test',
            message='''Hello!

Your Gmail SMTP configuration is working correctly!

This means the forgot password feature will now work properly.

Test it by visiting: http://127.0.0.1:8000/ForgotPassword/

Best regards,
HealthPredict AI Team''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[gmail_address],
            fail_silently=False
        )

        if result == 1:
            print("✅ SUCCESS: Test email sent!")
            print(f"   Check your Gmail inbox: {gmail_address}")
            print()
            print("🎉 Configuration complete! The forgot password feature is now working.")
            print("   Users can now receive their passwords via email.")
        else:
            print("❌ Email test failed - unexpected result")

    except Exception as e:
        print(f"❌ Email test failed: {e}")
        print()
        print("🔧 Troubleshooting:")
        print("   1. Verify 2FA is enabled on your Gmail account")
        print("   2. Check that the App Password is correct")
        print("   3. Try generating a new App Password")
        print("   4. Check Gmail security settings")

if __name__ == "__main__":
    print("⚠️  IMPORTANT: Make sure 2-Factor Authentication is ENABLED on your Gmail account")
    print("   If not enabled, go to: https://myaccount.google.com/security")
    print()
    print("📧 Need an App Password?")
    print("   Go to: https://myaccount.google.com/apppasswords")
    print("   Generate one for 'HealthPredict AI'")
    print()

    setup_gmail_smtp()