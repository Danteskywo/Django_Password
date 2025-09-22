from django import forms
from django.contrib.auth.models import User
from .models import UserProfile, Passport, DriverLicense

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'first_name','last_name']

class ProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ['phone']

class PassportForm(forms.ModelForm):
    class Meta:
        model = Passport
        fields = ['passport_number','issue_date']

class LicenseForm(forms.ModelForm):
    class Meta:
        model = DriverLicense
        fields = ['license_number','license_type']



