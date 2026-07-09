#!/usr/bin/env python
"""
Quick Gmail App Password Setup
"""

def main():
    print("🔑 Gmail App Password Setup")
    print("=" * 30)
    print()
    print("Your Gmail: adminteam198@gmail.com")
    print()
    print("STEPS TO GET APP PASSWORD:")
    print("1. Go to: https://myaccount.google.com/apppasswords")
    print("2. Sign in with: adminteam198@gmail.com")
    print("3. Select 'Mail' → 'Windows Computer'")
    print("4. Name it 'HealthPredict AI'")
    print("5. Click 'Generate'")
    print("6. Copy the 16-character code (remove spaces)")
    print()
    print("Example: abcd-efgh-ijkl-mnop → abcdefghijklmnop")
    print()

    while True:
        password = input("Enter your 16-char App Password: ").strip().replace('-', '').replace(' ', '')

        if len(password) == 16 and password.isalnum():
            print(f"✅ Password format correct: {password}")

            # Update settings
            settings_file = r"c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy\Personalized_Predictive_Healthcare_Using_ML _Generative_AI\settings.py"

            with open(settings_file, 'r') as f:
                content = f.read()

            content = content.replace(
                "EMAIL_HOST_PASSWORD = 'your-16-char-app-password'  # 🔴 REPLACE: Gmail app password",
                f"EMAIL_HOST_PASSWORD = '{password}'  # ✅ Configured"
            )

            with open(settings_file, 'w') as f:
                f.write(content)

            print("✅ Settings updated!")
            print("🧪 Testing email...")

            # Test email
            import os
            import sys
            import django

            sys.path.insert(0, os.path.dirname(settings_file))
            os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')
            django.setup()

            from django.core.mail import send_mail
            from django.conf import settings

            try:
                send_mail(
                    'HealthPredict AI Test',
                    'Email configuration successful!',
                    settings.DEFAULT_FROM_EMAIL,
                    [settings.EMAIL_HOST_USER],
                    fail_silently=False
                )
                print("✅ Email sent! Check your Gmail inbox.")
                print("🎉 Setup complete! Forgot password should work now.")
                break
            except Exception as e:
                print(f"❌ Email failed: {e}")
                print("   Try generating a new App Password.")
        else:
            print(f"❌ Invalid format. Must be 16 alphanumeric chars.")
            print(f"   You entered: '{password}' (length: {len(password)})")

if __name__ == '__main__':
    main()