from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from users.forms import UserRegistrationForm
from users.models import UserRegistrationModel
from django.utils.crypto import get_random_string
from django.utils import timezone
from datetime import timedelta
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
import random

def base(request):
    return render(request,'base.html')

def index(request):
    return render(request, "index.html", {})

def AdminLogin(request):
    return render(request, 'AdminLogin.html', {})


def UserLogin(request):
    return render(request, 'UserLogin.html', {})


def UserRegister(request):
    form = UserRegistrationForm()
    return render(request, 'UserRegistrations.html', {'form': form})


@csrf_exempt
def ForgotPassword(request):
    if request.method == 'POST':
        step = request.POST.get('step', '1')

        if step == '1':
            # Step 1: Verify user exists and generate verification code
            loginid = request.POST.get('loginid')
            email = request.POST.get('email')

            try:
                user = UserRegistrationModel.objects.get(loginid=loginid, email=email)
                # Generate 6-digit verification code
                verification_code = str(random.randint(100000, 999999))

                # Store in session for verification
                request.session['verification_code'] = verification_code
                request.session['user_loginid'] = loginid
                request.session['user_email'] = email

                # Send verification code via email
                subject = 'Password Reset Verification Code - HealthPredict AI'
                message = f'''Hello {user.name},

Your verification code for password reset is: {verification_code}

This code will expire in 10 minutes. Please enter it in the application to proceed with password reset.

If you did not request this, please ignore this email.

Best regards,
HealthPredict AI Team
'''
                from_email = settings.DEFAULT_FROM_EMAIL
                recipient_list = [email]

                try:
                    send_mail(subject, message, from_email, recipient_list, fail_silently=False)
                    messages.success(request, '✅ Verification code has been sent to your email address!')
                except Exception as e:
                    messages.error(request, f'Failed to send email: {str(e)}. Please try again later.')
                    return render(request, 'ForgotPassword.html')

                return render(request, 'ForgotPassword.html', {
                    'step': '2',
                    'loginid': loginid,
                    'email': email
                })

            except UserRegistrationModel.DoesNotExist:
                messages.error(request, 'No user found with that Login ID and Email combination.')
                return render(request, 'ForgotPassword.html')

        elif step == '2':
            # Step 2: Verify the code and send password
            entered_code = request.POST.get('verification_code')
            stored_code = request.session.get('verification_code')
            user_loginid = request.session.get('user_loginid')
            user_email = request.session.get('user_email')

            if not all([entered_code, stored_code, user_loginid, user_email]):
                messages.error(request, 'Session expired. Please start over.')
                return redirect('ForgotPassword')

            if entered_code == stored_code:
                try:
                    user = UserRegistrationModel.objects.get(loginid=user_loginid, email=user_email)

                    # Send password via email
                    subject = 'Your Password Recovery - HealthPredict AI'
                    message = f'''Hello {user.name},

Your login credentials are:
Username: {user.loginid}
Password: {user.password}

Please keep this information secure and do not share it with anyone.

Best regards,
HealthPredict AI Team
'''
                    from_email = settings.DEFAULT_FROM_EMAIL
                    recipient_list = [user.email]

                    try:
                        send_mail(subject, message, from_email, recipient_list, fail_silently=False)
                        messages.success(request, '✅ Password has been sent to your email address!')

                        # Clear session
                        del request.session['verification_code']
                        del request.session['user_loginid']
                        del request.session['user_email']

                        return redirect('UserLogin')
                    except Exception as e:
                        messages.error(request, f'Failed to send email: {str(e)}')
                        return render(request, 'ForgotPassword.html', {'step': '2'})

                except UserRegistrationModel.DoesNotExist:
                    messages.error(request, 'User verification failed.')
                    return render(request, 'ForgotPassword.html')
            else:
                messages.error(request, '❌ Invalid verification code. Please try again.')
                return render(request, 'ForgotPassword.html', {
                    'step': '2',
                    'loginid': user_loginid,
                    'email': user_email
                })

    return render(request, 'ForgotPassword.html')


