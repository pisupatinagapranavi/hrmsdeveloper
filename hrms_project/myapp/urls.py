from myapp import views
from django.urls import path

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home_view, name='home'),


    # Employee Creation Flows
    path('create-employee-profile/', views.create_employee_profile, name='create_employee_profile'),
    path('generate-credentials/<int:employee_id>/', views.generate_credentials, name='generate_credentials'),
    path("create-hr-profile/", views.create_hr_profile, name="create_hr_profile"),
    path('credentials_success/<int:employee_id>/', views.credentials_success, name='credentials_success'),
]