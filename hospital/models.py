from django.db import models


class Doctor(models.Model):
    DEPARTMENT_CHOICES = [
        ('General', 'General'),
        ('Cardiology', 'Cardiology'),
        ('Neurology', 'Neurology'),
        ('Orthopedic', 'Orthopedic'),
        ('Pediatrics', 'Pediatrics'),
        ('Emergency', 'Emergency'),
    ]

    name = models.CharField(max_length=100)
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)
    phone = models.CharField(max_length=20)
    email = models.EmailField(blank=True, null=True)
    qualification = models.CharField(max_length=100)
    available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} - {self.department}"


class Ward(models.Model):
    WARD_TYPE_CHOICES = [
        ('General', 'General'),
        ('Private', 'Private'),
        ('Emergency', 'Emergency'),
        ('ICU', 'ICU'),
        ('Children', 'Children'),
    ]

    name = models.CharField(max_length=100)
    ward_type = models.CharField(max_length=50, choices=WARD_TYPE_CHOICES)
    total_beds = models.PositiveIntegerField()
    available_beds = models.PositiveIntegerField()
    floor = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return f"{self.name} - {self.ward_type}"


class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=100)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=20)
    address = models.TextField()
    disease = models.CharField(max_length=150, blank=True, null=True)
    ward = models.ForeignKey(Ward, on_delete=models.SET_NULL, null=True, blank=True)
    admitted_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Approved', 'Approved'),
        ('Completed', 'Completed'),
        ('Cancelled', 'Cancelled'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    appointment_date = models.DateTimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    reason = models.CharField(max_length=200, blank=True, null=True)

    def __str__(self):
        return f"{self.patient.name} with {self.doctor.name}"