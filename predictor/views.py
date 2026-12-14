import os
import joblib
import numpy as np
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login, logout
from .forms import PredictionForm
from .models import PredictionRecord

# Load ML Model
MODEL_PATH = os.path.join(os.path.dirname(__file__), '../ml/cardio_model.pkl')
try:
    model = joblib.load(MODEL_PATH)
except Exception:
    model = None

def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'predictor/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'predictor/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('login')

def index(request):
    result_data = None
    form = PredictionForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        instance = form.save(commit=False)
        
        # Calculate BMI: weight (kg) / (height (m) ^ 2)
        height_m = instance.height / 100.0 if instance.height > 3 else instance.height
        bmi = round(instance.weight / (height_m ** 2), 2)
        instance.bmi = bmi

        # Form feature vector for model
        features = np.array([[
            instance.systolic_bp, instance.diastolic_bp, instance.cholesterol,
            instance.glucose, instance.uric_acid, instance.age, instance.sex,
            bmi, instance.physical_activity, instance.lifestyle,
            instance.smoking, instance.family_history
        ]])

        if model:
            pred = model.predict(features)[0]
            prob = model.predict_proba(features)[0][pred] * 100 if hasattr(model, "predict_proba") else 50.0
        else:
            pred = 0
            prob = 0.0

        categories = {0: 'Lower predicted likelihood', 1: 'Moderate predicted likelihood', 2: 'Higher predicted likelihood'}
        risk_category = categories.get(pred, 'Lower predicted likelihood')

        instance.prediction_result = int(pred)
        instance.risk_category = risk_category
        instance.risk_percentage = round(prob, 2)

        if request.user.is_authenticated:
            instance.user = request.user

        instance.save()

        result_data = {
            'risk_category': risk_category,
            'risk_percentage': instance.risk_percentage,
            'bmi': bmi,
            'disclaimer': 'This output is strictly for screening and educational purposes and does not constitute a medical diagnosis.'
        }

    return render(request, 'predictor/index.html', {'form': form, 'result': result_data})

@login_required
def history_view(request):
    records = PredictionRecord.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'predictor/history.html', {'records': records})

@login_required
def delete_record(request, record_id):
    record = get_object_or_404(PredictionRecord, id=record_id, user=request.user)
    record.delete()
    return redirect('history')