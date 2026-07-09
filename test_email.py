#!/usr/bin/env python
"""
Email Configuration Test Script for HealthPredict AI
Run this script to test your Gmail SMTP configuration.
"""

import os
import sys
import django

# Setup Django
sys.path.append(r'c:\Users\YASASWI\OneDrive\Desktop\Personalized_Predictive_Healthcare_Using_ML _Generative_AI(mod) - Copy')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Personalized_Predictive_Healthcare_Using_ML _Generative_AI.settings')
django.setup()

from django.core.mail import send_mail
from django.conf import settings

def test_email_configuration():
    print("🔧 Testing Gmail SMTP Configuration")
    print("=" * 50)

    # Check settings
    print("📧 Current Email Settings:")
    print(f"  Backend: {settings.EMAIL_BACKEND}")
    print(f"  Host: {settings.EMAIL_HOST}")
    print(f"  Port: {settings.EMAIL_PORT}")
    print(f"  TLS: {settings.EMAIL_USE_TLS}")
    print(f"  User: {settings.EMAIL_HOST_USER}")
    print(f"  From: {settings.DEFAULT_FROM_EMAIL}")
    print()

    # Check for placeholder values
    if 'your-' in settings.EMAIL_HOST_USER.lower():
        print("❌ ERROR: EMAIL_HOST_USER still contains placeholder text!")
        print("   Please replace with your actual Gmail address.")
        return False

    if 'your-' in settings.EMAIL_HOST_PASSWORD.lower():
        print("❌ ERROR: EMAIL_HOST_PASSWORD still contains placeholder text!")
        print("   Please replace with your 16-character Gmail app password.")
        return False

    # Test email sending
    print("📤 Testing email send...")
    try:
        result = send_mail(
            subject='HealthPredict AI - Email Test',
            message='This is a test email to verify Gmail SMTP configuration.\n\nIf you received this email, your configuration is working correctly!',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.EMAIL_HOST_USER],  # Send to yourself
            fail_silently=False
        )

        if result == 1:
            print("✅ SUCCESS: Email sent successfully!")
            print("   Check your Gmail inbox for the test email.")
            return True
        else:
            print("❌ ERROR: Email send returned unexpected result.")
            return False

    except Exception as e:
        print(f"❌ ERROR: Failed to send email: {e}")
        print()
        print("🔧 Troubleshooting Tips:")
        print("   1. Verify 2FA is enabled on your Gmail account")
        print("   2. Check that you're using an App Password (not regular password)")
        print("   3. Ensure App Password is exactly 16 characters")
        print("   4. Try generating a new App Password")
        return False

if __name__ == "__main__":
    success = test_email_configuration()
    if success:
        print("\n🎉 Email configuration is working! You can now use the forgot password feature.")
    else:
        print("\n❌ Please fix the configuration issues above and try again.")
        print("📖 See EMAIL_SETUP_GUIDE.md for detailed instructions.")