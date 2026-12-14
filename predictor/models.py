from django.db import models
from django.contrib.auth.models import User

class PredictionRecord(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    # Clinical Inputs
    systolic_bp = models.FloatField()
    diastolic_bp = models.FloatField()
    cholesterol = models.FloatField()
    glucose = models.FloatField()
    uric_acid = models.FloatField()
    
    # Non-Clinical Inputs
    age = models.IntegerField()
    sex = models.IntegerField(choices=[(1, 'Male'), (0, 'Female')])
    weight = models.FloatField()
    height = models.FloatField()
    bmi = models.FloatField()
    physical_activity = models.IntegerField(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')])
    lifestyle = models.IntegerField(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')])
    smoking = models.IntegerField(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')])
    family_history = models.IntegerField(choices=[(1, 'Yes'), (0, 'No')])
    
    # Prediction Results
    prediction_result = models.IntegerField()  # 0, 1, 2
    risk_category = models.CharField(max_length=50) # Lower / Moderate / Higher
    risk_percentage = models.FloatField()

    def __str__(self):
        return f"Prediction for {self.user.username if self.user else 'Guest'} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"