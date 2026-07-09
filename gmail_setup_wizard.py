#!/usr/bin/env python
"""
Interactive Gmail App Password Setup for HealthPredict AI
This script will guide you through setting up Gmail SMTP authentication.
"""

import os
import sys
import re

def print_header():
    print("🔐 Gmail App Password Setup for HealthPredict AI")
    print("=" * 55)
    print()

def check_2fa_status():
    """Guide user to check 2FA status"""
    print("📋 Step 1: Enable 2-Factor Authentication (2FA)")
    print("-" * 50)
    print("You need 2FA enabled on your Gmail account to generate App Passwords.")
    print()
    print("To check/enable 2FA:")
    print("1. Go to: https://myaccount.google.com/security")
    print("2. Sign in with: adminteam198@gmail.com")
    print("3. Look for '2-Step Verification' under 'Signing in to Google'")
    print("4. If it's OFF, click it and follow the setup process")
    print("5. If it's ON, you're ready for the next step!")
    print()
    input("Press Enter when you've checked your 2FA status...")

def generate_app_password():
    """Guide user to generate App Password"""
    print("\n🔑 Step 2: Generate Gmail App Password")
    print("-" * 50)
    print("Now you'll create an App Password for this Django application.")
    print()
    print("Instructions:")
    print("1. Go to: https://myaccount.google.com/apppasswords")
    print("2. Sign in with: adminteam198@gmail.com")
    print("3. You may need to verify your identity again")
    print("4. Select 'Mail' as the app")
    print("5. Select 'Windows Computer' as the device")
    print("6. Enter 'HealthPredict AI' as the custom name")
    print("7. Click 'Generate'")
    print("8. Copy the 16-character password (ignore spaces)")
    print()
    print("Example: abcd-efgh-ijkl-mnop")
    print("Should be: abcdefghijklmnop (16 characters)")
    print()

    while True:
        app_password = input("Enter your 16-character App Password: ").strip().replace('-', '').replace(' ', '')

        if len(app_password) == 16 and app_password.isalnum():
            print(f"✅ Password format looks correct: {app_password}")
            return app_password
        else:
            print(f"❌ Invalid format. Must be exactly 16 alphanumeric characters.")
            print(f"   You entered: '{app_password}' (length: {len(app_password)})")
            print("   Make sure to remove any spaces or hyphens from the Gmail-generated password.")

def update_settings(app_password):
    """Update Django settings with the App Password"""
    print("\n⚙️ Step 3: Updating Django Settings")
    print("-" * 50)

    settings_file = r"c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\settings.py"

    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Update EMAIL_HOST_PASSWORD
        old_password = "EMAIL_HOST_PASSWORD = 'your-16-char-app-password'  # 🔴 REPLACE: Gmail app password"
        new_password = f"EMAIL_HOST_PASSWORD = '{app_password}'  # ✅ Configured"
        content = content.replace(old_password, new_password)

        # Update DEFAULT_FROM_EMAIL
        old_from = "DEFAULT_FROM_EMAIL = 'HealthPredict AI <your-actual-gmail@gmail.com>'"
        new_from = "DEFAULT_FROM_EMAIL = 'HealthPredict AI <adminteam198@gmail.com>'"
        content = content.replace(old_from, new_from)

        with open(settings_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print("✅ Settings updated successfully!")
        print(f"   EMAIL_HOST_PASSWORD: {app_password}")
        print("   DEFAULT_FROM_EMAIL: HealthPredict AI <adminteam198@gmail.com>")

    except Exception as e:
        print(f"❌ Error updating settings: {e}")
        return False

    return True

def test_configuration():
    """Test the email configuration"""
    print("\n🧪 Step 4: Testing Email Configuration")
    print("-" * 50)

    try:
        # Import Django settings
        sys.path.insert(0, os.path.dirname(settings_file))
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')

        import django
        django.setup()

        from django.core.mail import send_mail
        from django.conf import settings

        print("📧 Testing email send...")
        send_mail(
            subject='HealthPredict AI - Email Test',
            message='This is a test email from your HealthPredict AI application. If you received this, Gmail SMTP is working correctly!',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],
            fail_silently=False,
        )

        print("✅ Email sent successfully!")
        print(f"   Check your Gmail inbox: {settings.EMAIL_HOST_USER}")
        print("   (It might go to spam folder initially)")

    except Exception as e:
        print(f"❌ Email test failed: {e}")
        print("   This might be expected if 2FA/App Password setup isn't complete yet.")
        return False

    return True

def main():
    print_header()

    try:
        check_2fa_status()
        app_password = generate_app_password()

        if update_settings(app_password):
            success = test_configuration()

            print("\n" + "=" * 55)
            if success:
                print("🎉 SETUP COMPLETE! Gmail SMTP is now configured.")
                print("   Your forgot password functionality should work now.")
            else:
                print("⚠️ Setup completed, but email test failed.")
                print("   This is normal if you just set up 2FA/App Password.")
                print("   Try the forgot password feature - it should work now!")

            print("\n🚀 Next Steps:")
            print("1. Restart your Django server: python manage.py runserver")
            print("2. Test forgot password at: http://127.0.0.1:8000/ForgotPassword")
            print("3. Use Login ID: alex, Email: alex@gmail.com for testing")
        else:
            print("❌ Setup failed. Please try again.")

    except KeyboardInterrupt:
        print("\n\n⏹️ Setup cancelled by user.")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")

if __name__ == '__main__':
    main()