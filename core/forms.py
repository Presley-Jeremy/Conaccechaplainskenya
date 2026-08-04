# forms.py
from django import forms
from .models import TrainingRegistration

class TrainingRegistrationForm(forms.ModelForm):
    class Meta:
        model = TrainingRegistration
        fields = ['full_name', 'email', 'phone_number', 'location']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'w-full p-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-[#B8860B] focus:outline-none',
                'placeholder': 'Enter your full name'
            }),
            'email': forms.EmailInput(attrs={
                'class': 'w-full p-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-[#B8860B] focus:outline-none',
                'placeholder': 'Enter your email address'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full p-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-[#B8860B] focus:outline-none',
                'placeholder': 'e.g. 0712345678'
            }),
            'location': forms.TextInput(attrs={
                'class': 'w-full p-3 border border-gray-300 rounded-xl focus:ring-2 focus:ring-[#B8860B] focus:outline-none',
                'placeholder': 'e.g. Nairobi, Kenya'
            }),
        }