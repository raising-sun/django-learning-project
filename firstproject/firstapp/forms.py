from django import forms
from .models import regervation

class regervation_form(forms.ModelForm):
    class Meta:
        model = regervation
        fields = '__all__'
