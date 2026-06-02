from django.shortcuts import render
from .models import Doctor, Ward, Patient, Appointment


def dashboard(request):
    context = {
        'doctors_count': Doctor.objects.count(),
        'wards_count': Ward.objects.count(),
        'patients_count': Patient.objects.count(),
        'appointments_count': Appointment.objects.count(),
        'recent_appointments': Appointment.objects.order_by('-appointment_date')[:5],
    }
    return render(request, 'hospital/dashboard.html', context)