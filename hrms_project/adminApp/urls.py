from adminApp import views
from django.urls import path


urlpatterns = [
     # Dashboards
    path('superadmin_dashboard/', views.superadmin_dashboard, name='superadmin_dashboard'),
    # Request Management
   
    path('manage_request/', views.manage_request, name='manage_request'),
    path('approve_request/<int:req_id>/', views.approve_request, name='approve_request'),
    path('reject_request/<int:req_id>/', views.reject_request, name='reject_request'),

    # Employee Management
    path('manage_Employee/', views.manage_Employee, name='manage_Employee'),
    path('toggle-employee/<int:Employee_id>/', views.toggle_Employee_status, name='toggle_Employee_status'),
    path("edit-employee/<int:Employee_id>/", views.edit_employee, name="edit_employee"),
    path("delete-employee/<int:Employee_id>/", views.delete_employee, name="delete_employee"),
    path("manage-hr/", views.manage_Hr, name="manage_Hr"),
    path("all_employee/",views.all_employee, name="all_employee"),
    path("view_user/<int:user_id>/", views.view_user_details, name="view_user_details"),
    path('manage_request/', views.manage_request, name='manage_request'),
  


    
]