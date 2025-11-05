from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from .forms import PayslipForm
from myapp.models import CustomUser
from hr.models import Payslip
from num2words import num2words  # pip install num2words

from django.utils import timezone

from myapp.models import Request

# 🔐 Access control: HR or superuser only
def is_hr_or_admin(user):
    return user.role == "HR" or user.is_superuser

# 🏠 HR Dashboard
@login_required
@user_passes_test(is_hr_or_admin)
def HR_dashboard(request):
    return render(request, 'Hr_dashboard.html')


def payslip_view(request, pk):
    payslip = get_object_or_404(Payslip, pk=pk)
    employee = payslip.employee

    context = {
        "employee": employee,
        "month": payslip.month,
        "paid_days": payslip.paid_days,
        "lop_days": payslip.lop_days,
        "lopr_days": payslip.lopr_days,
        "payment_mode": payslip.mode_of_pay,
        "earnings": {
            "basic": payslip.basic,
            "hra": payslip.hra,
            "travelling_allowance": payslip.travelling_allowance,
            "medical_allowance": payslip.medical_allowance,
            "special_allowances": payslip.special_allowance,
        },
        "deductions": {
            "professional_tax": payslip.professional_tax,
            "ewf": payslip.ewf,
        },
        "gross_earnings": payslip.gross_earnings,
        "gross_deductions": payslip.gross_deductions,
        "net_pay": payslip.net_pay,
        "net_pay_in_words": num2words(payslip.net_pay, lang='en_IN').title() + " Rupees", 
        "bank": {"name": employee.bank_name, "account": employee.bank_account},
        "generated_on": payslip.generated_on,
        "company": {"logo_url": "/static/images/logo.png"},  # adjust logo path
    }
    
    return render(request, "payslip.html", context)


# 👥 Select Employee for Payslip
@login_required
@user_passes_test(is_hr_or_admin)
def generate_payslip_view(request):
    if request.method == "POST":
        emp_id = request.POST.get("employee_id")
        return redirect("payslip_view", pk=emp_id)

    employees = CustomUser.objects.filter(role="Employee")
    return render(request, "payslip_select.html", {"employees": employees})



# # 🧾 Generate Payslip PDF
# @login_required
# @user_passes_test(is_hr_or_admin)
# def generate_payslip_pdf(request, employee_id):
#     employee = get_object_or_404(CustomUser, id=employee_id)
#     payslip = Payslip.objects.filter(employee=employee).order_by('-generated_on').first()

#     if not payslip:
#         return HttpResponse("No payslip found for this employee.", status=404)

#     response = HttpResponse(content_type='application/pdf')
#     response['Content-Disposition'] = f'attachment; filename="Payslip_{employee.username}.pdf"'

#     c = canvas.Canvas(response, pagesize=A4)
#     c.setFont("Helvetica-Bold", 16)
#     c.drawString(200, 800, f"Payslip - {employee.get_full_name()}")

#     c.setFont("Helvetica", 12)
#     y = 750
#     for item in payslip.earnings:
#         c.drawString(100, y, f"{item['name']}: ₹{item['amount']}")
#         y -= 20
#     for item in payslip.deductions:
#         c.drawString(100, y, f"{item['name']}: ₹{item['amount']}")
#         y -= 20

#     c.drawString(100, y - 10, f"Net Pay: ₹{payslip.net_pay}")
#     c.drawString(100, y - 30, f"In Words: {payslip.net_pay_words}")

#     c.showPage()
#     c.save()

#     return response
# from django.shortcuts import render, redirect
# from django.contrib.auth.decorators import login_required, user_passes_test
# from .forms import PayslipForm

# # 🔐 Access control: HR or superuser only
# def is_hr_or_admin(user):
#     return user.role == "HR" or user.is_superuser

# 🧾 Create Payslip View
@login_required
@user_passes_test(is_hr_or_admin)
def create_payslip(request):
    if request.method == "POST":
        form = PayslipForm(request.POST)
        if form.is_valid():
            payslip = form.save()
            return redirect("payslip_view",pk=payslip.id)
    else:
        form = PayslipForm()

    return render(request, "create_payslip.html", {"form": form})
