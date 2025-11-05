from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from myapp.forms import EmployeeProfileForm
from myapp.models import CustomUser, Request

# Create your views here.
# -------------------- DASHBOARDS --------------------
@login_required
@user_passes_test(lambda u: u.is_superuser)
def superadmin_dashboard(request):
    return render(request, 'superadmin_dashboard.html')


# -------------------- REQUEST MANAGEMENT --------------------

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def manage_request(request):
    requests = Request.objects.all().order_by('-id')
    return render(request, 'manage_request.html', {'requests': requests})


@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def approve_request(request, req_id):
    req = get_object_or_404(Request, id=req_id)
    req.status = 'Approved'
    req.save()

    subject = "Your request has been approved"
    message = f"Hello {req.user.username}, Your request '{req.requirement}' has been approved."
    send_mail(subject, message, settings.EMAIL_HOST_USER, [req.email])
    return redirect('manage_request')

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def reject_request(request, req_id):
    req = get_object_or_404(Request, id=req_id)
    req.status = 'Rejected'
    req.save()

    subject = "Your request has been rejected"
    message = f"Hello {req.user.username}, Your request '{req.requirement}' has been rejected."
    send_mail(subject, message, settings.EMAIL_HOST_USER, [req.email])
    return redirect('manage_request')

# -------------------- SUPERADMIN EMPLOYEE MANAGEMENT --------------------
def superadmin_required(user):
    return user.is_authenticated and user.is_superuser

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def manage_Employee(request):
    employees = CustomUser.objects.filter(role='Employee')
    return render(request, 'manage_Employee.html', {'employees': employees})

@login_required
@user_passes_test(superadmin_required)
def manage_Hr(request):
    hr=CustomUser.objects.filter(role='HR')
    return render(request, 'manage_Hr.html', {'hr':hr})

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def toggle_Employee_status(request, Employee_id):
    employee = get_object_or_404(CustomUser, id=Employee_id)
    employee.is_active = not employee.is_active
    employee.save()
    return redirect('manage_Employee')

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def edit_employee(request, Employee_id):
    user_obj = get_object_or_404(
        CustomUser,
        id=Employee_id,
        role__in=['Employee', 'HR']   # allow both roles
    )
    role= user_obj.role

    if request.method == 'POST':
        form = EmployeeProfileForm(request.POST, instance=user_obj)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                f"User '{user_obj.username}' updated successfully."
            )
            if role=="Employee":
                return redirect('manage_Employee') 
            elif role=="HR":
                return redirect('manage_Hr') 
            else:
                return redirect('superadmin_dashboard') 
            
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = EmployeeProfileForm(instance=user_obj)

    return render(
        request,
        "edit_employee.html",   # can be reused for HR
        {"form": form, "employee": user_obj}
    )



@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def delete_employee(request, Employee_id):
    user_obj = get_object_or_404(CustomUser, id=Employee_id)
    if request.method == "POST":
        username = user_obj.username
        role = user_obj.role
        user_obj.delete()
        if request.headers.get('x-requested-with')=='XMLHttpRequest':
            return JsonResponse({'success':True, 'message': f"User '{username}' deleted successfully"})
        messages.success(request, f"User '{username}' deleted successfully.")
        if role =="Employee":
            return redirect("manage_Employee")
        elif role =="HR":
            return redirect("manage_Hr")
        else:
            return redirect("superadmin_dashboard")
        
        
@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def all_employee(request):
    employees=CustomUser.objects.all()
    return render(request, 'all_employee.html', {'employees':employees})

@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def view_user_details(request, user_id):
    user = get_object_or_404(CustomUser, id=user_id)
    return render(request, "view_user.html", {'user':user})