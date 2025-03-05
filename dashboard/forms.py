from django import forms
from .models import Profile
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
#to add more fields to the default register form 

class CreateUserForm(UserCreationForm):
    email = forms.EmailField()
    first_name = forms.CharField(max_length= 50)
    last_name = forms.CharField(max_length= 50)
    address = forms.CharField(max_length= 50)

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name', 'address', 'password1', 'password2']

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email']

class ProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['address', 'phone', 'image']



