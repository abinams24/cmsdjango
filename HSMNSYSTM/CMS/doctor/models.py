from django.db import models
from receptionist.models import Patient, Appointment
from adminapp.models import Staff

class Diagnosis(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'DOCTOR'})
    symptoms = models.TextField()
    diagnosis = models.TextField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"Diagnosis for {self.appointment.patient.name}"


class Prescription(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'DOCTOR'})
    medicine_name = models.CharField(max_length=100)
    dosage = models.CharField(max_length=100)
    days = models.IntegerField()

    def __str__(self):
        return f"{self.medicine_name} for {self.appointment.patient.name}"


class LabRequest(models.Model):
    appointment = models.ForeignKey(Appointment, on_delete=models.CASCADE)
    doctor = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'DOCTOR'})
    test_name = models.CharField(max_length=100)
    status = models.CharField(max_length=20, default="Requested")

    def __str__(self):
        return f"{self.test_name} - {self.appointment.patient.name}"
