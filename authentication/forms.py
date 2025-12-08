from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=False, help_text='Optional.')

    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Simplify password requirements
        self.fields['password1'].help_text = 'Your password must be at least 4 characters.'
        self.fields['password2'].help_text = 'Enter the same password as before, for verification.'
