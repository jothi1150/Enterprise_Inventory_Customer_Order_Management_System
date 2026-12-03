from django.forms import ModelForm
from django import forms
from .models import Customers

class CustomerForm(ModelForm):
    class Meta:
        model = Customers
        fields = '__all__'
        widgets = {
            'customer_since': forms.DateInput(attrs={'type': 'date'}),
        }