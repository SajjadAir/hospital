from django.contrib import admin
from .models import Doctor, Ward, Patient, Appointment


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'department', 'phone', 'qualification', 'available')
    search_fields = ('name', 'department', 'phone')
    list_filter = ('department', 'available')


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ('name', 'ward_type', 'total_beds', 'available_beds', 'floor')
    search_fields = ('name', 'ward_type', 'floor')
    list_filter = ('ward_type',)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'ward', 'admitted_date')
    search_fields = ('name', 'phone', 'disease')
    list_filter = ('gender', 'ward', 'admitted_date')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'appointment_date', 'status')
    search_fields = ('patient__name', 'doctor__name', 'reason')
    list_filter = ('status', 'appointment_date', 'doctor')