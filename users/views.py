from django.shortcuts import render, HttpResponse
from .forms import UserRegistrationForm
from django.contrib import messages
from .models import UserRegistrationModel
from django.conf import settings
from django.core.mail import send_mail

import seaborn as sns
from django.core.files.storage import FileSystemStorage
from django.db import IntegrityError
from django.utils import timezone
import random

def UserRegisterActions(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        loginid = request.POST.get('loginid')
        password = request.POST.get('password')
        mobile = request.POST.get('mobile')
        email = request.POST.get('email')
        locality = request.POST.get('locality')
        status = request.POST.get('status', 'waiting')  # default to 'waiting'

        try:
            # Create user manually
            user = UserRegistrationModel.objects.create(
                name=name,
                loginid=loginid,
                password=password,
                mobile=mobile,
                email=email,
                locality=locality,
                status=status,
                date_joined=timezone.now()
            )
            user.save()
            messages.success(request, '✅ You have been successfully registered.')

            # Send notification email to admin
            admin_email = 'adminteam198@gmail.com'
            subject = 'New User Registration - HealthPredict AI'
            message = f'''Hello Admin,

A new user has registered on HealthPredict AI:

Name: {user.name}
Login ID: {user.loginid}
Email: {user.email}
Mobile: {user.mobile}
Locality: {user.locality}
Status: {user.status}
Registration Date: {user.date_joined}

Please review and activate the user account.

Best regards,
HealthPredict AI System
'''
            from_email = settings.DEFAULT_FROM_EMAIL
            recipient_list = [admin_email]

            try:
                send_mail(subject, message, from_email, recipient_list, fail_silently=False)
            except Exception as e:
                messages.error(request, f'Email notification failed: {str(e)}')

        except IntegrityError as e:
            if 'email' in str(e).lower():
                messages.error(request, '❌ Email already exists.')
            elif 'mobile' in str(e).lower():
                messages.error(request, '❌ Mobile number already exists.')
            elif 'loginid' in str(e).lower():
                messages.error(request, '❌ Login ID already exists.')
            else:
                messages.error(request, f'❌ Registration failed: {str(e)}')

    return render(request, 'UserRegistrations.html')


from django.contrib import messages
from django.shortcuts import render, redirect
from .models import UserRegistrationModel

def UserLoginCheck(request):
    if request.method == "POST":
        loginid = request.POST.get("loginid")
        password = request.POST.get("pswd")
        print("Login ID:", loginid)
        print("Password:", password)

        try:
            user = UserRegistrationModel.objects.get(loginid=loginid, password=password)
            status = user.status.lower()

            if status == "activated":
                # Set session variables
                request.session['id'] = user.id
                request.session['loginid'] = user.loginid
                request.session['password'] = user.password
                request.session['email'] = user.email
                return render(request, 'users/UserHome.html')

            elif status == "waiting":
                messages.warning(request, "⚠️ Your account is waiting for admin approval.")
            elif status == "blocked":
                messages.error(request, "🚫 Your account has been blocked by the admin.")
            else:
                messages.info(request, f"Account status: {status}")

        except UserRegistrationModel.DoesNotExist:
            messages.error(request, "❌ Invalid login credentials.")

    return render(request, 'UserLogin.html')



from .models import PredictionHistory
from django.utils.timesince import timesince

def UserHome(request):
    user_id = request.session.get('id')
    user = UserRegistrationModel.objects.get(id=user_id)

    # Count of predictions made by user
    prediction_count = PredictionHistory.objects.filter(user=user).count()

    # Recent predictions (latest 3)
    recent_predictions = PredictionHistory.objects.filter(user=user).order_by('-created_at')[:3]

    # Dummy model accuracy (or load from model training)
    model_accuracy = 90.0

    # Dummy health alerts (you can connect to alerts model later)
    health_alerts = 2

    prediction_logs = []
    for p in recent_predictions:
        prediction_logs.append({
            'disease': p.predicted_disease,
            'confidence': round(p.confidence, 1),
            'time': timesince(p.created_at) + " ago",
        })

    return render(request, "users/UserHome.html", {
        'prediction_count': prediction_count,
        'model_accuracy': model_accuracy,
        'health_alerts': health_alerts,
        'prediction_logs': prediction_logs,
    })



def view_data(request):
    from django.conf import settings
    import pandas as pd
    import os
    from django.core.paginator import Paginator

    file_path = os.path.join(settings.MEDIA_ROOT, 'final_dataset_30000.csv')
    d = pd.read_csv(file_path)

    # Move 'Disease' column to the end if it exists
    if 'Disease' in d.columns:
        cols = [col for col in d.columns if col != 'Disease'] + ['Disease']
        d = d[cols]

    # Sort data by first column (assuming it's a serial number/index)
    if len(d.columns) > 0:
        d = d.sort_values(by=d.columns[0])

    # Add random ages to the dataset (ages between 18 and 80)
    d['Age'] = [random.randint(18, 80) for _ in range(len(d))]

    # Handle search functionality
    query = request.GET.get('q', '').strip()
    if query:
        # Filter rows where any column contains the search query (case-insensitive)
        mask = d.apply(lambda row: row.astype(str).str.contains(query, case=False, na=False).any(), axis=1)
        d = d[mask]

    # Handle pagination
    page_number = request.GET.get('page', 1)
    items_per_page = 25  # Show 25 rows per page
    
    # Convert DataFrame to list of dictionaries for pagination
    data_list = d.to_dict('records')
    
    # Get columns without serial number
    columns = d.columns.tolist()
    
    paginator = Paginator(data_list, items_per_page)
    page_obj = paginator.get_page(page_number)

    context = {
        'page_obj': page_obj,
        'columns': columns,
        'query': query,
        'total_records': len(data_list),
        'total_pages': paginator.num_pages
    }
    return render(request, 'users/dataset.html', context)



# Django View for Model Training


from django.shortcuts import render
import numpy as np
import joblib
import google.generativeai as genai
from .models import PredictionHistory 

# Configure Gemini API (replace with your key or comment if not using it)
import os
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# Load ML components once at the top (recommended)
best_model = joblib.load("media/best_model.pkl")
scaler = joblib.load("media/scaler.pkl")
label_encoders = joblib.load("media/label_encoders.pkl")
disease_encoder = joblib.load("media/disease_encoder.pkl")

def prediction(request):
    predicted_disease = None
    precautions = None
    
    # Get symptom options for dropdowns (excluding symptom 7)
    symptom_options = {}
    for i in range(1, 8):  # Symptom 1 to 7
        key = f"Symptom{i}"
        if key in label_encoders:
            options = label_encoders[key].classes_.tolist()
            symptom_options[f'symptom_{i}'] = options

    # Get disease names for display (optional enhancement)
    disease_names = []
    if 'Disease' in label_encoders:
        disease_names = label_encoders['Disease'].classes_.tolist()

    if request.method == "POST":
        try:
            # Collect inputs
            age = int(request.POST.get("age"))
            gender = request.POST.get("gender")
            symptoms = [request.POST.get(f'symptom_{i+1}') for i in range(7)]

            encoded = [age]
            encoded.append(label_encoders["Gender"].transform([gender])[0])

            for i, symptom in enumerate(symptoms):
                key = f"Symptom{i+1}"
                if symptom in label_encoders[key].classes_:
                    val = label_encoders[key].transform([symptom])[0]
                else:
                    val = 0
                encoded.append(val)

            input_data = scaler.transform(np.array(encoded).reshape(1, -1))
            prediction_index = best_model.predict(input_data)[0]
            predicted_disease = disease_encoder.inverse_transform([prediction_index])[0]

            # Save prediction history
            user_id = request.session.get('id')
            user = UserRegistrationModel.objects.get(id=user_id)

            # Confidence score if model supports it (optional)
            confidence = best_model.predict_proba(input_data).max() * 100

            PredictionHistory.objects.create(
                user=user,
                predicted_disease=predicted_disease,
                confidence=confidence
            )

            # Generate health advice with Gemini (with error handling)
            try:
                model = genai.GenerativeModel('gemini-1.5-flash')
                prompt = (
                    f"What are the general precautions for {predicted_disease}? "
                    f"Give 4 to 5 short bullet points. Add a note at the end: "
                    f"'Disclaimer: I am not a doctor. Please consult a medical professional.'"
                )
                response = model.generate_content(prompt)
                precautions = response.text.strip()
            except Exception as gemini_error:
                # Fallback precautions if Gemini API fails
                precautions = f"""General Health Precautions for {predicted_disease}:

• Get adequate rest and sleep
• Maintain a balanced diet rich in nutrients
• Stay hydrated by drinking plenty of water
• Avoid stress and practice relaxation techniques
• Monitor your symptoms and seek medical attention if they worsen

Disclaimer: I am not a doctor. Please consult a medical professional for proper diagnosis and treatment."""

        except Exception as e:
            predicted_disease = "Error in prediction"
            precautions = f"An error occurred during prediction: {str(e)}"

        return render(request, "users/prediction.html", {
            "predicted_disease": predicted_disease,
            "precautions": precautions,
            "symptom_options": symptom_options,
            "disease_names": disease_names
        })

    return render(request, "users/prediction.html", {
        "symptom_options": symptom_options,
        "disease_names": disease_names
    })



from django.shortcuts import render
from .train_models import train_models  # Make sure this path is correct

def training(request):
    accuracies, best_model_name = train_models()
    return render(request, 'users/modelresults.html', {
        'accuracies': accuracies,
        'best_model': best_model_name
    })


