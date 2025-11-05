from employee import views
from django.urls import path

urlpatterns = [
    path('employee_dashboard/', views.employee_dashboard, name='employee_dashboard'),
    path('request/', views.submit_request, name='submit_request'),
    path('my_request/', views.my_request, name='my_request'),
    path('profile/', views.my_profile , name='my_profile'),
               
]
