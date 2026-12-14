from django import forms
from .models import PredictionRecord

class PredictionForm(forms.ModelForm):
    class Meta:
        model = PredictionRecord
        fields = [
            'systolic_bp', 'diastolic_bp', 'cholesterol', 'glucose', 'uric_acid',
            'age', 'sex', 'weight', 'height', 'physical_activity', 
            'lifestyle', 'smoking', 'family_history'
        ]
        widgets = {
            'sex': forms.Select(choices=[(1, 'Male'), (0, 'Female')]),
            'physical_activity': forms.Select(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')]),
            'lifestyle': forms.Select(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')]),
            'smoking': forms.Select(choices=[(0, 'Lower'), (1, 'Middle'), (2, 'Higher')]),
            'family_history': forms.Select(choices=[(1, 'Yes'), (0, 'No')]),
        }