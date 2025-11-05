from django.shortcuts import render
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import authenticate, login as auth_login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.core.mail import send_mail
from django.conf import settings
from django.http import JsonResponse
from employee.forms import RequestForm
from myapp.models import  Request



# Create your views here.
@login_required
@user_passes_test(lambda u: u.role == "Employee")
def employee_dashboard(request):
       my_request = Request.objects.filter(user=request.user)

       request_form = RequestForm()

       return render(
        request,
        "Employee_dashboard.html",
        {"my_request": my_request, "request_form": request_form}
    )


@login_required
def submit_request(request):
    if request.method == "POST":
        form = RequestForm(request.POST)
        if form.is_valid():
            req = form.save(commit=False)
            req.user = request.user
            req.save()

            subject = "New request submitted"
            message = f"New request from {req.user.username}: {req.requirement}"
            send_mail(subject, message, settings.EMAIL_HOST_USER, [settings.HR_EMAIL])

            return render(request, 'request_success.html', {'form': form})
    else:
        form = RequestForm()
    return render(request, 'submit_request.html', {'form': form})
@login_required
def my_request(request):
    my_requests = Request.objects.filter(user=request.user)
    return render(request, "my_request.html", {"my_request": my_requests})

@login_required
def my_profile(request):
     return render(request, 'my_profile.html')
