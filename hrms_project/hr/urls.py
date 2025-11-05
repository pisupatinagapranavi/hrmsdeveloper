from hr import views
from django.urls import path

urlpatterns = [

path('HR_dashboard/', views.HR_dashboard, name='HR_dashboard'),
path('generate_payslip/', views.generate_payslip_view, name='generate_payslip_view'),
#path('generate_payslip/<int:emp_id>/', views.generate_payslip_detail, name='generate_payslip_detail'),
# path('generate_payslip_pdf/<int:employee_id>/', views.generate_payslip_pdf, name='generate_payslip_pdf'),
path('payslip/create/', views.create_payslip, name='create_payslip'),
  path('payslip/create/<int:employee_id>/', views.create_payslip, name='create_payslip'),
  path('payslip/<int:pk>/', views.payslip_view, name='payslip_view'),

]   


