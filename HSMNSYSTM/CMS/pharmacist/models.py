from django.db import models
from doctor.models import Prescription
from adminapp.models import Staff

class MedicineIssue(models.Model):
    prescription = models.ForeignKey(Prescription, on_delete=models.CASCADE)
    pharmacist = models.ForeignKey(Staff, on_delete=models.CASCADE, limit_choices_to={'role': 'PHARMACIST'})
    issued = models.BooleanField(default=False)
    issue_date = models.DateField(auto_now=True)

    def __str__(self):
        return f"Medicine issued: {self.prescription.medicine_name}"
