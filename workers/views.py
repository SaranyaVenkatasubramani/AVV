from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Sum
from .models import Worker, Material, Payment
from .forms import WorkerForm, MaterialForm, PaymentForm
from .models import Worker, Payment

            

# 🧍 Worker Listing (Home Dashboard)
def worker_list(request):
    workers = Worker.objects.all().order_by('name')
    return render(request, 'home.html', {'workers': workers})


# 🧍 Add Worker


def add_worker(request):
    if request.method == "POST":
        form = WorkerForm(request.POST)
        if form.is_valid():
            worker = form.save()

            # 💸 Auto-create a blank Payment for visibility
            Payment.objects.create(
                worker=worker,
                status=worker.attendance_status,
                amount=worker.base_payment,
                payment_mode="Cash"  # default mode, or change as needed
            )

            messages.success(request, "Worker and initial payment added!")
            return redirect('add_worker')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = WorkerForm()
    return render(request, 'add_worker.html', {'form': form})



# 📊 Worker Summary
def summary_view(request):
    workers = Worker.objects.all()
    present_workers = workers.filter(attendance_status="Present")
    absent_workers = workers.exclude(attendance_status="Present")
    total_payment = workers.aggregate(Sum('base_payment'))['base_payment__sum'] or 0

    context = {
        'workers': workers,
        'present_workers': present_workers,
        'absent_workers': absent_workers,
        'total_payment': total_payment,
    }
    return render(request, 'summary.html', context)


# 💰 Worker Payment Summary
def workers_payment_summary(request):
    payments = Payment.objects.select_related('worker').order_by('-date')
    total_paid = payments.aggregate(Sum('amount'))['amount__sum'] or 0

    return render(request, 'workers_payment.html', {
        'payments': payments,
        'total_paid': total_paid
    })


# ➕ Add Material Entry
def add_material(request):
    if request.method == 'POST':
        form = MaterialForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Material entry added successfully!")
            return redirect('add_material')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = MaterialForm()
    return render(request, 'material.html', {'form': form})


# 🧱 Material Summary
def material_summary(request):
    materials = Material.objects.all().order_by('-issued_date')
    return render(request, 'material_summary.html', {'materials': materials})


# 💳 Add Payment (Optional)
def add_payment(request):
    if request.method == 'POST':
        form = PaymentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Payment recorded successfully!")
            return redirect('add_payment')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = PaymentForm()
    return render(request, 'add_payment.html', {'form': form})
