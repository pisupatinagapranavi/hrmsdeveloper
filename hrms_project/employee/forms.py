from django import forms

from myapp.models import  Request



# -------------------- REQUEST SUBMISSION --------------------
class RequestForm(forms.ModelForm):
    class Meta:
        model = Request
        fields = ['requirement', 'date', 'phone', 'email']
        widgets = {
            'requirement': forms.Textarea(attrs={'class': 'form-control'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }