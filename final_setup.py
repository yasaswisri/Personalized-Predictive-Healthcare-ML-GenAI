#!/usr/bin/env python
"""
FINAL Gmail Setup - Just enter your App Password!
"""

import sys
import os

def update_password(app_password):
    """Update the settings with the app password"""
    settings_file = r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\settings.py'

    try:
        with open(settings_file, 'r', encoding='utf-8') as f:
            content = f.read()

        # Update password
        content = content.replace(
            "EMAIL_HOST_PASSWORD = 'your-16-char-app-password'  # 🔴 REPLACE: Gmail app password",
            f"EMAIL_HOST_PASSWORD = '{app_password}'  # ✅ Configured"
        )

        # Update from email
        content = content.replace(
            "DEFAULT_FROM_EMAIL = 'HealthPredict AI <your-actual-gmail@gmail.com>'  # 🔴 REPLACE: Your Gmail address",
            "DEFAULT_FROM_EMAIL = 'HealthPredict AI <adminteam198@gmail.com>'  # ✅ Configured"
        )

        with open(settings_file, 'w', encoding='utf-8') as f:
            f.write(content)

        print("✅ Settings updated!")
        return True

    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_email():
    """Test the email configuration"""
    try:
        import django
        sys.path.append(r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy')
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')
        django.setup()

        from django.core.mail import send_mail
        from django.conf import settings

        result = send_mail(
            subject='HealthPredict AI - Setup Complete!',
            message='''SUCCESS! Your Gmail is configured correctly.

The forgot password feature now works!

Test it at: http://127.0.0.1:8000/ForgotPassword/

Use test user: alex / alex@gmail.com

Best regards,
HealthPredict AI Team''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=['adminteam198@gmail.com'],
            fail_silently=False
        )

        if result == 1:
            print("✅ SUCCESS: Test email sent to adminteam198@gmail.com!")
            print("🎉 SETUP COMPLETE! Check your Gmail inbox.")
            return True
        else:
            print("❌ Email failed")
            return False

    except Exception as e:
        print(f"❌ Test failed: {e}")
        return False

if __name__ == "__main__":
    print("🔧 FINAL Gmail Setup for HealthPredict AI")
    print("=" * 50)
    print()
    print("✅ Gmail address: adminteam198@gmail.com (already set)")
    print()

    if len(sys.argv) != 2:
        print("❌ Usage: python final_setup.py YOUR_16_CHAR_APP_PASSWORD")
        print()
        print("Example: python final_setup.py abcd1234efgh5678")
        print()
        print("Need App Password?")
        print("1. Go to: https://myaccount.google.com/apppasswords")
        print("2. Generate for 'HealthPredict AI'")
        print("3. Copy the 16-character code")
        sys.exit(1)

    app_password = sys.argv[1].replace('-', '').replace(' ', '')  # Remove dashes/spaces

    if len(app_password) != 16:
        print(f"❌ App Password must be exactly 16 characters. You entered {len(app_password)} characters.")
        sys.exit(1)

    print(f"✅ App Password: {'*' * 16} (accepted)")

    if update_password(app_password):
        print()
        if test_email():
            print()
            print("🚀 READY TO TEST:")
            print("1. Run: python manage.py runserver")
            print("2. Go to: http://127.0.0.1:8000/ForgotPassword/")
            print("3. Enter: alex / alex@gmail.com")
            print("4. Check Gmail for password!")
        else:
            print("❌ Email test failed. Check your App Password.")
    else:
        print("❌ Settings update failed.")