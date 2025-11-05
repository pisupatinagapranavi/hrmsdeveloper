from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from myapp.forms import SignInForm, loginForm, EmployeeProfileForm, GenerateCredentialsForm
from myapp.models import CustomUser, Request


# -------------------- SUPERADMIN SIGNUP --------------------
def signup(request):
    # Check if a superuser already exists
    if CustomUser.objects.filter(is_superuser=True).exists():
        messages.error(request, "SuperAdmin already exists. Please login.")
        return redirect("login")

    if request.method == 'POST':
        form = SignInForm(request.POST)
        if form.is_valid():
            # Create superadmin
            superadmin = form.save(commit=False)
            superadmin.is_superuser = True
            superadmin.is_staff = True
            superadmin.is_active = True
            superadmin.role = "SuperAdmin"

            # Set default values if optional fields are empty
            superadmin.name = form.cleaned_data.get('name') or "Super Admin"
            superadmin.designation = form.cleaned_data.get('designation') or "Admin"
            superadmin.salary = form.cleaned_data.get('salary') or 0
            superadmin.mobile_no = form.cleaned_data.get('mobile_no') or "0000000000"
            superadmin.location = form.cleaned_data.get('location') or "Head Office"

            superadmin.save()
            messages.success(request, "SuperAdmin account created successfully!")

            # Optional: auto-login after signup
            auth_login(request, superadmin)
            return redirect('superadmin_dashboard')
        else:
            # Show detailed form errors
            messages.error(request, form.errors)
    else:
        form = SignInForm()

    return render(request, 'signup.html', {'form': form})


# -------------------- LOGIN --------------------
def login_view(request):
    if request.method == "POST":
        form = loginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)

            if user:
                if user.is_active:
                    auth_login(request, user)
                    # Redirect based on role
                    if user.is_superuser:
                        return redirect('superadmin_dashboard')
                    elif user.role == "HR":
                        return redirect('HR_dashboard')
                    else:
                        return redirect('employee_dashboard')
                else:
                    messages.error(request, "Your account is not active. Contact SuperAdmin.")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = loginForm()
    return render(request, 'login.html', {'form': form})

# -------------------- LOGOUT --------------------
@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "You have been logged out.")
    return redirect("home")



# -------------------- EMPLOYEE PROFILE CREATION --------------------
@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def create_employee_profile(request):
   if request.method == 'POST':
        form = EmployeeProfileForm(request.POST)
        if form.is_valid():
            employee = form.save(commit=False)
            employee.is_active = True # Will activate after generating credentials
            employee.role = 'Employee'
            
            # Auto-generate a temporary username if not provided
            base_username = employee.name.lower().replace(' ', '')
            count = CustomUser.objects.filter(username__startswith=base_username).count()
            employee.username = f"{base_username}{count+1}"
            
            employee.save()
            messages.success(request, f"Employee {employee.name} created successfully!")
            
            # Redirect to generate credentials page for this employee
            return redirect('generate_credentials', employee_id=employee.id)
   else:
        form = EmployeeProfileForm()
   return render(request, 'create_employee.html', {'form': form})

#------------------------HR------------------------
@login_required
@user_passes_test(lambda u: u.is_superuser)
def create_hr_profile(request):
     if request.method=="POST":
         form = EmployeeProfileForm(request.POST)
         if form.is_valid():
            hr = form.save(commit=False)
            hr.role="HR"
            hr.is_active= True
            hr.is_staff=True

               # Auto-generate a temporary username if not provided
            base_username = hr.name.lower().replace(' ', '')
            count = CustomUser.objects.filter(username__startswith=base_username).count()
            hr.username = f"{base_username}{count+1}"
            
            hr.save()
            messages.success(request, "HR profile created successfully")
            return redirect('generate_credentials', employee_id=hr.id)
         else:
            messages.error(request,"Please correct the errors below")
     else:
         form=EmployeeProfileForm()
         return render(request, "create_hr.html", {"form": form})
# -------------------- GENERATE CREDENTIALS --------------------
@login_required
@user_passes_test(lambda u: u.role == "HR" or u.is_superuser)
def generate_credentials(request, employee_id):
    employee = get_object_or_404(CustomUser, pk=employee_id)
    if request.method == 'POST':
        form = GenerateCredentialsForm(request.POST)   # your custom form
        if form.is_valid():
            employee.username = form.cleaned_data['username']
            employee.set_password(form.cleaned_data['password1'])
            employee.is_active = True
            employee.save()

            send_mail(
                "Your Account Credentials",
                f"Hello {employee.username},\n\nUsername: {employee.username}\nPassword: (as set above)",
                settings.EMAIL_HOST_USER,
                [employee.email],
            )

            messages.success(request, f"Credentials generated for {employee.username}")
            return redirect('credentials_success',employee_id=employee.id)
    else:
        form = GenerateCredentialsForm()
    return render(request, 'generate_credentials.html', {'form': form, 'employee': employee})

@login_required
def credentials_success(request, employee_id):
    employee = get_object_or_404(CustomUser, pk=employee_id)
    return render(request, 'credentials_success.html', {'employee': employee})



# -------------------- HOME --------------------
def home_view(request):
    return render(request, 'home.html')




    
