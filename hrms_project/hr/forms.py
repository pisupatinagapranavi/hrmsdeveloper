from django import forms
from .models import Payslip
from myapp.models import CustomUser

class PayslipForm(forms.ModelForm):
    class Meta:
        model = Payslip
        fields = '__all__'