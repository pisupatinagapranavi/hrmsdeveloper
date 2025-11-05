# hr/models.py
from django.db import models
from myapp.models import CustomUser

class Payslip(models.Model):
    employee = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    month = models.CharField(max_length=20)
    paid_days = models.IntegerField(default=0)
    lop_days = models.IntegerField(default=0)
    lopr_days = models.IntegerField(default=0)
    mode_of_pay = models.CharField(max_length=51, default='Bank')

    #Earnings
    basic = models.DecimalField(max_digits=10, decimal_places=2,)
    hra= models.DecimalField(max_digits=10, decimal_places=2)
    travelling_allowance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    medical_allowance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    special_allowance = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    #deductions
    professional_tax = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    ewf = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    generated_on = models.DateField(auto_now_add=True)

    @property
    def gross_earnings(self):
        return self.basic + self.hra + self.travelling_allowance + self.medical_allowance + self.special_allowance  
    
    @property
    def gross_deductions(self):
        return self.professional_tax + self.ewf
    
    @property
    def net_pay(self):
        return self.gross_earnings - self.gross_deductions
