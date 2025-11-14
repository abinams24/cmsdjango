from django.db import models
from receptionist.models import Patient
from doctor.models import Prescription, LabRequest

class Billing(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE)
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2, default=300)
    medicine_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    lab_cost = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    def calculate_total(self):
        self.total_amount = self.consultation_fee + self.medicine_cost + self.lab_cost
        self.save()

    def __str__(self):
        return f"Bill for {self.patient.name}"
