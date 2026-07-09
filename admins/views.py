from django.shortcuts import render, redirect
from users.models import UserRegistrationModel
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
# Create your views here.


def AdminLoginCheck(request):
    if request.method == 'POST':
        usrid = request.POST.get('loginid')
        pswd = request.POST.get('pswd')
        print("User ID is = ", usrid)
        if usrid == 'admin' and pswd == 'admin':
            return redirect('AdminHome')

        else:
            messages.success(request, 'Please Check Your Login Details')
    return render(request, 'AdminLogin.html', {})

from django.shortcuts import render
from users.models import UserRegistrationModel
from django.utils.timesince import timesince
from datetime import timezone, datetime

def AdminHome(request):
    total_users = UserRegistrationModel.objects.count()
    activated_users = UserRegistrationModel.objects.filter(status='activated').count()
    blocked_users = UserRegistrationModel.objects.filter(status='blocked').count()
    waiting_users = UserRegistrationModel.objects.filter(status='waiting').count()

    recent_users = UserRegistrationModel.objects.order_by('-id')[:5]
    recent_activity = []
    for user in recent_users:
        recent_activity.append({
            'email': user.email,
            'time': timesince(user.date_joined) + " ago" if hasattr(user, 'date_joined') else "recently",
        })

    context = {
        'total_users': total_users,
        'activated_users': activated_users,
        'blocked_users': blocked_users,
        'waiting_users': waiting_users,
        'recent_activity': recent_activity,
    }

    return render(request, 'admins/AdminHome.html', context)



def RegisterUsersView(request):
    query = request.GET.get('q')
    if query:
        data = UserRegistrationModel.objects.filter(
            name__icontains=query
        ) | UserRegistrationModel.objects.filter(
            loginid__icontains=query
        ) | UserRegistrationModel.objects.filter(
            email__icontains=query
        ) | UserRegistrationModel.objects.filter(
            mobile__icontains=query
        )
    else:
        data = UserRegistrationModel.objects.all()
    return render(request, 'admins/viewusers.html', {'data': data, 'query': query})


def ActivaUsers(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        query = request.GET.get('q')  # Get the search query
        status = 'activated'
        print("PID = ", id, status)
        
        # Get user details before updating status
        try:
            user = UserRegistrationModel.objects.get(id=id)
            user_email = user.email
            user_name = user.name
            
            # Update user status
            UserRegistrationModel.objects.filter(id=id).update(status=status)
            
            # Send activation email
            subject = 'Your Account Has Been Activated!'
            message = f'''
Dear {user_name},

Great news! Your HealthPredict AI account has been successfully activated by the administrator.

You can now log in to your account using your credentials.

If you have any questions or need assistance, please don't hesitate to contact us.

Best regards,
HealthPredict AI Team
'''
            
            try:
                send_mail(
                    subject,
                    message,
                    settings.DEFAULT_FROM_EMAIL,
                    [user_email],
                    fail_silently=False,
                )
                messages.success(request, f'User activated successfully and activation email sent to {user_email}')
            except Exception as e:
                messages.warning(request, f'User activated successfully, but email could not be sent: {str(e)}')
                
        except UserRegistrationModel.DoesNotExist:
            messages.error(request, 'User not found')
        
        # Apply search filter if query exists
        if query:
            data = UserRegistrationModel.objects.filter(
                name__icontains=query
            ) | UserRegistrationModel.objects.filter(
                loginid__icontains=query
            ) | UserRegistrationModel.objects.filter(
                email__icontains=query
            ) | UserRegistrationModel.objects.filter(
                mobile__icontains=query
            )
        else:
            data = UserRegistrationModel.objects.all()
            
        return render(request, 'admins/viewregisterusers.html', {'data': data, 'query': query})

def DeleteUser(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        query = request.GET.get('q')  # Get the search query
        print("Deleting user with ID =", id)
        UserRegistrationModel.objects.filter(id=id).delete()
        
        # Apply search filter if query exists
        if query:
            data = UserRegistrationModel.objects.filter(
                name__icontains=query
            ) | UserRegistrationModel.objects.filter(
                loginid__icontains=query
            ) | UserRegistrationModel.objects.filter(
                email__icontains=query
            ) | UserRegistrationModel.objects.filter(
                mobile__icontains=query
            )
        else:
            data = UserRegistrationModel.objects.all()
            
        return render(request, 'admins/viewregisterusers.html', {'data': data, 'query': query})

def BlockUser(request):
    if request.method == 'GET':
        id = request.GET.get('uid')
        query = request.GET.get('q')  # Get the search query
        status = 'blocked'
        UserRegistrationModel.objects.filter(id=id).update(status=status)
        
        # Apply search filter if query exists
        if query:
            data = UserRegistrationModel.objects.filter(
                name__icontains=query
            ) | UserRegistrationModel.objects.filter(
                loginid__icontains=query
            ) | UserRegistrationModel.objects.filter(
                email__icontains=query
            ) | UserRegistrationModel.objects.filter(
                mobile__icontains=query
            )
        else:
            data = UserRegistrationModel.objects.all()
            
        return render(request, 'admins/viewregisterusers.html', {'data': data, 'query': query})



def BlockUser(request):
    if request.method == 'GET':
        uid = request.GET.get('uid')
        query = request.GET.get('q')  # Get the search query
        if uid:
            UserRegistrationModel.objects.filter(id=uid).update(status='blocked')
    
    # Apply search filter if query exists
    if query:
        data = UserRegistrationModel.objects.filter(
            name__icontains=query
        ) | UserRegistrationModel.objects.filter(
            loginid__icontains=query
        ) | UserRegistrationModel.objects.filter(
            email__icontains=query
        ) | UserRegistrationModel.objects.filter(
            mobile__icontains=query
        )
    else:
        data = UserRegistrationModel.objects.all()
        
    return render(request, 'admins/viewregisterusers.html', {'data': data, 'query': query})

def UnblockUser(request):
    if request.method == 'GET':
        uid = request.GET.get('uid')
        query = request.GET.get('q')  # Get the search query
        if uid:
            UserRegistrationModel.objects.filter(id=uid).update(status='activated')
    
    # Apply search filter if query exists
    if query:
        data = UserRegistrationModel.objects.filter(
            name__icontains=query
        ) | UserRegistrationModel.objects.filter(
            loginid__icontains=query
        ) | UserRegistrationModel.objects.filter(
            email__icontains=query
        ) | UserRegistrationModel.objects.filter(
            mobile__icontains=query
        )
    else:
        data = UserRegistrationModel.objects.all()
        
    return render(request, 'admins/viewregisterusers.html', {'data': data, 'query': query})


# Create your views here.

