from django.db import models
from adminapp.models import Staff
from django.contrib.auth.models import User

class Patient(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    gender = models.CharField(max_length=10)
    address = models.TextField()
    phone = models.CharField(max_length=15)
    # created_by = models.ForeignKey(Staff, on_delete=models.SET_NULL, null=True) changed this mode;
    # created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    # 
   
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)




    def __str__(self):
        return self.name


class Appointment(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'DOCTOR'})
    appointment_date = models.DateField()
    appointment_time = models.TimeField()
    status = models.CharField(max_length=20, default="Pending")

    def __str__(self):
        return f"{self.patient.name} -> {self.doctor.full_name}"
