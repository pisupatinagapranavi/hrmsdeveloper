from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import CustomUser

from django.contrib.auth.forms import UsernameField
from django.core.exceptions import ValidationError


# -------------------- CREDENTIAL GENERATION --------------------
class SignInForm(UserCreationForm):
    ROLE_CHOICES = (
        ('HR', 'HR'),
        ('Employee', 'Employee'),
    )

    # Role is optional for SuperAdmin creation
    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'}),
        required=False
    )

    # Optional extra fields to avoid validation errors
    name = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=False
    )
    designation = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=False
    )
    salary = forms.DecimalField(
        widget=forms.NumberInput(attrs={'class': 'form-control'}),
        required=False
    )
    mobile_no = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=False
    )
    location = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'}),
        required=False
    )

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role', 'password1', 'password2',
                  'name', 'designation', 'salary', 'mobile_no', 'location']
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password1"])
        # Set default values for optional fields if empty
        user.name = self.cleaned_data.get('name') or ""
        user.designation = self.cleaned_data.get('designation') or ""
        user.salary = self.cleaned_data.get('salary') or 0
        user.mobile_no = self.cleaned_data.get('mobile_no') or ""
        user.location = self.cleaned_data.get('location') or ""
        if commit:
            user.save()
        return user


# -------------------- PROFILE CREATION --------------------
class EmployeeProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ['name', 'email','designation', 'salary', 'mobile_no', 'location', 'date_of_joining', 'pan_no']
        widgets = {
            
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class':'form-conrtol'}),
            'designation': forms.TextInput(attrs={'class': 'form-control'}),
            'salary': forms.NumberInput(attrs={'class': 'form-control'}),
            'mobile_no': forms.NumberInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'date_of_joining':forms.DateInput(attrs={'class': 'form-control', 'type' : 'date'}),
            'pan_no': forms.TextInput(attrs={'class': 'form-control'}),
        }


# -------------------- LOGIN --------------------
class loginForm(AuthenticationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )



# --------------------------GENERATE CREDENTIALS-------------------

class GenerateCredentialsForm(forms.Form):
    username = UsernameField(
        label="Username",
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter unique username'})
    )
    password1 = forms.CharField(
        label="Password",
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Enter password'}),
    )
    password2 = forms.CharField(
        label="Confirm Password",
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Confirm password'}),
    )

    def clean_username(self):
        username = self.cleaned_data['username']
        if CustomUser.objects.filter(username=username).exists():
            raise ValidationError("This username is already taken. Please choose another.")
        return username

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("password1")
        p2 = cleaned_data.get("password2")
        if p1 and p2 and p1 != p2:
            raise ValidationError("Passwords do not match.")
        return cleaned_data
